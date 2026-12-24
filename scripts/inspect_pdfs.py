from pathlib import Path
import re
import unicodedata
import fitz

RAW_DIR = Path("data/raw_pdfs")
RE_CHUONG = re.compile(r"^\s*Chương\s+[IVXLC\d]+", re.MULTILINE)
RE_DIEU = re.compile(r"^\s*Điều\s+\d+", re.MULTILINE)

def inspect_one_pdf(pdf_path : Path) -> None:
    doc = fitz.open(pdf_path)
    num_pages = len(doc)
    page_texts = []

    for page in doc:
        text = page.get_text("text")
        page_texts.append(text)
    full_text = "\n".join(page_texts)
    avg_chars = sum([len(text) for text in page_texts]) / num_pages
    low_text_pages = sum([1 for text in page_texts if len(text) < 50])
    nfc_diff = abs(len(full_text) - len(unicodedata.normalize("NFC", full_text)))
    n_chuong = len(RE_CHUONG.findall(full_text))
    n_dieu = len(RE_DIEU.findall(full_text))

    print(f"=== {pdf_path.name} ===")
    print(f"  pages={num_pages} | avg_chars={avg_chars:.0f} | low_text_pages={low_text_pages}")
    print(f"  nfc_diff={nfc_diff} | Chương={n_chuong} | Điều={n_dieu}")
    print(f"  3 dòng đầu trang 1: {page_texts[0].splitlines()[:3]}")
    print()

def main() -> None:
        pdf_files = sorted(RAW_DIR.glob("*.pdf"))
        if not pdf_files:
            print(f"No PDF files found in {RAW_DIR}")
            return
        for pdf_path in pdf_files:
            inspect_one_pdf(pdf_path)

if __name__ == "__main__":
    main()