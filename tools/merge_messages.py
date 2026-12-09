#!/usr/bin/env python3
"""
Assemble final messages of a segment from drafts.

  python tools/merge_messages.py SEGMENT_DIR [--carry-to OTHER_SEGMENT_DIR]

--carry-to: drafts whose sha is not in this segment (because a checkpoint was moved after the drafts were
written) are appended to OTHER_SEGMENT_DIR/draft-carry.jsonl instead of failing; dump_segment.py --skip then
leaves those commits out of the other segment's batches.

SEGMENT_DIR holds segment.json (from dump_segment.py) and draft-*.jsonl, one object per commit:
  {"sha": "<original sha>", "subject": "<area>: <English subject>", "en": "<English body>", "ru": "<Russian>"}

Checks: every commit of the segment has exactly one draft, no foreign shas, subject has an area and is
<= 72 chars, en/ru are not empty, ru contains Cyrillic. Adds the trailers and writes
messages/<tag>.jsonl in the notes branch.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

NOTES = Path(__file__).resolve().parent.parent


def build_message(d: dict, seg: dict, c: dict) -> str:
    prev = seg["prev_tag"] or "archive start"
    parts = [d["subject"].strip(), d["en"].strip(), d["ru"].strip()]
    trailers = [f"Build: {seg['tag']} segment ({prev} → {seg['tag']}, xrCore {seg['date']})"]
    if c["vss_comment"]:
        trailers.append("VSS-Comment: " + c["vss_comment"].replace("\n", "\n  "))
    if c.get("service"):
        trailers.append("VSS-Service: yes")
    return "\n\n".join(parts) + "\n\n" + "\n".join(trailers) + "\n"


def main():
    sd = Path(sys.argv[1])
    seg = json.loads((sd / "segment.json").read_text("utf-8"))
    commits = {c["sha"]: c for c in seg["commits"]}
    drafts: dict[str, dict] = {}
    errors = []
    carry_to = Path(sys.argv[sys.argv.index("--carry-to") + 1]) if "--carry-to" in sys.argv else None
    carried: list[str] = []
    for f in sorted(sd.glob("draft-*.jsonl")):
        for n, line in enumerate(f.read_text("utf-8").splitlines(), 1):
            if not line.strip():
                continue
            try:
                d = json.loads(line)
            except json.JSONDecodeError as e:
                errors.append(f"{f.name}:{n}: bad JSON: {e}")
                continue
            sha = d.get("sha", "")
            full = [s for s in commits if s.startswith(sha)] if len(sha) >= 7 else []
            if len(full) != 1:
                if carry_to is not None and len(sha) == 40:
                    carried.append(line)  # belongs to another segment (checkpoint moved)
                    continue
                errors.append(f"{f.name}:{n}: sha {sha!r} is not a commit of {seg['tag']}")
                continue
            sha = full[0]
            if sha in drafts:
                errors.append(f"{f.name}:{n}: duplicate {sha[:10]}")
            subj = d.get("subject", "").strip()
            if not re.match(r"^[\w./!+-]+(?:(?:, |[ /])[\w./!+-]+)*: \S", subj) or "\n" in subj:
                errors.append(f"{f.name}:{n}: {sha[:10]}: subject needs '<area>: ...': {subj!r}")
            if len(subj) > 72:
                errors.append(f"{f.name}:{n}: {sha[:10]}: subject is {len(subj)} chars")
            if not d.get("en", "").strip():
                errors.append(f"{f.name}:{n}: {sha[:10]}: empty en")
            if not re.search(r"[а-яА-ЯёЁ]", d.get("ru", "")):
                errors.append(f"{f.name}:{n}: {sha[:10]}: ru has no Cyrillic")
            drafts[sha] = d
    missing = [s for s in commits if s not in drafts]
    if missing:
        errors.append(f"{len(missing)} commits without a draft, first: {[m[:10] for m in missing[:10]]}")
    if errors:
        print("\n".join(errors[:60]))
        print(f"\n{len(errors)} problem(s); nothing written")
        sys.exit(1)
    out = NOTES / "messages" / f"{seg['tag']}.jsonl"
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        for c in seg["commits"]:
            msg = build_message(drafts[c["sha"]], seg, c)
            f.write(json.dumps({"sha": c["sha"], "message": msg}, ensure_ascii=False) + "\n")
    print(f"{seg['tag']}: {len(commits)} messages -> {out}")
    if carried:
        carry_to.mkdir(parents=True, exist_ok=True)
        cf = carry_to / "draft-carry.jsonl"
        with open(cf, "a", encoding="utf-8", newline="\n") as f:
            f.write("\n".join(carried) + "\n")
        print(f"{len(carried)} drafts of other segments carried to {cf}")


if __name__ == "__main__":
    main()
