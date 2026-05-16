from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone


@dataclass
class SourceHit:
    title: str
    url: str
    snippet: str


@dataclass
class ReportPayload:
    """Shared structure for HTML and Word renderers."""

    topic: str
    generated_at: datetime
    summary: str
    findings: list[SourceHit] = field(default_factory=list)
    queries_used: list[str] = field(default_factory=list)

    @staticmethod
    def utc_now() -> datetime:
        return datetime.now(timezone.utc)
