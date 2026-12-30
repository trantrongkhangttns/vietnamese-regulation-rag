from pathlib import Path
import torch
from sentence_transformers import CrossEncoder
from hybrid_retriever import HybridRetriever

CHUNKS_PATH = Path("data/processed/chunks.jsonl")
DEFAULT_RERANKER = "BAAI/bge-reranker-v2-m3"


class RerankerRetriever:
    def __init__(
        self,
        chunks_path: Path = CHUNKS_PATH,
        model_name: str = DEFAULT_RERANKER,
        candidate_k: int = 20,
    ) -> None:
        self.hybrid = HybridRetriever(chunks_path, candidate_k=candidate_k)
        self.candidate_k = candidate_k

        device = "cuda" if torch.cuda.is_available() else "cpu"
        print(f"Loading reranker {model_name} on {device}...")
        self.reranker = CrossEncoder(
            model_name,
            device=device,
            model_kwargs={
                "torch_dtype": torch.float16 if device == "cuda" else torch.float32
            },
        )

    def search(self, query: str, top_k: int = 5) -> list[dict]:
        # 1. Lấy tập ứng viên rộng từ Hybrid (mặc định 20 chunk)
        candidates = self.hybrid.search(query, top_k=self.candidate_k)
        if not candidates:
            return []

        # TODO 1: Tạo danh sách các cặp (query, c["text"]) rồi gọi
        # self.reranker.predict(pairs, batch_size=8, show_progress_bar=False)
        pairs = [(query, c["text"]) for c in candidates]
        scores = self.reranker.predict(pairs, batch_size=8, show_progress_bar=False)

        # TODO 2: Gắn điểm reranker mới vào từng candidate (trường "score"),
        # sắp xếp giảm dần theo điểm và trả về top_k phần tử đầu tiên
        for i, candidate in enumerate(candidates):
            candidate["score"] = scores[i]
        candidates.sort(key=lambda x: x["score"], reverse=True)
        return candidates[:top_k]


if __name__ == "__main__":
    retriever = RerankerRetriever()
    query = "Điều kiện xét tốt nghiệp đại học"
    for rank, item in enumerate(retriever.search(query, top_k=3), start=1):
        print(f"#{rank} [{item['chunk_id']}] rerank={item['score']:.4f} | {item['article']}")