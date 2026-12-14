"""Participant statistics for the X-Ray VSS archive.

Usage: python tools/participant_stats.py [REPO] [OUT_DIR]
  REPO     the xray-vss-archive checkout (default: ../xray-vss-archive)
  OUT_DIR  where to write the results (default: analysis/)

Reads branch original/default (VSS history only: commits dated before 2008) with `git log --numstat`, and
builds.tsv for the official build segments. Writes:
  participants.json   everything per person, for the README infographic later
  participants.md     summary tables
  team_monthly.csv    commits, active people and subsystem mix per month

"commits" are git commits (one VSS check-in each), "file changes" the files in them, with VSS mirror copies
of the same file in one commit counted once (see normalize()), and the editors' copies of engine sources
(Editors/<tool>/Engine) dropped when the original changed in the same commit. Line counts skip VSS probe files (~sak*.tmp),
source-control and project files and binaries; "lines (no imports)" also skips file check-ins over 5000 changed
lines, which are mostly imported libraries and generated files.
"""
import collections
import csv
import datetime as dt
import json
import os
import re
import subprocess
import sys
from pathlib import Path

NOTES = Path(__file__).resolve().parent.parent
REPO = Path(sys.argv[1]) if len(sys.argv) > 1 else NOTES.parent / "xray-vss-archive"
OUT = Path(sys.argv[2]) if len(sys.argv) > 2 else NOTES / "analysis"
SHARPE = "2005-02-01"          # Dean Sharpe's first visit / THQ postponement: start of February 2005
IMPORT_LINES = 5000
ENV = dict(os.environ, TZ="UTC-3")   # dates as days in UTC+3 (POSIX form; zone names are not understood by git here)

ALIASES = {"Sidorovich": "Sidorovych"}   # spelling variant of the same VSS user
SKIP_AUTHORS = {"Admin"}                  # post-conversion housekeeping

# ---- subsystems -------------------------------------------------------------------------------------------
NOISE = re.compile(r"(?i)(^|/)~sak[^/]*\.tmp$|\.(vspscc|vssscc|scc)$|(^|/)mssccprj\.scc$")
PROJECT = re.compile(r"(?i)\.(vcproj|sln|dsp|dsw|bpr|bpg|bpk|vcp|mak|mk|vcw|vsprops|user|suo|ncb|res|rc|def)$")
BINARY_EXT = re.compile(r"(?i)\.(lib|dll|exe|obj|pdb|bmp|tga|dds|jpg|png|ico|ogg|wav|ogf|ogm|xr|mpp|doc|xls|zip|rar|7z)$")
SHADER_EXT = re.compile(r"(?i)\.(s|ps|vs|hlsl|fx|vsh|psh|h_?shader)$")
RENDER_ROOT = re.compile(
    r"(?i)^(fstaticrender|render|r_|blender|sh_|shader|texture|resourcemanager|occrasterizer|hom|detail|light"
    r"|portal|wallmark|hw|f(basic|visual|progressive|skinned|hierrarhy|lod|treevisual|mesh|lightscontroller)"
    r"|skeletonx|psvisual|xr_efflensflare|xr_effgamma|xrimage|rain|environment|ps(library|system)|particle"
    r"|modelpool|xrdetail|xrclip|r2_|xr_3da_render)")
TOOLS_TOP = {"Editors", "Editor", "Editor_Tools", "AlexRR_Editor", "xrAI", "xrLC", "xrCompress", "xrPlugins",
             "Plugins", "xrQSlim", "xrOcclusion", "xrDO_Light", "utils", "Utils", "xrLC_options", "xrTextureList",
             "xrUpdate", "xrLauncher", "SDK", "xrSE_Factory"}
CORE_TOP = {"xrCore", "xrCDB", "xrSound", "xrParticles", "xrNetServer", "xrLUA", "xrLUA_JIT", "xrXMLParser",
            "xrFS", "xrODE", "OGG", "External Library", "xrCPU_Pipe", "xrGameSpy"}
