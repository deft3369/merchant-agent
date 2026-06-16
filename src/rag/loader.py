import re
from pathlib import Path

KNOWLEDGE_DIR = Path(__file__).resolve().parents[2] / "data" / "knowledge"
MAX_CHUNK_CHARS = 450


def _chunk_paragraphs(text: str) -> list[str]:
    parts = [p.strip() for p in re.split(r"\n\s*\n", text) if p.strip()]
    chunks: list[str] = []
    buffer = ""

    for part in parts:
        candidate = f"{buffer}\n\n{part}".strip() if buffer else part
        if len(candidate) <= MAX_CHUNK_CHARS:
            buffer = candidate
            continue
        if buffer:
            chunks.append(buffer)
        if len(part) <= MAX_CHUNK_CHARS:
            buffer = part
        else:
            for i in range(0, len(part), MAX_CHUNK_CHARS):
                chunks.append(part[i : i + MAX_CHUNK_CHARS])
            buffer = ""

    if buffer:
        chunks.append(buffer)
    return chunks


def load_chunks() -> list[dict[str, str]]:
    documents: list[dict[str, str]] = []
    if not KNOWLEDGE_DIR.is_dir():
        return documents

    for path in sorted(KNOWLEDGE_DIR.rglob("*")):
        if path.suffix.lower() not in {".md", ".txt"}:
            continue
        text = path.read_text(encoding="utf-8").strip()
        if not text:
            continue
        source = str(path.relative_to(KNOWLEDGE_DIR)).replace("\\", "/")
        for index, chunk in enumerate(_chunk_paragraphs(text)):
            documents.append(
                {
                    "source": source,
                    "chunk_id": str(index),
                    "text": chunk,
                }
            )
    return documents
