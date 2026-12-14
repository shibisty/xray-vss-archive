"""Where the bugs of the retail 1.0000 came from: for every check-in after build 2947 (patch 1.0001 and the tail),
blame the lines it changed or removed in its parent and find the commits that wrote them, with the official build
in which each of those lines first shipped.

Usage: python tools/release_bugs.py [REPO]  -> analysis/release_bugs_raw.json
Mirror folders (dRay copies, xrStalkerOld) are skipped. Pure additions have no origin and are listed as such.
"""
import collections
import csv
import json
import os
import re
import subprocess
import sys
from pathlib import Path

NOTES = Path(__file__).resolve().parent.parent
REPO = Path(sys.argv[1]) if len(sys.argv) > 1 else NOTES.parent / "xray-vss-archive"
ENV = dict(os.environ, TZ="UTC-3")
SKIP = ("xr_3da/xrGame/dRay/", "xrStalkerOld/", "Editors/")


def git(*a):
    return subprocess.run(["git", "-C", str(REPO), *a], capture_output=True, text=True, encoding="utf-8",
                          errors="replace", env=ENV).stdout


def main():
    msgs = {}
    for f in (NOTES / "messages").glob("*.jsonl"):
        for l in open(f, encoding="utf-8"):
            d = json.loads(l)
            msgs[d["sha"]] = d["message"].split("\n")[0]
    # official builds in order, by original sha: a commit "first shipped" in the first build whose tag contains it
    builds = [r for r in csv.DictReader(open(NOTES / "builds.tsv", encoding="utf-8"), delimiter="\t")
              if r["original_sha"] != "-" and re.fullmatch(r"\d+(-may)?", r["build"])]
    builds.sort(key=lambda r: git("log", "-1", "--format=%ct", r["original_sha"]).strip())
    order = {}
    for r in builds:
        for sha in git("rev-list", r["original_sha"]).split():
            order.setdefault(sha, r["build"])
    end = git("rev-parse", "refs/original-tags/build-2947^{commit}").strip()
    fixes = git("log", "--reverse", "--format=%H\t%ad\t%an", "--date=format-local:%Y-%m-%d %H:%M",
                f"{end}..original/default", "--until=2008-01-01").splitlines()
    out = []
    for line in fixes:
        sha, date, author = line.split("\t")
        rec = {"sha": sha[:10], "date": date, "author": author, "subject": msgs.get(sha, ""),
               "segment": "patch 1.0001" if order_patch(sha) else "tail", "files": [], "origins": []}
        diff = git("diff", "-U0", "--no-renames", f"{sha}^", sha)
        cur = None
        hunks = collections.defaultdict(list)
        for d in diff.splitlines():
            if d.startswith("--- a/"):
                cur = d[6:]
            elif d.startswith("--- /dev/null"):
                cur = None
            elif d.startswith("@@") and cur and not cur.startswith(SKIP):
                m = re.match(r"@@ -(\d+)(?:,(\d+))? \+", d)
                start, cnt = int(m.group(1)), int(m.group(2) or 1)
                hunks[cur].append((start, cnt))
        for f in re.findall(r"^\+\+\+ b/(.+)$", diff, re.M):
            if not f.startswith(SKIP):
                rec["files"].append(f)
        agg = collections.Counter()
        for f, hs in hunks.items():
            for start, cnt in hs:
                if cnt == 0:
                    continue
                por = git("blame", "-w", "--line-porcelain", "-L", f"{start},+{cnt}", f"{sha}^", "--", f)
                for o in re.findall(r"^([0-9a-f]{40}) \d+ \d+", por, re.M):
                    agg[(o, f)] += 1
        for (o, f), n in agg.most_common():
            od, oa = git("log", "-1", "--format=%ad\t%an", "--date=format-local:%Y-%m-%d", o).strip().split("\t")
            rec["origins"].append({"sha": o[:10], "date": od, "author": oa, "file": f, "lines": n,
                                   "first_build": order.get(o, "after 2947"),
                                   "subject": msgs.get(o, "")})
        out.append(rec)
        print(sha[:10], len(rec["origins"]), file=sys.stderr)
    json.dump(out, open(NOTES / "analysis" / "release_bugs_raw.json", "w", encoding="utf-8", newline="\n"),
              ensure_ascii=False, indent=1)
    print(len(out), "fix commits,", sum(len(r["origins"]) for r in out), "origins")


PATCH_END = None


def order_patch(sha):
    global PATCH_END
    if PATCH_END is None:
        p = git("rev-parse", "refs/original-tags/build-2947-patch1^{commit}").strip()
        PATCH_END = set(git("rev-list", p).split())
    return sha in PATCH_END


if __name__ == "__main__":
    main()
