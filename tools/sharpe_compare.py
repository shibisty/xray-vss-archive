"""Before and from February 2005 (Dean Sharpe's first visit; THQ postponed the May 2005 release): the year before
(2004-02 .. 2005-01) against the year after (2005-02 .. 2006-01), plus a monthly timeline 2004-01 .. 2006-06.

Usage: python tools/sharpe_compare.py [REPO]  -> analysis/sharpe.json, analysis/sharpe.md
Inputs: analysis/participants.json and team_monthly.csv (run participant_stats.py first), builds.tsv, and
`git log` of original/default for commit hours (UTC+3) and weekdays.
"""
import collections, csv, datetime as dt, json, os, subprocess, sys
from pathlib import Path

NOTES = Path(__file__).resolve().parent.parent
REPO = Path(sys.argv[1]) if len(sys.argv) > 1 else NOTES.parent / "xray-vss-archive"
A = NOTES / "analysis"
BEFORE, AFTER = ("2004-02", "2005-01"), ("2005-02", "2006-01")
CODE = ["render", "engine core", "AI/A-Life", "physics", "UI", "multiplayer", "game code", "Lua bindings"]
CONTENT = ["scripts", "configs", "xml/text"]


def inside(m, w):
    return w[0] <= m <= w[1]


def bar(v, top, width=24):
    f = v * width / top if top else 0
    return "█" * int(f) + ("▌" if f - int(f) >= 0.5 else "")


