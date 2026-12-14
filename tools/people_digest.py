"""Per-person digest for writing role profiles: stats from analysis/participants.json plus a sample of commit
subjects spread over the person's active time (largest commits of each month first).

Usage: python tools/people_digest.py [REPO] [OUT_DIR]   -> OUT_DIR/<person>.txt
"""
import collections, glob, json, os, subprocess, sys
from pathlib import Path

NOTES = Path(__file__).resolve().parent.parent
REPO = Path(sys.argv[1]) if len(sys.argv) > 1 else NOTES.parent / "xray-vss-archive"
OUT = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("C:/xr_seg/people")
PER_MONTH = 6

msg = {}
for f in glob.glob(str(NOTES / "messages" / "*.jsonl")):
    for l in open(f, encoding="utf-8"):
        d = json.loads(l)
        msg[d["sha"]] = d["message"].split("\n")[0]
stats = {p["name"]: p for p in json.load(open(NOTES / "analysis" / "participants.json", encoding="utf-8"))["people"]}
env = dict(os.environ, TZ="UTC")
log = subprocess.run(["git", "-C", str(REPO), "log", "--no-renames", "--shortstat", "--date=format-local:%Y-%m-%d",
                      "--format=@%H\t%an\t%ad", "original/default", "--until=2008-01-01"],
                     capture_output=True, text=True, encoding="utf-8", errors="replace", env=env).stdout
by = collections.defaultdict(lambda: collections.defaultdict(list))
cur = None
for line in log.splitlines():
    if line.startswith("@"):
        sha, a, d = line[1:].split("\t"); a = {"Sidorovich": "Sidorovych"}.get(a, a); cur = [sha, a, d, 0]
        by[a][d[:7]].append(cur)
    elif "changed" in line and cur:
        cur[3] = sum(int(t.split()[0]) for t in line.split(",")[1:] if t.strip())
OUT.mkdir(parents=True, exist_ok=True)
for name, p in stats.items():
    L = [f"# {name}", json.dumps({k: p[k] for k in ("commits", "share", "first", "last", "active_months", "per_year",
                                                    "lines_added_no_imports", "lines_removed_no_imports", "areas",
                                                    "areas_before_feb_2005", "areas_from_feb_2005", "builds")},
                                 ensure_ascii=False), ""]
    for month in sorted(by[name]):
        cs = sorted(by[name][month], key=lambda c: -c[3])
        seen = set(); picked = []
        for c in cs:
            s = msg.get(c[0], "")
            if s and s not in seen:
                seen.add(s); picked.append(c)
            if len(picked) >= PER_MONTH:
                break
        L.append(f"## {month}: {len(by[name][month])} commits")
        L += [f"{c[2]} {s}" for c in sorted(picked, key=lambda c: c[2]) for s in [msg.get(c[0], "")]]
    (OUT / f"{name.replace(' ', '_')}.txt").write_text("\n".join(L) + "\n", "utf-8")
print(len(stats), "digests ->", OUT)
