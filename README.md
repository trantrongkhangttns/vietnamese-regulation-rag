# vietnamese-regulation-rag

Hệ thống RAG và đánh giá cho văn bản quy định tiếng Việt.

## Cấu trúc thư mục

```
vietnamese-regulation-rag/
├── data/
│   ├── raw_pdfs/            # Lưu 5–10 file PDF gốc tại đây (CHỈ ĐỌC, không sửa trực tiếp)
│   ├── processed/           # JSON/JSONL sau khi parse & chunk
│   ├── eval/                # Bộ 60–100 câu hỏi đánh giá (.jsonl)
│   └── manifest.csv         # Metadata quản lý từng PDF (doc_id, số hiệu, ngày ban hành, status)
├── src/
│   └── vietnamese_regulation_rag/  # Code cốt lõi (ingestion, chunking, retrieval, eval, api)
├── scripts/                 # Script phụ chạy lẻ (vd: inspect_pdfs.py)
├── tests/                   # Unit test cho chunker, RRF, metrics
├── configs/                 # File YAML cấu hình (chunk size, top_k, RRF k...)
├── .vscode/
│   └── settings.json
├── .env.example             # Mẫu biến môi trường (API key nếu dùng LLM)
├── .gitignore
├── requirements.txt
└── README.md
```



## Evaluation Results (`dev.jsonl` — 42 answerable / 48 total questions)

> `test.jsonl` (32 questions) is locked for final evaluation only.

### Overall Retrieval Metrics

| Method | Recall@1 | Recall@3 | Recall@5 | Recall@10 | MRR@1 | MRR@3 | MRR@5 | MRR@10 |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| BM25 Baseline | 0.417 | 0.601 | 0.790 | 0.856 | 0.476 | 0.563 | 0.606 | 0.613 |
| Dense (`BAAI/bge-m3` + FAISS) | **0.649** | **0.762** | 0.796 | **0.920** | **0.738** | **0.774** | **0.783** | **0.797** |
| Hybrid (BM25 + `bge-m3` RRF, k=60) | 0.524 | 0.743 | **0.892** | 0.898 | 0.595 | 0.694 | 0.722 | 0.722 |

### Recall@5 by Question Type

| Method | `lookup` | `numeric_rule` | `paraphrase` | `multi_hop` |
| :--- | :---: | :---: | :---: | :---: |
| BM25 Baseline | 0.786 | 0.725 | 0.900 | 0.750 |
| Dense (`BAAI/bge-m3`) | **0.857** | 0.767 | 0.800 | 0.708 |
| Hybrid (BM25 + `bge-m3` RRF) | **0.857** | **0.850** | **1.000** | **0.875** |

### Key Observation
- **Hybrid RRF** boosts `Recall@5` significantly (`0.790` / `0.796` → **`0.892`**) and achieves `1.000` on `paraphrase` by combining lexical and semantic recall.
- However, RRF drops `Recall@1` (`0.649` → `0.524`) and `MRR@5` (`0.783` → `0.722`) compared to Dense alone — motivating a **Cross-Encoder Reranker** stage on top of Hybrid candidates.

## Current Progress
- [x] Data collection: 9 PDFs (`data/raw_pdfs/`, tracked in `data/manifest.csv`)
- [x] Structure-aware chunker: 404 chunks (`data/processed/chunks.jsonl`)
- [x] Evaluation dataset: 80 reviewed questions (`dev.jsonl`: 48, `test.jsonl`: 32 locked)
- [x] BM25 baseline + `scripts/eval_retrieval.py`
- [x] Dense retriever (`BAAI/bge-m3` + FAISS on CUDA)
- [x] Hybrid retriever (BM25 + Dense RRF)
- [ ] Cross-Encoder Reranker (`BAAI/bge-reranker-v2-m3`) on Hybrid candidates
- [ ] Final evaluation on locked `test.jsonl`