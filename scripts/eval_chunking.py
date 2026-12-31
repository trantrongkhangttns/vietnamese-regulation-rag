import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

import torch
from hybrid_retriever import HybridRetriever

DEV_PATH = ROOT / "data" / "eval" / "dev.jsonl"
STRUCTURED_PATH = ROOT / "data" / "processed" / "chunks.jsonl"
FIXED_PATH = ROOT / "data" / "processed" / "chunks_fixed.jsonl"
OUT_JSON = ROOT / "results" / "chunking_ablation.json"


def tokenize(text: str) -> set[str]:
    return set(re.findall(r"\w+", text.lower()))


def load_jsonl(path: Path) -> list[dict]:
    with path.open("r", encoding="utf-8") as f:
        return [json.loads(line) for line in f if line.strip()]


def eval_chunk_file(name: str, chunks_path: Path, answerable: list[dict], gold_map: dict[str, dict], top_k: int = 5) -> dict:
    num_chunks = len(load_jsonl(chunks_path))
    retriever = HybridRetriever(chunks_path)

    doc_recalls = []
    coverages = []
    hits = []

    for row in answerable:
        results = retriever.search(row["question"], top_k=top_k)

        # 1. Doc Recall@5
        gold_docs = set(row.get("gold_doc_ids", []))
        retrieved_docs = {r["doc_id"] for r in results}
        if gold_docs:
            doc_recalls.append(len(gold_docs & retrieved_docs) / len(gold_docs))
        else:
            doc_recalls.append(0.0)

        # 2. Token Coverage@5 (chỉ tính text của chunk cùng doc_id với gold)
        q_covs = []
        for gid in row["gold_chunk_ids"]:
            g_chunk = gold_map[gid]
            g_tokens = tokenize(g_chunk["text"])
            same_doc_text = " ".join(r["text"] for r in results if r["doc_id"] == g_chunk["doc_id"])
            r_tokens = tokenize(same_doc_text)
            cov = len(g_tokens & r_tokens) / len(g_tokens) if g_tokens else 0.0
            q_covs.append(cov)

        avg_cov = sum(q_covs) / len(q_covs) if q_covs else 0.0
        coverages.append(avg_cov)
        hits.append(1.0 if avg_cov >= 0.6 else 0.0)

    del retriever
    if torch.cuda.is_available():
        torch.cuda.empty_cache()

    n = len(answerable)
    return {
        "strategy": name,
        "chunks_path": str(chunks_path.relative_to(ROOT)),
        "num_chunks": num_chunks,
        "n_questions": n,
        "doc_recall@5": round(sum(doc_recalls) / n, 3),
        "token_coverage@5": round(sum(coverages) / n, 3),
        "hit@5_cov60": round(sum(hits) / n, 3),
    }


def main() -> None:
    eval_rows = load_jsonl(DEV_PATH)
    answerable = [r for r in eval_rows if r.get("answerable", False)]
    gold_map = {c["chunk_id"]: c for c in load_jsonl(STRUCTURED_PATH)}

    results = [
        eval_chunk_file("Fixed-size (2000/200)", FIXED_PATH, answerable, gold_map),
        eval_chunk_file("Structure-aware (Điều/Khoản)", STRUCTURED_PATH, answerable, gold_map),
    ]

    OUT_JSON.parent.mkdir(parents=True, exist_ok=True)
    OUT_JSON.write_text(json.dumps(results, ensure_ascii=False, indent=2), encoding="utf-8")

    print("\n=== Chunking Ablation on dev.jsonl (Hybrid RRF, top_k=5) ===")
    print(f"{'Strategy':<30} | {'Chunks':>6} | {'Doc R@5':>7} | {'Tok Cov@5':>9} | {'Hit@5(>=0.6)':>12}")
    print("-" * 78)
    for r in results:
        print(
            f"{r['strategy']:<30} | {r['num_chunks']:>6} | {r['doc_recall@5']:>7.3f} | "
            f"{r['token_coverage@5']:>9.3f} | {r['hit@5_cov60']:>12.3f}"
        )


if __name__ == "__main__":
    main()