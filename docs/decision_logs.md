## Decision Log — Retrieval Configuration (trước khi mở khóa `test.jsonl`)

- **Chunking:** Giữ **Structure-aware (Điều/Khoản, 404 chunks)** vì đạt `Doc R@5 = 1.000` (so với `0.988` của fixed-size 2000/200) và giữ nguyên ngữ cảnh Điều/Khoản khi đưa vào prompt LLM.
- **Retriever mặc định:** **Hybrid (BM25 + `BAAI/bge-m3` RRF, k=60) + Reranker (`BAAI/bge-reranker-v2-m3`, `candidate_k=20`)** — trên `dev` (n=42) đạt `Recall@5 = 0.892`, `MRR@5 = 0.806`, `Recall@10 = 0.956` (thắng BM25 ở cả hai metric và thắng Dense ở `Recall@5`, p=0.008; đánh đổi độ trễ ~446 ms/câu).
- **Lựa chọn độ trễ thấp (fallback):** **Dense (`BAAI/bge-m3` + FAISS)** — chỉ ~14.5 ms/câu, giữ `MRR@5 = 0.783` (chưa khác biệt có ý nghĩa so với Reranker, p=0.625) và `Recall@1 = 0.649`.
- **Test set:** Chưa mở khóa `test.jsonl` cho tới khi hoàn thành tầng trả lời và bổ sung câu `unanswerable`.