#!/usr/bin/env python3
"""Refresh the project gallery in both profile READMEs."""

import json
from html import escape
from pathlib import Path


ROOT = Path(__file__).resolve().parent
START = "<!-- project-gallery:start -->"
END = "<!-- project-gallery:end -->"


CARDS_PER_ROW = 5


def project_thumbnail(project):
    filename, url, _, *details = project
    title = escape(details[0] if details else Path(filename).stem)
    image = (
        f'<img src="images/{escape(filename)}" alt="{title}" title="{title}" '
        'width="145" height="82">'
    )
    link = f'<a href="{escape(url)}">{image}</a>' if url else image
    featured = len(details) > 1 and details[1]
    return link, featured


def project_row(cards):
    has_featured = any(featured for _, featured in cards)
    if len(cards) == 1:
        span = f' colspan="{CARDS_PER_ROW}"'
    else:
        span = ""
    cells = []
    for image, featured in cards:
        marker = ""
        if has_featured:
            star = '<span title="Featured">⭐</span>' if featured else "&nbsp;"
            marker = f'<div align="right">{star}</div>'
        cells.append(f'<td align="center"{span}>{marker}{image}</td>')
    return "\n".join(["<tr>", *cells, "</tr>"])


def main():
    projects = json.loads((ROOT / "info.json").read_text(encoding="utf-8"))
    thumbnails = [project_thumbnail(project) for project in projects if project[2]]
    rows = [
        project_row(thumbnails[index : index + CARDS_PER_ROW])
        for index in range(0, len(thumbnails), CARDS_PER_ROW)
    ]
    gallery = "\n".join(['<div align="center">', "<table>", *rows, "</table>", "</div>"]) if rows else ""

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
