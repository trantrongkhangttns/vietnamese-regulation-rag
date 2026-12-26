import json
from pathlib import Path
import statistics
import re

CHUNKS_PATH = Path("data/processed/chunks.jsonl")
MAX_CHARS = 2000
OVERLAP = 200
RE_KHOAN = re.compile(r"(?m)(?=^\s*\d+\.\s+)")

def main() -> None:
    chunks = [json.loads(line) for line in CHUNKS_PATH.open("r", encoding="utf-8")]
    lengths = [len(c["text"]) for c in chunks]

    # TODO 1: In ra tổng số chunk, min, median, max độ dài ký tự
    print(f"Tổng số chunk: {len(chunks)} | Min: {min(lengths)} | Median: {statistics.median(lengths)} | Max: {max(lengths)}")

    # TODO 2: Lọc ra các chunk quá dài (> 2500 ký tự) và quá ngắn (< 80 ký tự)
    too_long = [c for c in chunks if len(c["text"]) > 2500]
    too_short = [c for c in chunks if len(c["text"]) < 80]
    print(f"Chunks > 2500 chars: {len(too_long)} | Chunks < 80 chars: {len(too_short)}")

    # TODO 3: In top 5 chunk dài nhất (chunk_id, doc_id, len, article)
    top_5_longest = sorted(chunks, key=lambda c: len(c["text"]), reverse=True)[:5]
    for i, c in enumerate(top_5_longest, start=1):
        print(f"{i}. Chunk ID: {c['chunk_id']}, Doc ID: {c['doc_id']}, Length: {len(c['text'])}, Article: {c['article']}")

if __name__ == "__main__":
    main()