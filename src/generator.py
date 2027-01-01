import json
import os
import re
import time
from pathlib import Path

from dotenv import load_dotenv
from openai import OpenAI, RateLimitError

ROOT = Path(__file__).resolve().parent.parent
CONFIG_PATH = ROOT / "configs" / "llm.json"

ABSTENTION_TEXT = "Tài liệu hiện có không cung cấp đủ thông tin để trả lời câu hỏi này."

SYSTEM_PROMPT = f"""Bạn là trợ lý tra cứu quy chế đào tạo đại học. Chỉ được sử dụng thông tin trong phần TÀI LIỆU được cung cấp dưới đây.

Quy tắc bắt buộc:
1. Chỉ trả lời dựa trên TÀI LIỆU. Không suy đoán, không dùng kiến thức bên ngoài.
2. Nếu TÀI LIỆU trả lời được toàn bộ hoặc một phần câu hỏi, hãy trả lời rõ ràng các ý có trong TÀI LIỆU (nếu thiếu ý phụ nào, ghi ngắn gọn là tài liệu chưa nêu rõ ý đó).
3. Sau mỗi ý hoặc con số cụ thể, bắt buộc trích dẫn đúng mã đoạn nguồn dạng [chunk_id]. Nếu trích nhiều nguồn, tách riêng từng ngoặc như [id1] [id2]. Chỉ dùng đúng các chunk_id có thật trong TÀI LIỆU.
4. Chỉ xuất đúng một câu từ chối sau (không giải thích thêm) khi TÀI LIỆU hoàn toàn không chứa thông tin liên quan để trả lời câu hỏi:
{ABSTENTION_TEXT}
5. Trả lời ngắn gọn, rõ ràng bằng tiếng Việt."""

CITATION_RE = re.compile(r"\[([a-zA-Z0-9_]+)\]")


def load_llm_config(path: Path = CONFIG_PATH) -> dict:
    with path.open("r", encoding="utf-8") as f:
        return json.load(f)


def format_context(chunks: list[dict]) -> str:
    blocks = []
    for c in chunks:
        header = f"[{c['chunk_id']}]"
        if c.get("article"):
            header += f" | {c['article']}"
        blocks.append(f"{header}\n{c['text'].strip()}")
    return "\n\n---\n\n".join(blocks)

BRACKET_RE = re.compile(r"\[([^\]]+)\]")
CHUNK_ID_RE = re.compile(r"\b[a-zA-Z]+(?:_[a-zA-Z0-9]+)+\b")

def extract_citations(answer: str) -> list[str]:
    found = []
    for group in BRACKET_RE.findall(answer):
        for cid in CHUNK_ID_RE.findall(group):
            found.append(cid)
    return list(dict.fromkeys(found))


class RAGGenerator:
    def __init__(self, config_path: Path = CONFIG_PATH) -> None:
        load_dotenv(ROOT / ".env")
        self.cfg = load_llm_config(config_path)

        api_key = os.getenv(self.cfg["api_key_env"])
        if not api_key:
            raise ValueError(
                f"Chưa tìm thấy biến môi trường {self.cfg['api_key_env']} trong .env"
            )

        self.client = OpenAI(
            api_key=api_key,
            base_url=self.cfg["base_url"],
        )
        self.model = self.cfg["model"]
        self.temperature = self.cfg.get("temperature", 0.0)
        self.max_tokens = self.cfg.get("max_tokens", 1024)

    def generate(self, question: str, chunks: list[dict]) -> dict:
        if not chunks:
            return {
                "answer": ABSTENTION_TEXT,
                "abstained": True,
                "citations": [],
                "model": self.model,
            }

        context = format_context(chunks)
        user_content = f"TÀI LIỆU:\n{context}\n\nCÂU HỎI: {question}"

        kwargs = {
            "model": self.model,
            "temperature": self.temperature,
            "max_tokens": self.max_tokens,
            "messages": [
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": user_content},
            ],
        }
        if "reasoning_effort" in self.cfg:
            kwargs["reasoning_effort"] = self.cfg["reasoning_effort"]

        resp = None
        for attempt in range(5):
            try:
                resp = self.client.chat.completions.create(**kwargs)
                break
            except RateLimitError:
                if attempt == 4:
                    raise
                wait_s = 15 * (attempt + 1)
                print(f"  [429] Chạm rate limit, chờ {wait_s}s rồi thử lại...")
                time.sleep(wait_s)

        choice = resp.choices[0]
        answer = (choice.message.content or "").strip()
        if not answer:
            raise RuntimeError(
                f"LLM trả về chuỗi rỗng (finish_reason={choice.finish_reason}, usage={resp.usage})"
            )

        abstained = ABSTENTION_TEXT in answer
        citations = [] if abstained else extract_citations(answer)

        return {
            "answer": answer,
            "abstained": abstained,
            "citations": citations,
            "model": self.model,
        }


if __name__ == "__main__":
    sample_chunks = [
        {
            "chunk_id": "tt_04_d014_p01",
            "article": "Điều 11. Chấm dứt hiệu lực của quyết định kỷ luật",
            "text": "Kỷ luật cảnh cáo chấm dứt hiệu lực sau 06 tháng kể từ ngày có quyết định nếu không tái phạm.",
        }
    ]
    gen = RAGGenerator()
    print("--- Test 1 (có đáp án) ---")
    print(gen.generate("Bị kỷ luật cảnh cáo thì bao lâu hết hiệu lực?", sample_chunks))
    print("\n--- Test 2 (không có đáp án) ---")
    print(gen.generate("Học phí ngành CNTT năm 2026 là bao nhiêu?", sample_chunks))