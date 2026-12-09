#!/usr/bin/env python3
"""Refresh the project gallery in both profile READMEs."""

import json
from html import escape
from pathlib import Path


ROOT = Path(__file__).resolve().parent
START = "<!-- project-gallery:start -->"
END = "<!-- project-gallery:end -->"


def project_thumbnail(project):
    filename, url, _, *labels = project
    title = escape(labels[0] if labels else Path(filename).stem)
    image = (
        f'<img src="images/{escape(filename)}" alt="{title}" title="{title}" '
        'width="116" height="65">'
    )
    return f'<a href="{escape(url)}">{image}</a>' if url else image


def main():
    projects = json.loads((ROOT / "info.json").read_text(encoding="utf-8"))
    thumbnails = [project_thumbnail(project) for project in projects if project[2]]
    gallery = "\n".join(['<p align="center">', *thumbnails, "</p>"]) if thumbnails else ""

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
