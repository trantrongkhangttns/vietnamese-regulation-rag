import csv
import json
import re
import unicodedata
from pathlib import Path
import pymupdf

RAW_DIR = Path("data/raw_pdfs")
MANIFEST_PATH = Path("data/manifest.csv")
OUT_PATH = Path("data/processed/chunks.jsonl")

RE_CHUONG = re.compile(r"^\s*(Chương\s+[IVXLC\d]+[^\n]*)", re.MULTILINE)
RE_DIEU = re.compile(r"^\s*(Điều\s+\d+\.?\s*[^\n]*)", re.MULTILINE)

MAX_CHARS = 2000
OVERLAP = 200
RE_KHOAN = re.compile(r"(?m)(?=^\s*\d+\.\s+)")


def load_manifest(path: Path) -> list[dict]:
    with path.open("r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        results = []
        for row in reader:
            if row["status"].strip() == "ok":
                results.append(row)
        return results    


def extract_clean_text(pdf_path: Path) -> str:
    doc = pymupdf.open(pdf_path)
    full_text = "\n".join(page.get_text("text") for page in doc)
    full_text = unicodedata.normalize("NFC", full_text)
    return full_text


def split_by_article(text: str, doc_meta: dict) -> list[dict]:
    """Tách văn bản theo cấu trúc Điều, kèm ghi nhớ Chương hiện tại."""

    chunks = []
    matches = list(RE_DIEU.finditer(text))
    current_chapter = ""

    for i, m in enumerate(matches):
        start = m.start()
        end = matches[i + 1].start() if i + 1 < len(matches) else len(text)

        # Kiểm tra xem trước Điều này có tiêu đề Chương nào mới không
        prefix = text[matches[i - 1].end() : start] if i > 0 else text[:start]
        chap_matches = list(RE_CHUONG.finditer(prefix))
        if chap_matches:
            current_chapter = chap_matches[-1].group(1).strip()

        article_header = m.group(1).strip()
        article_body = text[start:end].strip()
        sub_texts = split_long_article(article_header, article_body)
        for j, sub_text in enumerate(sub_texts, start=1):
            chunk_id = f"{doc_meta['doc_id']}_d{i+1:03d}_p{j:02d}"
            chunk = {
                "chunk_id": chunk_id,
                "doc_id": doc_meta["doc_id"],
                "title": doc_meta["title"],
                "chapter": current_chapter,
                "article": article_header,
                "text": sub_text,
                "char_count": len(sub_text),
            }
            chunks.append(chunk)

    return chunks



def split_long_article(article_header: str, article_body: str) -> list[str]:
    """Nếu article_body <= MAX_CHARS thì giữ nguyên; ngược lại tách theo Khoản / cắt cửa sổ."""
    if len(article_body) <= MAX_CHARS:
        return [article_body]

    parts = [p.strip() for p in RE_KHOAN.split(article_body) if p.strip()]
    sub_chunks: list[str] = []
    current = ""

    for part in parts:
        # TODO 1
        if len(current + "\n" + part) <= MAX_CHARS:
            current = current + "\n" + part
        else:
            if current:
                sub_chunks.append(current)
            current = part

    # TODO 2
    if current:
        sub_chunks.append(current)

    # Bước cắt cứng nếu vẫn còn sub-chunk nào > MAX_CHARS
    final_chunks: list[str] = []
    for sc in sub_chunks:
        if len(sc) <= MAX_CHARS:
            final_chunks.append(sc)
        else:
            step = MAX_CHARS - OVERLAP
            for start in range(0, len(sc), step):
                piece = sc[start : start + MAX_CHARS].strip()
                if piece:
                    final_chunks.append(piece)

    # TODO 3
    final_chunks = [
        c if c.startswith(article_header)
        else f"{article_header}\n{c}"
        for c in final_chunks
    ]

    return final_chunks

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
        chunks = split_by_article(text, doc_meta)
        print(f"{doc_meta['doc_id']}: {len(chunks)} chunks")
        all_chunks.extend(chunks)

    # TODO 4: Ghi all_chunks ra OUT_PATH theo định dạng JSONL (mỗi chunk 1 dòng, ensure_ascii=False)
    with OUT_PATH.open("w", encoding="utf-8") as f:
        for chunk in all_chunks:
            json_line = json.dumps(chunk, ensure_ascii=False)
            f.write(json_line + "\n")
    print(f"Đã lưu tổng cộng {len(all_chunks)} chunks -> {OUT_PATH}")


if __name__ == "__main__":
    main()