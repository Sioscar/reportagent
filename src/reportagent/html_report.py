from __future__ import annotations

from importlib import resources

from jinja2 import Environment, BaseLoader, select_autoescape

from .models import ReportPayload


def render_html(payload: ReportPayload) -> str:
    tpl_text = resources.files("reportagent").joinpath("templates/report.html.j2").read_text(encoding="utf-8")
    env = Environment(
        loader=BaseLoader(),
        autoescape=select_autoescape(["html", "xml"]),
    )
    template = env.from_string(tpl_text)
    return template.render(
        topic=payload.topic,
        generated_at=payload.generated_at,
        summary=payload.summary,
        findings=payload.findings,
        queries_used=payload.queries_used,
    )
