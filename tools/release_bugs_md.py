"""analysis/release_bugs.md from analysis/release_bugs.json (check-ins after build 2947 classified by hand from
their diffs and from the blame data of tools/release_bugs.py).

Usage: python tools/release_bugs_md.py
"""
import collections
import datetime as dt
import json
from pathlib import Path

A = Path(__file__).resolve().parent.parent / "analysis"
KINDS = {"bug fix": "bug fixes / исправления багов", "balance": "balance / баланс", "text": "texts / тексты",
         "multiplayer": "multiplayer / мультиплеер", "content": "content / контент", "other": "other / прочее"}


def days(a, b):
    try:
        return (dt.date.fromisoformat(b) - dt.date.fromisoformat(a)).days
    except ValueError:
        return None


def main():
    bugs = json.load(open(A / "release_bugs.json", encoding="utf-8"))
    by = collections.defaultdict(list)
    for b in bugs:
        by[b["kind"]].append(b)
    fixes = [b for b in by["bug fix"] if b.get("in_1_0000", True)]
    later = [b for b in by["bug fix"] if not b.get("in_1_0000", True)]
    L = ["# Bugs of the retail 1.0000 / Баги розничной 1.0000", "",
         "The 109 check-ins after build 2947 (72 in patch 1.0001, 37 later) are fixes in scripts, configs and texts: "
         "the engine C++ did not change after build 2939. Each was read from its diff; for bug fixes the commit that "
         "brought the bug in was found with `git blame` of the changed lines (`tools/release_bugs.py`, raw data in "
         "`release_bugs_raw.json`) and checked by hand. / 109 чекинов после 2947 — правки скриптов, конфигов и "
         "текстов; для каждого бага найден коммит, который его внёс.", "",
         "| Kind / Вид | Groups / Групп | Check-ins / Чекинов |", "|---|---:|---:|"]
    for k, label in KINDS.items():
        if by[k]:
            L.append(f"| {label} | {len(by[k])} | {sum(len(b['fix_shas']) for b in by[k])} |")
    L.append(f"\nOf the {len(by['bug fix'])} bug fixes, {len(fixes)} fix bugs present in 1.0000. / Из {len(by['bug fix'])} "
             f"исправлений {len(fixes)} относятся к багам, которые были в 1.0000.")
    fb = collections.Counter(b.get("first_build") or "?" for b in fixes)
    fa = collections.Counter(a for b in fixes for a in b.get("origin_authors") or [])
    life = [d for b in fixes if (d := days(b.get("origin_date") or "", b["fix_date"])) is not None]
    L += ["", "## Where the bugs came from / Откуда баги", "",
          "Build in which the buggy code first shipped / Билд, в котором ошибочный код вышел впервые: " +
          ", ".join(f"{k} — {v}" for k, v in sorted(fb.items(), key=lambda x: -x[1])) + ".", ""]
    if life:
        life.sort()
        L.append(f"Lifetime until the fix / Сколько жил баг до исправления: median {life[len(life) // 2]} days, "
                 f"from {life[0]} to {life[-1]} / медиана {life[len(life) // 2]} дн.")
        L.append("")
    if fa:
        L.append("Authors of the origin commits / Авторы коммитов-источников: " +
                 ", ".join(f"{k} — {v}" for k, v in fa.most_common()) + ".")
        L.append("")
    L += ["## Bug fixes / Исправления багов", ""]
    for b in sorted(fixes, key=lambda b: b["fix_date"]):
        L += [f"### {b['title_en']} / {b['title_ru']}", "",
              f"**Fixed / Исправлено:** {b['fix_date']} ({b['segment']}), " + ", ".join(f"`{s}`" for s in b["fix_shas"]) + "  ",
              f"**Came in / Появилось:** {b.get('origin_date') or '?'} in build {b.get('first_build') or '?'}, "
              + ", ".join(f"`{s}`" for s in b.get("origin_shas") or []) + (f" ({', '.join(b['origin_authors'])})" if b.get("origin_authors") else ""),
              "", b["bug_en"], "", b["bug_ru"], ""]
        if b.get("origin_en"):
            L += [f"*{b['origin_en']}* / *{b['origin_ru']}*", ""]
    if later:
        L += ["## Bugs brought in after 2947 and fixed in the tail / Баги, внесённые после 2947", "",
              "| Fixed | Came in | What | Что |", "|---|---|---|---|"]
        for b in later:
            L.append(f"| {b['fix_date']} | {b.get('origin_date')} | {b['bug_en']} | {b['bug_ru']} |")
        L.append("")
    for k in KINDS:
        if k == "bug fix" or not by[k]:
            continue
        L += [f"## {KINDS[k]}", "", "| Date | Check-ins | What | Что |", "|---|---|---|---|"]
        for b in sorted(by[k], key=lambda b: b["fix_date"]):
            L.append(f"| {b['fix_date']} | {', '.join(f'`{s}`' for s in b['fix_shas'])} | {b['bug_en']} | {b['bug_ru']} |")
        L.append("")
    (A / "release_bugs.md").write_text("\n".join(L) + "\n", "utf-8", newline="\n")
    print(len(bugs), "groups,", len(fixes), "bug fixes -> release_bugs.md")


if __name__ == "__main__":
    main()
