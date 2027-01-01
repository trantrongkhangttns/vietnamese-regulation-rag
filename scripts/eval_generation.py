
import json
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

from generator import RAGGenerator
from reranker import RerankerRetriever

DEV_PATH = ROOT / "data" / "eval" / "dev.jsonl"
CHUNKS_PATH = ROOT / "data" / "processed" / "chunks.jsonl"

OUT_JSON = ROOT / "results" / "dev_generation.json"
OUT_AUDIT = ROOT / "results" / "gen_audit.md"
CACHE_PATH = ROOT / "results" / "dev_generation_cache.jsonl"

SLEEP_SECONDS = 5


def load_jsonl(path: Path) -> list[dict]:
    with path.open("r", encoding="utf-8") as f:
        return [json.loads(line) for line in f if line.strip()]


def load_cache(path: Path) -> dict:
    """Load các kết quả đã chạy thành công từ cache."""
    done = {}

    if not path.exists():
        return done

    with path.open("r", encoding="utf-8") as f:
        for line in f:
            if not line.strip():
                continue

            item = json.loads(line)
            done[item["id"]] = item

    return done


def save_cache(path: Path, record: dict) -> None:
    """Append kết quả mới vào cache."""
    path.parent.mkdir(parents=True, exist_ok=True)

    with path.open("a", encoding="utf-8") as f:
        f.write(json.dumps(record, ensure_ascii=False) + "\n")


def main() -> None:
    rows = load_jsonl(DEV_PATH)
    done = load_cache(CACHE_PATH)

    retriever = RerankerRetriever(CHUNKS_PATH, candidate_k=20)
    generator = RAGGenerator()

    top_k = generator.cfg.get("top_k", 5)

    results = []
    n_ans = n_unans = 0
    abstain_ok = 0
    false_abstain = 0
    cited_any = 0
    grounded_ok = 0
    gold_cite_hit = 0
    latencies = []

    print(f"Total questions: {len(rows)}")
    print(f"Cached questions: {len(done)}")
    print(f"Model: {generator.model}")
    print("-" * 60)

    for i, row in enumerate(rows, start=1):

        # -------------------------------------------------
        # 1. Dùng cache nếu câu hỏi đã được xử lý
        # -------------------------------------------------
        if row["id"] in done:
            rec = done[row["id"]]

            dt_ms = rec["latency_ms"]

            print(
                f"[{i}/{len(rows)}] {row['id']} | "
                f"(cached) | abstained={rec['abstained']}"
            )

        # -------------------------------------------------
        # 2. Nếu chưa có cache thì gọi API
        # -------------------------------------------------
        else:
            t0 = time.perf_counter()

            chunks = retriever.search(
                row["question"],
                top_k=top_k,
            )

            out = generator.generate(
                row["question"],
                chunks,
            )

            dt_ms = (time.perf_counter() - t0) * 1000.0

            retrieved_ids = [
                c["chunk_id"] for c in chunks
            ]

            rec = {
                "id": row["id"],
                "type": row["type"],
                "answerable": bool(
                    row.get("answerable", False)
                ),
                "question": row["question"],
                "gold_answer": row.get("gold_answer", ""),
                "gold_chunk_ids": list(
                    set(row.get("gold_chunk_ids", []))
                ),
                "retrieved_ids": retrieved_ids,
                "pred_answer": out["answer"],
                "abstained": out["abstained"],
                "citations": out["citations"],
                "latency_ms": round(dt_ms, 2),
                "model": out["model"],
            }

            # Lưu ngay sau khi API thành công
            save_cache(CACHE_PATH, rec)

            print(
                f"[{i}/{len(rows)}] {row['id']} | "
                f"abstained={rec['abstained']} | "
                f"cites={rec['citations']} | "
                f"{dt_ms:.0f}ms"
            )

            # Giãn nhịp gọi API
            if i < len(rows):
                time.sleep(SLEEP_SECONDS)

        # -------------------------------------------------
        # 3. Tính metrics
        # -------------------------------------------------
        latencies.append(dt_ms)

        answerable = rec["answerable"]
        gold_ids = set(rec["gold_chunk_ids"])
        citations = rec["citations"]
        retrieved_ids = set(rec["retrieved_ids"])
        abstained = rec["abstained"]

        if answerable:
            n_ans += 1

            if abstained:
                false_abstain += 1

            else:
                if citations:
                    cited_any += 1

                    if set(citations).issubset(retrieved_ids):
                        grounded_ok += 1

                    if set(citations) & gold_ids:
                        gold_cite_hit += 1

        else:
            n_unans += 1

            if abstained:
                abstain_ok += 1

        results.append(rec)

    # -----------------------------------------------------
    # 4. Tổng hợp metrics
    # -----------------------------------------------------
    non_abstained = n_ans - false_abstain

    summary = {
        "model": generator.model,
        "n_total": len(rows),
        "n_answerable": n_ans,
        "n_unanswerable": n_unans,

        "abstention_accuracy": (
            round(abstain_ok / n_unans, 3)
            if n_unans else None
        ),

        "false_abstention_rate": (
            round(false_abstain / n_ans, 3)
            if n_ans else None
        ),

        "citation_present_rate": (
            round(cited_any / non_abstained, 3)
            if non_abstained else None
        ),

        "citation_grounded_rate": (
            round(grounded_ok / cited_any, 3)
            if cited_any else None
        ),

        "citation_gold_hit_rate": (
            round(gold_cite_hit / n_ans, 3)
            if n_ans else None
        ),

        "latency_mean_ms": (
            round(sum(latencies) / len(latencies), 2)
            if latencies else 0.0
        ),
    }

    # -----------------------------------------------------
    # 5. Xuất JSON kết quả
    # -----------------------------------------------------
    OUT_JSON.parent.mkdir(parents=True, exist_ok=True)

    OUT_JSON.write_text(
        json.dumps(
            {
                "summary": summary,
                "per_question": results,
            },
            ensure_ascii=False,
            indent=2,
        ),
        encoding="utf-8",
    )

    # -----------------------------------------------------
    # 6. Xuất Generation Audit
    # -----------------------------------------------------
    with OUT_AUDIT.open("w", encoding="utf-8") as f:
        f.write("# Generation Audit (`dev.jsonl`)\n\n")

        for r in results:
            if not r["answerable"]:
                continue

            f.write(f"## [{r['id']}] ({r['type']})\n")

            f.write(
                f"**Câu hỏi:** {r['question']}\n\n"
            )

            f.write(
                f"**Đáp án chuẩn:** {r['gold_answer']}\n\n"
            )

            f.write(
                f"**Gold chunks:** "
                f"`{r['gold_chunk_ids']}`\n\n"
            )

            f.write(
                f"**Trả lời mô hình:** "
                f"{r['pred_answer']}\n\n"
            )

            f.write(
                f"**Citations:** `{r['citations']}` | "
                f"**Abstained:** `{r['abstained']}`\n\n"
            )

            f.write(
                "**Chấm tay:** [ ] Đúng  "
                "[ ] Đúng một phần  [ ] Sai\n\n"
            )

            f.write("---\n\n")

    # -----------------------------------------------------
    # 7. In summary
    # -----------------------------------------------------
    print("\n=== Generation Summary (dev.jsonl) ===")

    for k, v in summary.items():
        print(f"  {k}: {v}")

    print(f"\nSaved -> {OUT_JSON}")
    print(f"Saved -> {OUT_AUDIT}")
    print(f"Cache -> {CACHE_PATH}")


if __name__ == "__main__":
    main()
