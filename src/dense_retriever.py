import json
from pathlib import Path
import faiss
import numpy as np
from sentence_transformers import SentenceTransformer
import torch

CHUNKS_PATH = Path("data/processed/chunks.jsonl")
DEFAULT_MODEL = "BAAI/bge-m3"


class DenseRetriever:
    def __init__(
        self,
        chunks_path: Path = CHUNKS_PATH,
        model_name: str = DEFAULT_MODEL,
    ) -> None:
        self.chunks = [
            json.loads(line)
            for line in chunks_path.open("r", encoding="utf-8")
        ]
        device = "cuda" if torch.cuda.is_available() else "cpu" 
        print(f"Using device: {device}")
        self.model = SentenceTransformer(model_name,device=device,model_kwargs={"use_safetensors": False, "torch_dtype": torch.float16 if device == "cuda" else torch.float32,}, )
        texts = [c["text"] for c in self.chunks]
        embeddings = self.model.encode(texts, batch_size=8, normalize_embeddings=True, convert_to_numpy=True, show_progress_bar=True).astype("float32")

        dim = embeddings.shape[1]
        self.index = faiss.IndexFlatIP(dim) 
        self.index.add(embeddings)

    def search(self, query: str, top_k: int = 5) -> list[dict]:
        """Trả về top_k chunk có cosine similarity cao nhất kèm score."""
        # TODO 3: Encode query (normalize_embeddings=True, dtype float32) rồi gọi self.index.search
        q_emb = self.model.encode([query], normalize_embeddings=True, convert_to_numpy=True, show_progress_bar=False).astype("float32")
        scores, indices = self.index.search(q_emb, top_k)

        results = []
        for score, idx in zip(scores[0], indices[0]):
            chunk = self.chunks[idx]
            results.append(
                {
                    "chunk_id": chunk["chunk_id"],
                    "doc_id": chunk["doc_id"],
                    "article": chunk["article"],
                    "score": float(score),
                    "text": chunk["text"],
                }
            )
        return results