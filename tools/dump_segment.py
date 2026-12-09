#!/usr/bin/env python3
"""
Dump the commits of one build segment into batch files for writing messages.

  python tools/dump_segment.py REPO build-1098 OUT_DIR [--max-chars 120000] [--diff-chars 5000]

The segment of build N = commits after the previous checkpoint (by date, builds.tsv) up to and including
the checkpoint of N, taken from `original/default`. Each batch file is plain text: per commit a header
(original sha, author, date, original VSS comment decoded from cp1251 mojibake), `--stat` and the diff
truncated to --diff-chars. Batches are cut by size so one batch fits one writing pass.
Also writes OUT_DIR/segment.json with the commit list and segment info.
"""
from __future__ import annotations

import argparse
import csv
import json
import subprocess
from pathlib import Path

NOTES = Path(__file__).resolve().parent.parent
SERVICE = ("Temporary file created by", "no comment")


def git(repo: Path, *args: str) -> str:
    r = subprocess.run(["git", *args], cwd=repo, capture_output=True)
    if r.returncode:
        raise RuntimeError(r.stderr.decode("utf-8", "replace"))
    return r.stdout.decode("utf-8", "replace")


def fix_mojibake(s: str) -> str:
    """cp1251 text that was read as latin-1 → proper Cyrillic."""
    if any(0xC0 <= ord(c) <= 0xFF for c in s):
        try:
            return s.encode("latin-1").decode("cp1251")
        except (UnicodeEncodeError, UnicodeDecodeError):
            pass
    return s


def segments() -> list[dict]:
    rows = [r for r in csv.DictReader(open(NOTES / "builds.tsv", encoding="utf-8"), delimiter="\t")
            if r["original_sha"] != "-"]
    out, prev = [], None
    for r in rows:
        out.append({"tag": f"build-{r['build']}", "sha": r["original_sha"], "date": r["xrcore_date"],
                    "prev_tag": prev["tag"] if prev else None, "prev_sha": prev["sha"] if prev else None})
        prev = out[-1]
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("repo", type=Path)
    ap.add_argument("tag")
    ap.add_argument("out", type=Path)
    ap.add_argument("--max-chars", type=int, default=120000)
    ap.add_argument("--diff-chars", type=int, default=5000)
    ap.add_argument("--skip", type=Path, action="append", default=[],
                    help="draft *.jsonl whose shas are already written: kept in segment.json, not in batches")
    a = ap.parse_args()

    seg = next(s for s in segments() if s["tag"] == a.tag)
    rng = f"{seg['prev_sha']}..{seg['sha']}" if seg["prev_sha"] else seg["sha"]
    shas = git(a.repo, "rev-list", "--reverse", rng).split()
    a.out.mkdir(parents=True, exist_ok=True)
    skip = {json.loads(l)["sha"] for f in a.skip for l in f.read_text("utf-8").splitlines() if l.strip()}

    batches: list[list[str]] = [[]]
    size = 0
    commits = []
    skipped = 0
    for sha in shas:
        meta = git(a.repo, "log", "-1", "--format=%an%x00%ad%x00%B", "--date=iso", sha).split("\x00")
        author, date, orig = meta[0], meta[1], fix_mojibake(meta[2].strip())
        if sha in skip:
            vss = "" if not orig or orig.startswith(SERVICE) else orig
            commits.append({"sha": sha, "author": author, "date": date, "vss_comment": vss,
                            "service": bool(orig) and orig.startswith(SERVICE[0])})
            skipped += 1
            continue
        stat = git(a.repo, "show", "--format=", "--stat=200", "--stat-graph-width=8", "--summary", sha).rstrip()
        nfiles = stat.count("\n")
        if nfiles > 40:  # bulk import: list directories, not the diff
            dirs = git(a.repo, "show", "--format=", "--name-only", sha).split("\n")
            tops: dict[str, int] = {}
            for p in filter(None, dirs):
                k = "/".join(p.split("/")[:2])
                tops[k] = tops.get(k, 0) + 1
            diff = "BULK COMMIT, files per directory:\n" + "\n".join(
                f"  {k}: {v}" for k, v in sorted(tops.items()))
            stat = stat.splitlines()[-1]
        else:
            diff = git(a.repo, "show", "--format=", "--no-color", "-U3", sha)
            if len(diff) > a.diff_chars:
                diff = diff[:a.diff_chars] + f"\n... [diff truncated, {len(diff)} chars total]"
        block = (f"=== COMMIT {sha}\nAuthor: {author}\nDate: {date}\n"
                 f"VSS comment: {orig if orig else '(none)'}\n\n{stat}\n\n{diff}\n\n")
        if size + len(block) > a.max_chars and batches[-1]:
            batches.append([])
            size = 0
        batches[-1].append(block)
        size += len(block)
        vss = "" if not orig or orig.startswith(SERVICE) else orig
        commits.append({"sha": sha, "author": author, "date": date, "vss_comment": vss,
                        "service": bool(orig) and orig.startswith(SERVICE[0])})

    for i, b in enumerate(batches, 1):
        (a.out / f"batch-{i:03d}.txt").write_text("".join(b), "utf-8")
    (a.out / "segment.json").write_text(json.dumps(
        {**seg, "commits": commits, "batches": len(batches)}, ensure_ascii=False, indent=1), "utf-8")
    print(f"{a.tag}: {len(shas)} commits ({skipped} already drafted), {len(batches)} batches -> {a.out}")


if __name__ == "__main__":
    main()