def main():
    P = json.load(open(A / "participants.json", encoding="utf-8"))
    team = list(csv.DictReader(open(A / "team_monthly.csv", encoding="utf-8")))
    cats = P["categories"]
    env = dict(os.environ, TZ="UTC-3")   # POSIX: UTC+3 (zone names are not understood by git here)
    raw = subprocess.run(["git", "-C", str(REPO), "log", "--name-only", "--date=format-local:%Y-%m %u %H",
                          "--format=@%an\t%ad", "original/default", "--since=2004-01-01", "--until=2006-07-01"],
                         capture_output=True, text=True, encoding="utf-8", errors="replace", env=env).stdout
    log, cur, real = [], None, False
    for line in raw.splitlines() + ["@"]:     # skip commits made only of VSS probe files (~sak*.tmp)
        if line.startswith("@"):
            if cur and real:
                log.append(cur)
            cur, real = line[1:], False
        elif line.strip() and "~sak" not in line.lower():
            real = True
    log = "\n".join(log)
    who = collections.defaultdict(lambda: collections.Counter())   # month -> person -> commits
    hours = {"before": collections.Counter(), "after": collections.Counter()}
    for line in log.splitlines():
        a, d = line.split("\t"); a = {"Sidorovich": "Sidorovych"}.get(a, a)
        if a == "Admin":
            continue
        m, wd, h = d.split()
        who[m][a] += 1
        for k, w in (("before", BEFORE), ("after", AFTER)):
            if inside(m, w):
                hours[k]["weekend" if wd in "67" else "weekday"] += 1
                hours[k]["evening/night (19-07)" if int(h) >= 19 or int(h) < 7 else "day (07-19)"] += 1
    builds = [r for r in csv.DictReader(open(NOTES / "builds.tsv", encoding="utf-8"), delimiter="\t")
              if r["original_sha"] != "-" and r["build"][0].isdigit() and "-" not in r["build"]]
    res = {}
    for k, w in (("before", BEFORE), ("after", AFTER)):
        rows = [t for t in team if inside(t["month"], w)]
        commits = sum(int(t["commits"]) for t in rows)
        files = sum(int(t["file_changes"]) for t in rows)
        area = {c: sum(int(t[c]) for t in rows) for c in cats}
        people = collections.Counter()
        for m in who:
            if inside(m, w):
                people.update(who[m])
        first = {p["name"]: p["first"][:7] for p in P["people"]}
        last = {p["name"]: p["last"][:7] for p in P["people"]}
        res[k] = {
            "window": w, "commits": commits, "commits_per_month": round(commits / 12),
            "people": len(people), "avg_active_per_month": round(sum(int(t["people"]) for t in rows) / 12, 1),
            "newcomers": sorted(p for p in people if inside(first[p], w)),
            "left_in_window": sorted(p for p in people if inside(last[p], w)),
            "code_share": round(100 * sum(area[c] for c in CODE) / files), "content_share":
                round(100 * sum(area[c] for c in CONTENT) / files),
            "tools_share": round(100 * area["tools"] / files), "render_share": round(100 * area["render"] / files),
            "area_share": {c: round(100 * area[c] / files, 1) for c in cats},
            "top": people.most_common(10),
            "official_builds": sum(1 for b in builds if inside(b["xrcore_date"][:7], w)),
            "hours": dict(hours[k]),
        }
    monthly = [{"month": t["month"], "commits": int(t["commits"]), "people": int(t["people"]),
                "content_share": round(100 * sum(int(t[c]) for c in CONTENT) / max(1, int(t["file_changes"])))}
               for t in team if "2004-01" <= t["month"] <= "2006-06"]
    json.dump({"split": "2005-02", "before": res["before"], "after": res["after"], "monthly": monthly},
              open(A / "sharpe.json", "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)
    b, a = res["before"], res["after"]
    def pct(h, key):
        tot = h.get("weekday", 0) + h.get("weekend", 0)
        return round(100 * h.get(key, 0) / tot) if tot else 0
    L = ["# Before and from February 2005 / До и с февраля 2005", "",
         "Generated by `tools/sharpe_compare.py`. Year before: 2004-02 … 2005-01; year after: 2005-02 … 2006-01. "
         "In February 2005 Dean Sharpe came to GSC for the first time and THQ postponed the May 2005 release. "
         "Commit times are UTC+3. / Год до: 2004-02 … 2005-01; год после: 2005-02 … 2006-01.", "",
         "| | Before / До | From / С | Change |", "|---|---:|---:|---:|"]
    def row(label, x, y, share=False):
        ch = f"{y - x:+g} pp" if share else f"{(y - x) / x * 100:+.0f} %"
        u = " %" if share else ""
        L.append(f"| {label} | {x}{u} | {y}{u} | {ch} |")
    row("Commits / Коммиты", b["commits"], a["commits"])
    row("Commits per month / В месяц", b["commits_per_month"], a["commits_per_month"])
    row("People with commits / Людей с коммитами", b["people"], a["people"])
    row("Active per month (avg) / Активных в месяц", b["avg_active_per_month"], a["avg_active_per_month"])
    row("Official builds / Официальных билдов", b["official_builds"], a["official_builds"])
    row("Code share / Доля кода", b["code_share"], a["code_share"], True)
    row("Content share (scripts, configs, xml) / Доля контента", b["content_share"], a["content_share"], True)
    row("Tools share / Доля инструментов", b["tools_share"], a["tools_share"], True)
    row("Render share / Доля рендера", b["render_share"], a["render_share"], True)
    row("Weekend commits / В выходные", pct(b["hours"], "weekend"), pct(a["hours"], "weekend"), True)
    row("Evening/night commits (19–07) / Вечер и ночь",
        round(100 * b["hours"].get("evening/night (19-07)", 0) / b["commits"]),
        round(100 * a["hours"].get("evening/night (19-07)", 0) / a["commits"]), True)
    L += ["", f"**Newcomers before / Пришли за год до:** {', '.join(b['newcomers']) or '—'}",
          f"**Newcomers after / Пришли за год после:** {', '.join(a['newcomers']) or '—'}",
          f"**Last commit in the year before / Последний коммит за год до:** {', '.join(b['left_in_window']) or '—'}",
          f"**Last commit in the year after / Последний коммит за год после:** {', '.join(a['left_in_window']) or '—'}", "",
          "## Top 10 / Первая десятка", "", "| # | Before / До | | From / С | |", "|---:|---|---:|---|---:|"]
    for i in range(10):
        x = b["top"][i] if i < len(b["top"]) else ("", "")
        y = a["top"][i] if i < len(a["top"]) else ("", "")
        L.append(f"| {i + 1} | {x[0]} | {x[1]} | {y[0]} | {y[1]} |")
    L += ["", "## Areas, share of file changes / Области, доля изменений файлов", "",
          "| Area | Before | From | |", "|---|---:|---:|---|"]
    for c in P["categories"]:
        x, y = b["area_share"][c], a["area_share"][c]
        L.append(f"| {c} | {x} % | {y} % | {'▲' if y > x + 1 else '▼' if y < x - 1 else ''} |")
    top = max(m["commits"] for m in monthly)
    L += ["", "## Monthly / По месяцам", "", "| Month | Commits | | People | Content |", "|---|---:|---|---:|---:|"]
    for m in monthly:
        mark = " ← Feb 2005" if m["month"] == "2005-02" else ""
        L.append(f"| {m['month']}{mark} | {m['commits']} | `{bar(m['commits'], top)}` | {m['people']} | {m['content_share']} % |")
    (A / "sharpe.md").write_text("\n".join(L) + "\n", "utf-8", newline="\n")
    print("ok")


if __name__ == "__main__":
    main()
