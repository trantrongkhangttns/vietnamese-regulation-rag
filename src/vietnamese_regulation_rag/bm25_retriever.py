import json
import re
from pathlib import Path
from rank_bm25 import BM25Okapi

CHUNKS_PATH = Path("data/processed/chunks.jsonl")


def tokenize_vi(text: str) -> list[str]:
    """Tách từ đơn giản cho baseline BM25 (lowercase + giữ chữ/số)."""
    # TODO 1: chuyển text về chữ thường và dùng re.findall(r"\w+", ...)
    text = re.findall(r"\w+", text.lower())
    return text


class BM25Retriever:
    def __init__(self, chunks_path: Path = CHUNKS_PATH) -> None:
        self.chunks = [
            json.loads(line)
            for line in chunks_path.open("r", encoding="utf-8")
        ]
        # TODO 2: tokenize trường c["text"] của từng chunk rồi khởi tạo BM25Okapi
        corpus_tokens = [tokenize_vi(chunk["text"]) for chunk in self.chunks]
        self.bm25 = BM25Okapi(corpus_tokens)

    def search(self, query: str, top_k: int = 5) -> list[dict]:
        """Trả về top_k chunk có điểm BM25 cao nhất kèm score."""
        query_tokens = tokenize_vi(query)
        scores = self.bm25.get_scores(query_tokens)

        # TODO 3: Lấy index của top_k điểm cao nhất (sắp xếp giảm dần)
        # Gợi ý: sorted(range(len(scores)), key=lambda i: scores[i], reverse=True)[:top_k]
        top_indices = sorted(range(len(scores)), key=lambda i: scores[i], reverse=True)[:top_k]

        results = []
        for idx in top_indices:
            chunk = self.chunks[idx]
            results.append(
                {
                    "chunk_id": chunk["chunk_id"],
                    "doc_id": chunk["doc_id"],
                    "article": chunk["article"],
                    "score": float(scores[idx]),
                    "text": chunk["text"],
                }
            )
        return results


if __name__ == "__main__":
    retriever = BM25Retriever()
    query = "Điều kiện xét tốt nghiệp đại học"
    for rank, item in enumerate(retriever.search(query, top_k=3), start=1):
        print(f"#{rank} [{item['chunk_id']}] score={item['score']:.2f} | {item['article']}")