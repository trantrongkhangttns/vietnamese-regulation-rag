import json
import random
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

import torch
from bm25_retriever import BM25Retriever
from dense_retriever import DenseRetriever
from hybrid_retriever import HybridRetriever
from reranker import RerankerRetriever

DEV_PATH = ROOT / "data" / "eval" / "dev.jsonl"
CHUNKS_PATH = ROOT / "data" / "processed" / "chunks.jsonl"
RESULTS_DIR = ROOT / "results"


def load_eval(path: Path) -> list[dict]:
    with path.open("r", encoding="utf-8") as f:
        return [json.loads(line) for line in f if line.strip()]


def bootstrap_ci(values: list[float], n_boot: int = 2000, seed: int = 42) -> tuple[float, float]:
    rng = random.Random(seed)
    n = len(values)
    means = sorted(
        sum(values[rng.randrange(n)] for _ in range(n)) / n
        for _ in range(n_boot)
    )
    return means[int(0.025 * n_boot)], means[int(0.975 * n_boot)]


def paired_bootstrap_p(a: list[float], b: list[float], n_boot: int = 2000, seed: int = 42) -> float:
    rng = random.Random(seed)
    n = len(a)
    diffs = [x - y for x, y in zip(a, b)]
    boot_means = [
        sum(diffs[rng.randrange(n)] for _ in range(n)) / n
        for _ in range(n_boot)
    ]
    p_le = sum(1 for m in boot_means if m <= 0) / n_boot
    p_ge = sum(1 for m in boot_means if m >= 0) / n_boot
    return min(1.0, 2 * min(p_le, p_ge))


def recall_at_k(retrieved_ids: list[str], gold_ids: list[str], k: int) -> float:
    gold = set(gold_ids)
    return len(set(retrieved_ids[:k]) & gold) / len(gold) if gold else 0.0


def mrr_at_k(retrieved_ids: list[str], gold_ids: list[str], k: int) -> float:
    gold = set(gold_ids)
    for rank, chunk_id in enumerate(retrieved_ids[:k], start=1):
        if chunk_id in gold:
            return 1.0 / rank
    return 0.0


def eval_one(method: str, answerable: list[dict], ks: list[int]) -> dict:
    if method == "bm25":
        retriever = BM25Retriever(CHUNKS_PATH)
    elif method == "dense":
        retriever = DenseRetriever(CHUNKS_PATH)
    elif method == "hybrid":
        retriever = HybridRetriever(CHUNKS_PATH)
    elif method == "reranker":
        retriever = RerankerRetriever(CHUNKS_PATH, candidate_k=20)
    else:
        raise ValueError(f"Unknown method: {method}")

    # Warm-up 1 câu để độ trễ CUDA không bị lệch ở câu đầu
    retriever.search(answerable[0]["question"], top_k=max(ks))

    per_q = []
    latencies = []
    for row in answerable:
        t0 = time.perf_counter()
        results = retriever.search(row["question"], top_k=max(ks))
        dt_ms = (time.perf_counter() - t0) * 1000.0
        latencies.append(dt_ms)

        retrieved_ids = [r["chunk_id"] for r in results]
        gold_ids = row["gold_chunk_ids"]
        item = {
            "id": row["id"],
            "type": row["type"],
            "question": row["question"],
            "gold_chunk_ids": gold_ids,
            "retrieved_ids": retrieved_ids,
            "latency_ms": round(dt_ms, 2),
        }
        for k in ks:
            item[f"recall@{k}"] = recall_at_k(retrieved_ids, gold_ids, k)
            item[f"mrr@{k}"] = mrr_at_k(retrieved_ids, gold_ids, k)
        per_q.append(item)

    # Giải phóng VRAM trước khi nạp model tiếp theo
    del retriever
    if torch.cuda.is_available():
        torch.cuda.empty_cache()

    lat_sorted = sorted(latencies)
    summary = {
        "method": method,
        "n": len(per_q),
        "candidate_k": 20 if method in ("hybrid", "reranker") else None,
        "latency_mean_ms": round(sum(latencies) / len(latencies), 2),
        "latency_p95_ms": round(lat_sorted[int(0.95 * (len(lat_sorted) - 1))], 2),
        "metrics": {},
    }
    for k in ks:
        for m in ("recall", "mrr"):
            vals = [q[f"{m}@{k}"] for q in per_q]
            lo, hi = bootstrap_ci(vals)
            summary["metrics"][f"{m}@{k}"] = {
                "mean": round(sum(vals) / len(vals), 3),
                "ci95": [round(lo, 3), round(hi, 3)],
            }

    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    out_path = RESULTS_DIR / f"dev_{method}.json"
    out_path.write_text(
        json.dumps({"summary": summary, "per_question": per_q}, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    print(f"\n=== {method.upper()} (n={len(per_q)}, avg={summary['latency_mean_ms']}ms, p95={summary['latency_p95_ms']}ms) ===")
    for k in ks:
        r = summary["metrics"][f"recall@{k}"]
        m = summary["metrics"][f"mrr@{k}"]
        print(f"  Recall@{k:<2}: {r['mean']:.3f} {r['ci95']} | MRR@{k:<2}: {m['mean']:.3f} {m['ci95']}")
    return {"summary": summary, "per_question": per_q}


def main() -> None:
    eval_rows = load_eval(DEV_PATH)
    answerable = [r for r in eval_rows if r.get("answerable", False)]
    ks = [1, 3, 5, 10]
    methods = ["bm25", "dense", "hybrid", "reranker"]

    runs = {m: eval_one(m, answerable, ks) for m in methods}

    print("\n=== Paired Bootstrap p-values (Recall@5 & MRR@5) ===")
    pairs = [("dense", "bm25"), ("hybrid", "bm25"), ("hybrid", "dense"), ("reranker", "dense"), ("reranker", "hybrid")]
    for a, b in pairs:
        r5_p = paired_bootstrap_p(
            [q["recall@5"] for q in runs[a]["per_question"]],
            [q["recall@5"] for q in runs[b]["per_question"]],
        )
        m5_p = paired_bootstrap_p(
            [q["mrr@5"] for q in runs[a]["per_question"]],
            [q["mrr@5"] for q in runs[b]["per_question"]],
        )
        print(f"  {a} vs {b}: Recall@5 p={r5_p:.3f} | MRR@5 p={m5_p:.3f}")

    print("\n=== numeric_rule misses (Hybrid R@5 > Reranker R@5) ===")
    for hq, rq in zip(runs["hybrid"]["per_question"], runs["reranker"]["per_question"]):
        if hq["type"] == "numeric_rule" and hq["recall@5"] > rq["recall@5"]:
            print(f"  [{hq['id']}] {hq['question']}")
            print(f"    gold     : {hq['gold_chunk_ids']}")
            print(f"    hybrid@5 : {hq['retrieved_ids'][:5]}")
            print(f"    rerank@5 : {rq['retrieved_ids'][:5]}")


if __name__ == "__main__":
    main()