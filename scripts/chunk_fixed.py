import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

from vietnamese_regulation_rag.chunker import (
    MANIFEST_PATH,
    MAX_CHARS,
    OVERLAP,
    RAW_DIR,
    extract_clean_text,
    load_manifest,
)

OUT_PATH = ROOT / "data" / "processed" / "chunks_fixed.jsonl"


def split_fixed_size(text: str, doc_meta: dict, chunk_size: int = MAX_CHARS, overlap: int = OVERLAP) -> list[dict]:
    """Cắt văn bản theo cửa sổ cố định (không dùng cấu trúc Điều/Khoản)."""
    chunks = []
    step = chunk_size - overlap
    idx = 0

    for start in range(0, len(text), step):
        piece = text[start : start + chunk_size].strip()
        if not piece:
            continue
        idx += 1
        chunks.append(
            {
                "chunk_id": f"{doc_meta['doc_id']}_fixed_{idx:03d}",
                "doc_id": doc_meta["doc_id"],
                "title": doc_meta["title"],
                "chapter": "",
                "article": "",
                "text": piece,
                "char_count": len(piece),
            }
        )
        if start + chunk_size >= len(text):
            break

    return chunks


def main() -> None:
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    docs = load_manifest(MANIFEST_PATH)
    all_chunks = []

    for doc_meta in docs:
        pdf_path = RAW_DIR / doc_meta["filename"]
        if not pdf_path.exists():
            print(f"[SKIP] Không thấy file: {pdf_path}")
            continue
        text = extract_clean_text(pdf_path)
        chunks = split_fixed_size(text, doc_meta)
        print(f"{doc_meta['doc_id']}: {len(chunks)} chunks")
        all_chunks.extend(chunks)

    with OUT_PATH.open("w", encoding="utf-8") as f:
        for chunk in all_chunks:
            f.write(json.dumps(chunk, ensure_ascii=False) + "\n")

    print(f"Đã lưu tổng cộng {len(all_chunks)} chunks -> {OUT_PATH}")


if __name__ == "__main__":
    main()