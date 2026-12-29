from pathlib import Path
from bm25_retriever import BM25Retriever
from dense_retriever import DenseRetriever

CHUNKS_PATH = Path("data/processed/chunks.jsonl")


class HybridRetriever:
    def __init__(
        self,
        chunks_path: Path = CHUNKS_PATH,
        rrf_k: int = 60,
        candidate_k: int = 20,
    ) -> None:
        self.bm25 = BM25Retriever(chunks_path)
        self.dense = DenseRetriever(chunks_path)
        self.rrf_k = rrf_k
        self.candidate_k = candidate_k

    def search(self, query: str, top_k: int = 5) -> list[dict]:
        bm25_results = self.bm25.search(query, top_k=self.candidate_k)
        dense_results = self.dense.search(query, top_k=self.candidate_k)

        rrf_scores: dict[str, float] = {}
        chunk_map: dict[str, dict] = {}

        for i, chunk in enumerate(bm25_results, start=1):
            chunk_id = chunk["chunk_id"]
            rrf_scores[chunk_id] = rrf_scores.get(chunk_id, 0) + 1.0 / (self.rrf_k + i)
            chunk_map[chunk_id] = chunk

        for i, chunk in enumerate(dense_results, start=1):
            chunk_id = chunk["chunk_id"]
            rrf_scores[chunk_id] = rrf_scores.get(chunk_id, 0) + 1.0 / (self.rrf_k + i)
            chunk_map[chunk_id] = chunk


        sorted_chunk_ids = sorted(rrf_scores.keys(), key=lambda x: rrf_scores[x], reverse=True)[:top_k]
        return [{**chunk_map[chunk_id], "score": float(rrf_scores[chunk_id])} for chunk_id in sorted_chunk_ids]

if __name__ == "__main__":
    retriever = HybridRetriever()
    query = "Điều kiện xét tốt nghiệp đại học"
    for rank, item in enumerate(retriever.search(query, top_k=3), start=1):
        print(f"#{rank} [{item['chunk_id']}] rrf={item['score']:.4f} | {item['article']}")