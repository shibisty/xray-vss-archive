"""Renderer activity of the VSS history, per day and per official-build segment.

Usage: python tools/render_activity.py [REPO] [OUT_DIR]     (defaults: ../xray-vss-archive, analysis/)

A file change counts as renderer work when participant_stats.category() puts it in "render" (xrRender_R1/R2,
blenders, shaders, TestBed, the render sources of xr_3da) after collapsing VSS mirror copies. Writes
OUT_DIR/render_daily.csv (date, commits, files, lines, authors, last original sha of the day) and
OUT_DIR/render_segments.csv (per official segment: render commits, lines, active days).
"""
import collections, csv, subprocess, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import participant_stats as ps

NOTES = Path(__file__).resolve().parent.parent
REPO = Path(sys.argv[1]) if len(sys.argv) > 1 else NOTES.parent / "xray-vss-archive"
OUT = Path(sys.argv[2]) if len(sys.argv) > 2 else NOTES / "analysis"


def main():
    ps.REPO = REPO
    builds, seg_of = ps.segments()
    log = subprocess.run(["git", "-C", str(REPO), "log", "--reverse", "--no-renames", "--numstat",
                          "--date=format-local:%Y-%m-%d", "--format=@%H\t%an\t%ad", "original/default"],
                         capture_output=True, text=True, encoding="utf-8", errors="replace", check=True, env=ps.ENV).stdout
    day = collections.defaultdict(lambda: {"commits": set(), "files": 0, "lines": 0, "authors": collections.Counter(),
                                           "last": None, "areas": collections.Counter()})
    seg = collections.defaultdict(lambda: {"commits": set(), "lines": 0, "days": set()})
    cur = None
    for line in log.splitlines():
        if line.startswith("@"):
            sha, author, date = line[1:].split("\t")
            cur = None if date >= "2008" else (sha, ps.ALIASES.get(author, author), date, set())
            continue
        if not line.strip() or cur is None:
            continue
        sha, author, date, seen = cur
        a, r, path = line.split("\t", 2)
        if ps.NOISE.search(path):
            continue
        key = ps.normalize(path)
        if key in seen:
            continue
        seen.add(key)
        if ps.category(key if key.startswith("xr_3da/xrGame/") else path) != "render":
            continue
        n = 0 if a == "-" else int(a) + int(r)
        if n > ps.IMPORT_LINES:
            n = 0
        d = day[date]
        d["commits"].add(sha); d["files"] += 1; d["lines"] += n; d["authors"][author] += 1; d["last"] = sha
        parts = path.split("/")
        d["areas"]["/".join(parts[:2]) if parts[0] == "xr_3da" and len(parts) > 2 else parts[0]] += 1
        s = seg[seg_of.get(sha, "after")]
        s["commits"].add(sha); s["lines"] += n; s["days"].add(date)
    OUT.mkdir(exist_ok=True)
    with open(OUT / "render_daily.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["date", "commits", "files", "lines", "authors", "areas", "last_original_sha"])
        for k in sorted(day):
            d = day[k]
            w.writerow([k, len(d["commits"]), d["files"], d["lines"],
                        " ".join(f"{a}:{n}" for a, n in d["authors"].most_common()),
                        " ".join(f"{a}:{n}" for a, n in d["areas"].most_common(3)), d["last"]])
    with open(OUT / "render_segments.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["segment", "render_commits", "render_lines", "render_days"])
        for b in builds + ["after"]:
            s = seg.get(b)
            if s:
                w.writerow([b, len(s["commits"]), s["lines"], len(s["days"])])
    print(f"{len(day)} days with renderer work -> {OUT}")


if __name__ == "__main__":
    main()
