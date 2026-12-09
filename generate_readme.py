#!/usr/bin/env python3
"""Refresh the project gallery in both profile READMEs."""

import json
from html import escape
from pathlib import Path


ROOT = Path(__file__).resolve().parent
START = "<!-- project-gallery:start -->"
END = "<!-- project-gallery:end -->"


def project_cell(project):
    filename, url, _, *labels = project
    title = escape(labels[0] if labels else Path(filename).stem)
    image = f'<img src="images/{escape(filename)}" alt="{title}" width="300">'
    content = f"{image}<br><strong>{title}</strong>"
    if url:
        content = f'<a href="{escape(url)}">{content}</a>'
    return f'<td align="center">{content}</td>'


def main():
    projects = json.loads((ROOT / "info.json").read_text(encoding="utf-8"))
    cells = [project_cell(project) for project in projects if project[2]]
    rows = [
        "<tr>\n" + "\n".join(cells[i : i + 2]) + "\n</tr>"
        for i in range(0, len(cells), 2)
    ]
    gallery = "\n".join(["<table>", *rows, "</table>"]) if rows else ""

    for filename in ("README.md", "README_EN.md"):
        path = ROOT / filename
        source = path.read_text(encoding="utf-8")
        prefix, _, remaining = source.partition(START)
        _, end, suffix = remaining.partition(END)
        if not end:
            raise ValueError(f"Gallery markers missing in {filename}")
        updated = f"{prefix}{START}\n{gallery}\n{END}{suffix}"
        if updated != source:
            path.write_text(updated, encoding="utf-8")


if __name__ == "__main__":
    main()