GAME_AI = re.compile(r"(?i)^(ai_|alife|stalker|monster|movement|path|graph|level_graph|game_graph|sight|memory|"
                     r"danger|visual_memory|sound_memory|hit_memory|enemy|item_manager|cover|squad|agent|"
                     r"space_restr|smart_|patrol|setup_action|action_|motivation|state_|script_.*planner|"
                     r"object_handler|weapon_planner|ef_|xrServer_Objects_ALife|detail_path|level_path|"
                     r"game_location|restricted|restriction|selector|team_|group_|member_|wounded|critical_)")
GAME_UI = re.compile(r"(?i)^(ui|hud|map_|pda|encyclopedia|level_changer.*wnd|main_menu|string_table)")
GAME_PHYS = re.compile(r"(?i)^(ph(?!rase|antom)|physic|ik|car|helicopter|extendedgeom|mathutils|geom|dcylinder|dray|"
                       r"tri-collider|shell|bone|ragdoll|character|damagesource|level_bullet|bullet)")
GAME_MP = re.compile(r"(?i)^(game_(sv|cl)_|game_base|mp_|level_network|xrServer_process|xrServer_|net_|"
                     r"xrClient|ui.*(mp|buy|team|dm|ah|cs)|stalker_net|xrgamespy|gamespy|xrd3d9-null|"
                     r"xrstatisticconvert|weaponusage|game_.*statistic)")
SERVER_ENT = re.compile(r"(?i)^xrServer_(Objects|Entities|Entity)|^xrSE_")
GAME_OTHER_ROOT = re.compile(r"(?i)^(actor|weapon|entity|custommonster|inventory|level|game|missile|grenade|"
                             r"artifact|artefact|torch|bolt|explosive|eatable|outfit|trade|xrServer|xrClient)")
GAME_LUA = re.compile(r"(?i)^(script_|luabind|xrscript|ai_script)")

MIRROR = [(re.compile(r"^xr_3da/xrGame/dRay/xrGame/"), "xr_3da/xrGame/"),   # mirror copy of xrGame
          (re.compile(r"^xrStalker(Old|New)/"), "xrStalker/"),
          (re.compile(r"^Editors/!old/"), "Editors/")]                       # old editor tree kept in sync


def normalize(path):
    """Collapse VSS mirror copies so one change counts once per commit. Content files (ltx, script, xml) were
    kept in several shared folders at once (xrStalker/Config, xrStalkerOld, xr_3da/xrGame), so they are keyed
    by their name only."""
    for rx, repl in MIRROR:
        path = rx.sub(repl, path)
    low = path.lower()
    if low.endswith((".ltx", ".script", ".xml")):
        return "content:" + low.rsplit("/", 1)[-1]
    return path


EDITOR_COPY = re.compile(r"^Editors/[^/]+/Engine/|^Editors/[^/]+/[^/]+/Engine/")

CATS = ["render", "engine core", "AI/A-Life", "physics", "UI", "multiplayer", "game code", "Lua bindings",
        "scripts", "configs", "xml/text", "tools", "personal", "other"]


