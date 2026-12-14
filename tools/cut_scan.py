"""Cut candidates: entities (monster and weapon configs, AI code folders, class ids, script classes, levels,
multiplayer maps) that existed during development and are gone, or switched off, in the retail state (build 2947).

Snapshots: the last original commit of every month 2002-01 .. 2007-02 plus the 2947 tag. Config files are matched
by lower-case base name, so moves between xrStalker, xrStalkerNew, xr_3da/xrGame and Config/... are not cuts.
For every entity gone at the end, the commit that removed it is searched between the last snapshot that has it and
the next one.

Usage: python tools/cut_scan.py [REPO]  -> analysis/cut_candidates.json, analysis/cut_candidates.tsv
"""
import collections
import json
import os
import re
import subprocess
import sys
from pathlib import Path

NOTES = Path(__file__).resolve().parent.parent
REPO = Path(sys.argv[1]) if len(sys.argv) > 1 else NOTES.parent / "xray-vss-archive"
ENV = dict(os.environ, TZ="UTC-3")
END = "refs/original-tags/build-2947"
SKIP_DIRS = ("dRay/", "!old/", "Editors/", "Editor/", "Editor_Tools/", "xrStalkerOld/", "Dima/", "personal")


def git(*a):
    return subprocess.run(["git", "-C", str(REPO), *a], capture_output=True, text=True, encoding="utf-8",
                          errors="replace", env=ENV).stdout


def snapshots():
    out = []
    for y in range(2002, 2008):
        for m in range(1, 13):
            if (y, m) > (2007, 2):
                break
            nxt = f"{y + (m == 12)}-{m % 12 + 1:02d}-01"
            sha = git("rev-list", "-1", f"--before={nxt} 00:00:00 +0300", "original/default").strip()
            if sha:
                out.append((f"{y}-{m:02d}", sha))
    out.append(("2947", git("rev-parse", END + "^{commit}").strip()))
    return out


def find(files, rx):
    return [f for f in files if re.search(rx, f, re.I) and not f.startswith(SKIP_DIRS)]


def ltx_list(text, section):
    """Entries of an .ltx list section: {name: active?}"""
    res, inside = {}, False
    for line in text.splitlines():
        s = line.strip()
        if s.startswith("["):
            inside = s.lower().startswith(f"[{section}]")
            continue
        if inside and s:
            active = not s.startswith(";")
            name = s.lstrip(";").split(";")[0].split("=")[0].strip()
            if re.fullmatch(r"[\w\-]+", name):
                res[name] = res.get(name, False) or active
    return res


def entities(sha):
    files = git("ls-tree", "-r", "--name-only", sha).splitlines()
    ent = {}
    for f in find(files, r"/m_[\w]+\.ltx$|^[^/]*/m_[\w]+\.ltx$"):
        ent[("creature config", Path(f).name.lower())] = True
    for f in find(files, r"(^|/)w_[\w]+\.ltx$"):
        ent[("weapon config", Path(f).name.lower())] = True
    for f in files:
        m = re.match(r"xr_3da/xrGame/ai/(?:monsters/)?([^/]+)/", f, re.I)
        if m and "." not in m.group(1):
            ent[("AI code folder", m.group(1).lower())] = True
    clsid = git("show", f"{sha}:xr_3da/xrGame/clsid_game.h")
    for name in re.findall(r"^\s*#define\s+(CLSID_\w+)", clsid, re.M):
        ent[("class id", name)] = True
    for f in find(files, r"Scripts/class_registrator\.script$")[:1]:
        for cls in re.findall(r'^\s*cs_register\s*\(.*?"\s*,\s*"(\w+)"\s*\)', git("show", f"{sha}:{f}"), re.M):
            ent[("script class", cls)] = True
    for f in find(files, r"Config/game_levels\.ltx$")[:1]:
        text = git("show", f"{sha}:{f}")
        ids = ltx_list(text, "levels")
        names = dict(re.findall(r"^\s*\[(level\d+)\][^\[]*?^\s*name\s*=\s*([\w\-]+)", text, re.M | re.S))
        for i, active in ids.items():
            ent[("level", names.get(i, i))] = active
    for f in find(files, r"Config/game_maps_mp\.ltx$")[:1]:
        for name, active in ltx_list(git("show", f"{sha}:{f}"), "level_maps_mp").items():
            ent[("multiplayer map", name)] = active
    return ent


def removal(kind, name, a, b):
    """The commit between snapshots a and b that removed (or commented out) the entity."""
    rng = f"{a}..{b}"
    if kind in ("creature config", "weapon config"):
        out = git("log", "--diff-filter=D", "--name-only", "--format=@%H %ad %an", "--date=format-local:%Y-%m-%d",
                  rng)
        cur = None
        for line in out.splitlines():
            if line.startswith("@"):
                cur = line[1:]
            elif Path(line).name.lower() == name:
                return cur
        return None
    token = name
    out = git("log", "-S", token, "--format=%H %ad %an", "--date=format-local:%Y-%m-%d", rng)
    lines = out.splitlines()
    return lines[-1] if lines else None


def main():
    snaps = snapshots()
    seen = collections.defaultdict(dict)      # entity -> {label: active}
    for label, sha in snaps:
        for k, active in entities(sha).items():
            seen[k][label] = active
        print(label, len([k for k in seen if label in seen[k]]), file=sys.stderr)
    labels = [s[0] for s in snaps]
    shas = dict(snaps)
    res = []
    for k, pres in seen.items():
        end = pres.get("2947")
        if end:
            continue
        present = [l for l in labels if pres.get(l)]
        if not present:
            continue
        last = present[-1]
        nxt = labels[labels.index(last) + 1]
        r = {"kind": k[0], "name": k[1], "first": present[0], "last": last,
             "status": "switched off" if end is False else "gone",
             "months_present": len(present), "gaps": len([l for l in labels[labels.index(present[0]):labels.index(last)]
                                                          if not pres.get(l)])}
        rm = removal(k[0], k[1], shas[last], shas[nxt])
        if rm:
            sha, date, who = rm.split(" ", 2)
            r.update(removed_sha=sha[:10], removed_date=date, removed_by=who)
        res.append(r)
    res.sort(key=lambda r: (r["kind"], r["last"], r["name"]))
    A = NOTES / "analysis"
    json.dump(res, open(A / "cut_candidates.json", "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)
    with open(A / "cut_candidates.tsv", "w", encoding="utf-8", newline="\n") as o:
        o.write("kind\tname\tstatus\tfirst\tlast\tmonths_present\tgaps\tremoved_sha\tremoved_date\tremoved_by\n")
        for r in res:
            o.write("\t".join(str(r.get(c, "")) for c in ("kind", "name", "status", "first", "last", "months_present",
                                                       "gaps", "removed_sha", "removed_date", "removed_by")) + "\n")
    print(len(res), "candidates;", collections.Counter(r["kind"] for r in res))


if __name__ == "__main__":
    main()
