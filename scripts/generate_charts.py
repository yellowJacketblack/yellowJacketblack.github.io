#!/usr/bin/env python3
"""generate_charts.py — build Plotly HTML charts from parsed_metrics.json.

Lives in yellowJacketblack.github.io because this repo serves the charts.
Reads the JSON emitted by G-agent's parse_reports.py.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import plotly.graph_objects as go

CHART_STYLE = {
    "github":     "grouped_cumulative",
    "github_age": "stacked",
    "spam":       "stacked_line",
    "promo":      "stacked",
    "receipt":    "grouped_verb",
    "shein":      "stacked",
    "support":    "grouped_verb",
}
DEFAULT_STYLE = "stacked"

COLORS = {
    "search":     "#9b59b6",
    "read":       "#3498db",
    "act":        "#2ecc71",
    "verb":       "#e74c3c",
    "cumulative": "#f1c40f",
}


def _style(fig: go.Figure, title: str) -> go.Figure:
    fig.update_layout(
        title={"text": title, "font": {"size": 20, "color": "#9b59b6"}},
        plot_bgcolor="rgba(10,10,10,0.9)",
        paper_bgcolor="rgba(10,10,10,0.9)",
        font={"color": "#bdc3c7"},
        xaxis=dict(title="Date", tickangle=45, gridcolor="rgba(155,89,182,0.12)"),
        legend=dict(bgcolor="rgba(10,10,10,0.8)", y=0.99, x=0.01),
        hovermode="x unified",
        margin=dict(l=60, r=60, t=60, b=60),
    )
    return fig


def build_chart(skill: str, payload: dict, style: str) -> go.Figure:
    dates = payload["dates"]
    s = payload["series"][skill]
    fig = go.Figure()

    if style == "grouped_cumulative":
        fig.add_trace(go.Bar(x=dates, y=s["search"], name="Searches", marker_color=COLORS["search"]))
        fig.add_trace(go.Bar(x=dates, y=s["read"],   name="Reads",    marker_color=COLORS["read"]))
        fig.add_trace(go.Bar(x=dates, y=s["act"],    name="Actions",  marker_color=COLORS["act"]))
        fig.add_trace(go.Scatter(
            x=dates, y=s["cumulative_act"], name="Cumulative actions",
            mode="lines+markers", yaxis="y2",
            line=dict(color=COLORS["cumulative"], width=3),
        ))
        fig.update_layout(barmode="group",
                          yaxis2=dict(title="Cumulative", overlaying="y", side="right"))

    elif style == "stacked_line":
        fig.add_trace(go.Bar(x=dates, y=s["search"], name="Searches", marker_color=COLORS["search"]))
        fig.add_trace(go.Bar(x=dates, y=s["read"],   name="Reads",    marker_color=COLORS["read"]))
        fig.add_trace(go.Bar(x=dates, y=s["act"],    name="Actions",  marker_color=COLORS["act"]))
        fig.add_trace(go.Scatter(
            x=dates, y=s["cumulative_read"], name="Cumulative reads",
            mode="lines+markers", yaxis="y2",
            line=dict(color=COLORS["cumulative"], width=3),
        ))
        fig.update_layout(barmode="stack",
                          yaxis2=dict(title="Cumulative", overlaying="y", side="right"))

    elif style == "grouped_verb":
        verb_key   = "actions_archive" if skill == "receipt" else "actions_notify"
        verb_label = "Archived"        if skill == "receipt" else "Notified"
        fig.add_trace(go.Bar(x=dates, y=s["search"], name="Searches", marker_color=COLORS["search"]))
        fig.add_trace(go.Bar(x=dates, y=s["read"],   name="Reads",    marker_color=COLORS["read"]))
        fig.add_trace(go.Bar(x=dates, y=s["act"],    name="Actions",  marker_color=COLORS["act"]))
        fig.add_trace(go.Scatter(
            x=dates, y=s.get(verb_key, []), name=verb_label,
            mode="lines+markers", yaxis="y2",
            line=dict(color=COLORS["verb"], width=3),
        ))
        fig.update_layout(barmode="group",
                          yaxis2=dict(title=verb_label, overlaying="y", side="right"))

    else:
        fig.add_trace(go.Bar(x=dates, y=s["search"], name="Searches", marker_color=COLORS["search"]))
        fig.add_trace(go.Bar(x=dates, y=s["read"],   name="Reads",    marker_color=COLORS["read"]))
        fig.add_trace(go.Bar(x=dates, y=s["act"],    name="Actions",  marker_color=COLORS["act"]))
        fig.update_layout(barmode="stack")

    return _style(fig, f"{skill.replace('_', ' ').title()} — daily totals")


def write_embed(skills: list[str], out: Path) -> None:
    out.parent.mkdir(parents=True, exist_ok=True)
    blocks = []
    for skill in skills:
        title = skill.replace("_", " ").title()
        blocks.append(
            f'<div class="viz-box">\n'
            f'  <h4>{title}</h4>\n'
            f'  <iframe src="assets/charts/{skill}_chart.html"\n'
            f'          title="{title}"\n'
            f'          style="width:100%;height:420px;border:none;border-radius:5px;"></iframe>\n'
            f'</div>'
        )
    out.write_text(
        "<!-- Paste each block into the matching .viz-box in project3.html -->\n"
        + "\n\n".join(blocks) + "\n",
        encoding="utf-8",
    )


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Render G-agent metrics as Plotly HTML")
    ap.add_argument("--metrics", type=Path, default=Path("parsed_metrics.json"))
    ap.add_argument("--out", type=Path, default=Path("assets/charts"))
    args = ap.parse_args(argv)

    if not args.metrics.is_file():
        print(f"error: {args.metrics} not found", file=sys.stderr)
        return 2

    payload = json.loads(args.metrics.read_text(encoding="utf-8"))
    skills = payload.get("skills", [])
    if not skills:
        print("error: no skills in metrics file", file=sys.stderr)
        return 2

    args.out.mkdir(parents=True, exist_ok=True)
    for skill in skills:
        style = CHART_STYLE.get(skill, DEFAULT_STYLE)
        fig = build_chart(skill, payload, style)
        path = args.out / f"{skill}_chart.html"
        fig.write_html(
            path,
            include_plotlyjs="cdn",
            full_html=True,
            config={"displayModeBar": True, "responsive": True},
        )
        print(f"chart: {path}")

    embed = args.out / "embed_snippets.html"
    write_embed(skills, embed)
    print(f"embed: {embed}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