def category(path):
    parts = path.split("/")
    name = parts[-1]
    low = name.lower()
    top = parts[0]
    if low.endswith(".script"):
        return "scripts"
    if low.endswith(".ltx"):
        return "configs"
    if low.endswith(".xml"):
        return "xml/text"
    if SHADER_EXT.search(low) or "xrRender" in path or top == "TestBed" or "/Blenders/" in path:
        return "render"
    if top == "Dima":
        return "personal"
    if top in TOOLS_TOP or low.endswith(".dfm"):
        return "tools"
    if top in CORE_TOP:
        return "engine core"
    if top == "xr_3da":
        if len(parts) >= 3 and parts[1] == "xrGame":
            sub = parts[2] if len(parts) > 3 else ""
            if sub in {"AI"}:
                return "AI/A-Life"
            if sub in {"ui"}:
                return "UI" if not GAME_MP.search(name) else "multiplayer"
            if sub in {"dRay", "tri-colliderKNoOPC", "dCylinder", "Ik"}:
                return "physics"
            if sub in {"Stalker_net", "xrGameSpy", "GameSpy", "xrD3D9-Null", "xrStatisticConvert"}:
                return "multiplayer"
            if sub in {"luabind"}:
                return "Lua bindings"
            if SERVER_ENT.search(name):
                return "AI/A-Life"
            for cat, rx in (("multiplayer", GAME_MP), ("Lua bindings", GAME_LUA), ("AI/A-Life", GAME_AI),
                            ("physics", GAME_PHYS), ("UI", GAME_UI)):
                if rx.search(name):
                    return cat
            return "game code"
        if len(parts) >= 3 and parts[1] in {"Objects", "DLL"}:   # 2002: game objects before xrGame.dll
            if SERVER_ENT.search(name):
                return "AI/A-Life"
            for cat, rx in (("multiplayer", GAME_MP), ("AI/A-Life", GAME_AI), ("physics", GAME_PHYS),
                            ("UI", GAME_UI)):
                if rx.search(name):
                    return cat
            return "game code"
        if len(parts) >= 3 and parts[1] in {"xrCDB", "xrSound", "xrCPU_Pipe", "Collide", "StackTrace", "Physics"}:
            return "engine core"
        if len(parts) >= 3 and parts[1].lower().startswith("xrscript"):
            return "tools"
        if len(parts) == 2 and RENDER_ROOT.search(name):
            return "render"
        if len(parts) == 2:   # 2002: the game still lived in the exe
            if SERVER_ENT.search(name):
                return "AI/A-Life"
            for cat, rx in (("multiplayer", GAME_MP), ("AI/A-Life", GAME_AI), ("physics", GAME_PHYS),
                            ("UI", GAME_UI), ("game code", GAME_OTHER_ROOT)):
                if rx.search(name):
                    return cat
        return "engine core"
    if top.startswith("xrStalker"):
        return "other"
    return "other"


# ---- read history -------------------------------------------------------------------------------------------
def git(*args):
    return subprocess.run(["git", "-C", str(REPO), *args], capture_output=True, text=True, encoding="utf-8",
                          errors="replace", check=True, env=ENV).stdout


def segments():
    rows = [r for r in csv.DictReader(open(NOTES / "builds.tsv", encoding="utf-8"), delimiter="\t")
            if r["original_sha"] != "-"]
    seg_of = {}
    prev = None
    for r in rows:
        rng = f"{prev}..{r['original_sha']}" if prev else r["original_sha"]
        for sha in git("rev-list", rng).split():
            seg_of[sha] = r["build"]
        prev = r["original_sha"]
    return [r["build"] for r in rows], seg_of


