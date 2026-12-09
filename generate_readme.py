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
    if len(details) > 1 and details[1]:
        image += ' <sup title="Featured">⭐</sup>'
    return f'<a href="{escape(url)}">{image}</a>' if url else image


def main():
    projects = json.loads((ROOT / "info.json").read_text(encoding="utf-8"))
    thumbnails = [project_thumbnail(project) for project in projects if project[2]]
    rows = [
        "\n".join(thumbnails[index : index + CARDS_PER_ROW])
        for index in range(0, len(thumbnails), CARDS_PER_ROW)
    ]
    gallery = '<p align="center">\n' + "\n<br>\n".join(rows) + "\n</p>" if rows else ""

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
