import re

from .loader import load_chunks


def _tokens(text: str) -> set[str]:
    words = re.findall(r"[\u4e00-\u9fff]{2,}|\w{2,}", text.lower())
    return set(words)


def retrieve(query: str, top_k: int = 3) -> list[dict[str, str]]:
    documents = load_chunks()
    if not documents:
        return []

    query_tokens = _tokens(query)
    if not query_tokens:
        return documents[:top_k]

    scored: list[tuple[int, dict[str, str]]] = []
    for doc in documents:
        doc_tokens = _tokens(doc["text"])
        overlap = len(query_tokens & doc_tokens)
        if overlap:
            scored.append((overlap, doc))

    scored.sort(key=lambda item: item[0], reverse=True)
    if not scored:
        return documents[:top_k]
    return [doc for _, doc in scored[:top_k]]
