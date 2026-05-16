from __future__ import annotations

import argparse
from pathlib import Path

from .html_report import render_html
from .models import ReportPayload
from .research import build_summary, collect_sources
from .word_export import write_docx


def main() -> None:
    parser = argparse.ArgumentParser(
        description="MVP：根据一句话需求做简易公开网页调研，生成 HTML；可选导出 Word。",
    )
    parser.add_argument("topic", help="调研主题 / 客户需求的一句话描述")
    parser.add_argument(
        "-o",
        "--html-out",
        default="output/report.html",
        help="HTML 输出路径（默认：output/report.html）",
    )
    parser.add_argument(
        "--docx",
        dest="docx_out",
        default=None,
        help="若指定，则额外导出 Word（.docx）到该路径",
    )
    parser.add_argument(
        "--max-queries",
        type=int,
        default=3,
        help="检索查询条数上限（默认 3）",
    )
    parser.add_argument(
        "--per-query",
        type=int,
        default=6,
        help="每条查询最多保留的原始结果数（默认 6）",
    )
    args = parser.parse_args()

    queries, hits = collect_sources(
        args.topic,
        max_queries=args.max_queries,
        per_query=args.per_query,
    )
    summary = build_summary(args.topic, hits)
    payload = ReportPayload(
        topic=args.topic.strip(),
        generated_at=ReportPayload.utc_now(),
        summary=summary,
        findings=hits,
        queries_used=queries,
    )

    html_path = Path(args.html_out)
    html_path.parent.mkdir(parents=True, exist_ok=True)
    html_path.write_text(render_html(payload), encoding="utf-8")
    print(f"Wrote HTML: {html_path.resolve()}")

    if args.docx_out:
        docx_path = Path(args.docx_out)
        docx_path.parent.mkdir(parents=True, exist_ok=True)
        write_docx(str(docx_path), payload)
        print(f"Wrote DOCX: {docx_path.resolve()}")


if __name__ == "__main__":
    main()
