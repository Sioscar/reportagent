from __future__ import annotations

from docx import Document
from docx.enum.text import WD_PARAGRAPH_ALIGNMENT
from docx.shared import Pt

from .models import ReportPayload


def write_docx(path: str, payload: ReportPayload) -> None:
    doc = Document()
    style = doc.styles["Normal"]
    style.font.name = "Calibri"
    style.font.size = Pt(11)

    title = doc.add_heading(payload.topic, level=0)
    title.alignment = WD_PARAGRAPH_ALIGNMENT.LEFT

    meta = doc.add_paragraph()
    meta.add_run(
        f"生成时间（UTC）：{payload.generated_at.strftime('%Y-%m-%d %H:%M:%S')}"
    )

    if payload.queries_used:
        q = doc.add_paragraph()
        q.add_run("检索查询：").bold = True
        q.add_run("；".join(payload.queries_used))

    doc.add_heading("摘要", level=1)
    doc.add_paragraph(payload.summary)

    doc.add_heading("检索到的资料条目", level=1)
    for i, hit in enumerate(payload.findings, start=1):
        doc.add_heading(f"{i}. {hit.title or hit.url}", level=2)
        if hit.snippet:
            doc.add_paragraph(hit.snippet)
        p = doc.add_paragraph()
        p.add_run("链接：").bold = True
        p.add_run(hit.url)

    doc.save(path)