def main():
    builds, seg_of = segments()
    log = git("log", "--reverse", "--no-renames", "--numstat", "--date=format-local:%Y-%m-%d",
              "--format=@%H\t%an\t%ad", "original/default")
    people = collections.defaultdict(lambda: {
        "checkins": 0, "commits": set(), "noise": 0, "days": set(), "months": set(), "per_year": collections.Counter(),
        "cats": collections.Counter(), "cats_before": collections.Counter(), "cats_after": collections.Counter(),
        "added": 0, "removed": 0, "added_ni": 0, "removed_ni": 0, "imports": 0, "builds": collections.Counter(),
        "first": None, "last": None, "files": set(), "year_seen": set(), "build_seen": set()})
    monthly = collections.defaultdict(lambda: {"checkins": 0, "commits": set(), "people": set(), "cats": collections.Counter()})
    cur = None
    def flush(c, entries):
        sha, author, date, p = c
        # an editor's copy of an engine file (Editors/<tool>/Engine/...) is dropped when the original changed too
        originals = {path.rsplit("/", 1)[-1].lower() for _, _, path in entries if not EDITOR_COPY.search(path)}
        seen = set()
        for a, r, path in entries:
            if NOISE.search(path):
                p["noise"] += 1
                continue
            if EDITOR_COPY.search(path) and path.rsplit("/", 1)[-1].lower() in originals:
                continue
            key = normalize(path)
            if key in seen:
                continue
            seen.add(key)
            path = key if key.startswith("xr_3da/xrGame/") else path
            cat = category(path)
            month = date[:7]
            p["checkins"] += 1
            p["commits"].add(sha)
            p["days"].add(date)
            p["months"].add(month)
            if sha not in p["year_seen"]:
                p["year_seen"].add(sha)
                p["per_year"][date[:4]] += 1
            p["cats"][cat] += 1
            (p["cats_before"] if date < SHARPE else p["cats_after"])[cat] += 1
            if sha not in p["build_seen"]:
                p["build_seen"].add(sha)
                p["builds"][seg_of.get(sha, "after-2947")] += 1
            p["files"].add(path)
            m = monthly[month]
            m["checkins"] += 1
            m["commits"].add(sha)
            m["people"].add(author)
            m["cats"][cat] += 1
            if a == "-" or PROJECT.search(path) or BINARY_EXT.search(path):
                continue
            a, r = int(a), int(r)
            p["added"] += a
            p["removed"] += r
            if a + r > IMPORT_LINES:
                p["imports"] += 1
            else:
                p["added_ni"] += a
                p["removed_ni"] += r

    cur, entries = None, []
    for line in log.splitlines():
        if line.startswith("@"):
            if cur:
                flush(cur, entries)
            sha, author, date = line[1:].split("\t")
            author = ALIASES.get(author, author)
            cur, entries = None, []
            if date >= "2008" or author in SKIP_AUTHORS:
                continue
            p = people[author]
            p["first"] = p["first"] or date
            p["last"] = date
            cur = (sha, author, date, p)
            continue
        if line.strip() and cur:
            entries.append(tuple(line.split("\t", 2)))
    if cur:
        flush(cur, entries)

    total = sum(len(p["commits"]) for p in people.values())
    total_files = sum(p["checkins"] for p in people.values())
    out = []
    for name, p in sorted(people.items(), key=lambda kv: -len(kv[1]["commits"])):
        if not p["commits"]:
            continue
        top = p["cats"].most_common()
        seg_builds = [b for b in builds if p["builds"].get(b)]
        out.append({
            "name": name, "commits": len(p["commits"]), "share": round(100 * len(p["commits"]) / total, 2),
            "file_changes": p["checkins"],
            "vss_probe_checkins": p["noise"], "first": p["first"], "last": p["last"],
            "active_days": len(p["days"]), "active_months": len(p["months"]),
            "per_year": dict(sorted(p["per_year"].items())),
            "files_touched": len(p["files"]),
            "lines_added": p["added"], "lines_removed": p["removed"],
            "lines_added_no_imports": p["added_ni"], "lines_removed_no_imports": p["removed_ni"],
            "import_checkins": p["imports"],
            "areas": {c: n for c, n in top},
            "main_area": top[0][0] if top else None,
            "areas_before_feb_2005": dict(p["cats_before"].most_common()),
            "areas_from_feb_2005": dict(p["cats_after"].most_common()),
            "builds": {"count": len(seg_builds), "first": seg_builds[0] if seg_builds else None,
                       "last": seg_builds[-1] if seg_builds else None,
                       "after_2947": p["builds"].get("after-2947", 0)},
        })
    team = []
    for month in sorted(monthly):
        m = monthly[month]
        team.append({"month": month, "commits": len(m["commits"]), "file_changes": m["checkins"],
                     "people": len(m["people"]),
                     **{c: m["cats"].get(c, 0) for c in CATS}})

    OUT.mkdir(exist_ok=True)
    json.dump({"generated": dt.date.today().isoformat(), "source": "original/default (VSS check-ins before 2008)",
               "sharpe_split": SHARPE, "total_commits": total,
               "total_file_changes": total_files, "categories": CATS,
               "people": out, "team_monthly": team},
              open(OUT / "participants.json", "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)
    with open(OUT / "team_monthly.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(team[0].keys()), lineterminator="\n")
        w.writeheader()
        w.writerows(team)
    write_md(out, team, total)
    print(f"{len(out)} people, {total} commits, {total_files} file changes -> {OUT}")


def bar(n, top, width=20):
    full = n * width / top if top else 0
    return "█" * int(full) + ("▌" if full - int(full) >= 0.5 else "")


def write_md(people, team, total):
    L = ["# Participants / Участники", "",
         f"Generated by `tools/participant_stats.py` from `original/default`: {total} commits (VSS check-ins) of the VSS "
         f"history (2002-01 … 2007-06), {len(people)} people. Probe files of Visual Studio (`~sak*.tmp`) are "
         "not counted. Areas count file changes. Lines skip project and binary files; \"no imports\" also skips file check-ins over "
         f"{IMPORT_LINES} changed lines.", "",
         "| # | Person | Commits | Share | | First | Last | Active months | Main area | Lines +/− (no imports) | Builds |",
         "|---:|---|---:|---:|---|---|---|---:|---|---|---:|"]
    top = people[0]["commits"]
    for i, p in enumerate(people, 1):
        L.append(f"| {i} | {p['name']} | {p['commits']} | {p['share']} % | `{bar(p['commits'], top)}` | "
                 f"{p['first']} | {p['last']} | {p['active_months']} | {p['main_area']} | "
                 f"+{p['lines_added_no_imports']} / −{p['lines_removed_no_imports']} | {p['builds']['count']} |")
    L += ["", "## Areas per person / Области по людям", "",
          "| Person | " + " | ".join(CATS) + " |", "|---|" + "---:|" * len(CATS)]
    for p in people:
        L.append(f"| {p['name']} | " + " | ".join(str(p["areas"].get(c, "")) for c in CATS) + " |")
    L += ["", f"## Before and from February 2005 / До и с февраля 2005 ({SHARPE})", "",
          "| Person | Before | From | Main area before | Main area from |", "|---|---:|---:|---|---|"]
    for p in people:
        b, a = p["areas_before_feb_2005"], p["areas_from_feb_2005"]
        L.append(f"| {p['name']} | {sum(b.values())} | {sum(a.values())} | {next(iter(b), '')} | "
                 f"{next(iter(a), '')} |")
    L += ["", "## Team by year / Команда по годам", "",
          "| Year | Commits | | People | " + " | ".join(CATS) + " |", "|---|---:|---|---:|" + "---:|" * len(CATS)]
    years = collections.OrderedDict()
    for m in team:
        y = years.setdefault(m["month"][:4], {"commits": 0, "files": 0, "people": set(), **{c: 0 for c in CATS}})
        y["commits"] += m["commits"]
        y["files"] += m["file_changes"]
        for c in CATS:
            y[c] += m[c]
    for p in people:
        for y in p["per_year"]:
            years[y]["people"].add(p["name"])
    ytop = max(y["commits"] for y in years.values())
    for yname, y in years.items():
        L.append(f"| {yname} | {y['commits']} | `{bar(y['commits'], ytop)}` | {len(y['people'])} | " +
                 " | ".join(f"{100 * y[c] / y['files']:.0f} %" if y[c] else "" for c in CATS) + " |")
    (OUT / "participants.md").write_text("\n".join(L) + "\n", "utf-8", newline="\n")


if __name__ == "__main__":
    os.environ["TZ"] = "UTC"
    main()
