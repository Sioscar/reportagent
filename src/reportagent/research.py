from __future__ import annotations

import re
from urllib.parse import urlparse

from ddgs import DDGS

from .models import SourceHit


def _normalize_whitespace(text: str) -> str:
    return re.sub(r"\s+", " ", text or "").strip()


def _host(url: str) -> str:
    try:
        return urlparse(url).netloc or url
    except Exception:
        return url


def collect_sources(topic: str, max_queries: int = 3, per_query: int = 6) -> tuple[list[str], list[SourceHit]]:
    """
    Run a few lightweight web searches and merge de-duplicated hits.
    No API keys required (uses DuckDuckGo HTML backend via duckduckgo-search).
    """
    topic = topic.strip()
    if not topic:
        return [], []

    queries = [
        topic,
        f"{topic} overview",
        f"{topic} latest",
    ][:max_queries]

    raw: list[SourceHit] = []
    with DDGS() as ddgs:
        for q in queries:
            try:
                for r in ddgs.text(q, max_results=per_query):
                    raw.append(
                        SourceHit(
                            title=_normalize_whitespace(str(r.get("title", ""))),
                            url=str(r.get("href", "") or r.get("url", "")),
                            snippet=_normalize_whitespace(str(r.get("body", ""))),
                        )
                    )
            except Exception:
                continue

    merged: dict[str, SourceHit] = {}
    for hit in raw:
        if not hit.url or not hit.url.startswith(("http://", "https://")):
            continue
        key = hit.url.split("#", 1)[0].rstrip("/")
        if key not in merged:
            merged[key] = hit
        else:
            if len(hit.snippet) > len(merged[key].snippet):
                merged[key] = SourceHit(
                    title=hit.title or merged[key].title,
                    url=merged[key].url,
                    snippet=hit.snippet or merged[key].snippet,
                )

    ordered = list(merged.values())
    return queries, ordered


def build_summary(topic: str, hits: list[SourceHit], max_chars: int = 900) -> str:
    if not hits:
        return (
            "未检索到可用的公开网页摘要。请检查网络，或换一个更具体的关键词后重试。"
        )

    parts: list[str] = []
    parts.append(
        f"以下摘要由公开检索结果自动拼接而成，主题：「{topic}」。"
        "内容未经过大模型重写，请在定稿前自行核对来源。"
    )
    for h in hits[:5]:
        line = f"{h.title}（{_host(h.url)}）：{h.snippet}"
        parts.append(line)

    text = " ".join(parts)
    if len(text) <= max_chars:
        return text
    return text[: max_chars - 1].rstrip() + "…"
