import json
import sys
from pathlib import Path


# Thêm thư mục src/ vào sys.path để import trực tiếp từ package của dự án
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

from dense_retriever import DenseRetriever
from bm25_retriever import BM25Retriever
from hybrid_retriever import HybridRetriever
from reranker import RerankerRetriever

DEV_PATH = ROOT / "data" / "eval" / "dev.jsonl"


def load_eval(path: Path) -> list[dict]:
    with path.open("r", encoding="utf-8") as f:
        return [json.loads(line) for line in f if line.strip()]


def recall_at_k(retrieved_ids: list[str], gold_ids: list[str], k: int) -> float:
    """Tỷ lệ chunk đúng (gold_ids) xuất hiện trong top-k kết quả trả về."""
    top_k = set(retrieved_ids[:k])
    gold = set(gold_ids)
    return len(top_k.intersection(gold)) / len(gold) if gold else 0.0


def mrr_at_k(retrieved_ids: list[str], gold_ids: list[str], k: int) -> float:
    """1 / rank của kết quả đúng ĐẦU TIÊN trong top-k (0.0 nếu không trúng)."""
    gold = set(gold_ids)
    for rank, chunk_id in enumerate(retrieved_ids[:k], start=1):
        if chunk_id in gold:
            return 1.0 / rank
    return 0.0


def main() -> None:
    eval_rows = load_eval(DEV_PATH)
    # Chỉ chấm retrieval trên các câu có đáp án trong tài liệu
    answerable = [r for r in eval_rows if r.get("answerable", False)]

    retriever = RerankerRetriever(ROOT / "data" / "processed" / "chunks.jsonl")
    ks = [1, 3, 5, 10]

    recall_sums = {k: 0.0 for k in ks}
    mrr_sums = {k: 0.0 for k in ks}
    by_type: dict[str, list[float]] = {}

    for row in answerable:
        results = retriever.search(row["question"], top_k=max(ks))
        retrieved_ids = [r["chunk_id"] for r in results]
        gold_ids = row["gold_chunk_ids"]

        for k in ks:
            recall_sums[k] += recall_at_k(retrieved_ids, gold_ids, k)
            mrr_sums[k] += mrr_at_k(retrieved_ids, gold_ids, k)

        # Theo dõi riêng Recall@5 theo từng loại câu hỏi
        qtype = row["type"]
        by_type.setdefault(qtype, []).append(recall_at_k(retrieved_ids, gold_ids, 5))

    n = len(answerable)
    print(f"=== Hybrid + Reranker (bge-reranker-v2-m3) on dev.jsonl ({n} answerable questions) ===")
    for k in ks:
        print(f"  Recall@{k:<2}: {recall_sums[k] / n:.3f} | MRR@{k:<2}: {mrr_sums[k] / n:.3f}")

    # TODO 3: In Recall@5 trung bình cho từng loại câu hỏi trong by_type
    print("\n--- Recall@5 by question type ---")
    for qtype, recalls in by_type.items():
        avg_recall = sum(recalls) / len(recalls)
        print(f"  {qtype}: {avg_recall:.3f}")


if __name__ == "__main__":
    main()