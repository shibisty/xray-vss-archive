#!/usr/bin/env python3
"""
Render final tag texts: tags/<tag>.md = title line + templates/header.md + builds/<tag>.md body +
templates/footer.md, for builds/build-*.md and unofficial/no-*.md. builds/<tag>.md starts with the title line (first line = tag subject), then the body.

  python tools/render_tags.py
"""
from pathlib import Path

NOTES = Path(__file__).resolve().parent.parent


def main():
    header = (NOTES / "templates/header.md").read_text("utf-8").strip()
    footer = (NOTES / "templates/footer.md").read_text("utf-8").strip()
    out = NOTES / "tags"
    out.mkdir(exist_ok=True)
    for f in sorted((NOTES / "builds").glob("build-*.md")) + sorted((NOTES / "unofficial").glob("no-*.md")):
        title, _, body = f.read_text("utf-8").partition("\n")
        text = f"{title.strip()}\n\n{header}\n\n{body.strip()}\n\n---\n\n{footer}\n"
        (out / f.name).write_text(text, "utf-8", newline="\n")
        print(f.name)


if __name__ == "__main__":
    main()
