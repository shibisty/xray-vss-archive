"""analysis/cuts.md from two sources:
- analysis/cuts.json "registry": candidates of tools/cut_scan.py (class ids, AI folders, level and map lists that
  differ from build 2947), each checked against its removal commit: cut, replaced, test or unclear;
- analysis/cuts.json "messages": cuts picked from commit subjects that say something was removed or disabled,
  grouped, with whether it is still off at 2947 (null = not checked).

Usage: python tools/cuts_md.py
"""
import json
from pathlib import Path

A = Path(__file__).resolve().parent.parent / "analysis"
V = {"cut": "cut / вырезано", "replaced": "replaced / заменено", "test": "test / тестовое", "unclear": "unclear / неясно"}
OFF = {True: "off at 2947 / выключено в 2947", False: "back by 2947 / вернулось к 2947", None: "not checked / не проверено"}


def main():
    d = json.load(open(A / "cuts.json", encoding="utf-8"))
    reg, msg = d["registry"], d["messages"]
    L = ["# Cuts / Вырезанное", "",
         "Two passes over the history up to the retail 1.0000 (build 2947). / Два прохода по истории до розничной 1.0000.", "",
         "1. **Registries** (`tools/cut_scan.py`): class ids in `clsid_game.h`, AI code folders, the level list "
         "`game_levels.ltx` and the multiplayer map list `game_maps_mp.ltx`, compared month by month with build "
         "2947; every difference checked against the commit that removed it. Configs are in VSS only from late "
         "2004–2005, so earlier cuts show only in code. / **Реестры**: всё, чего нет в 2947, сверено с коммитом удаления.",
         "2. **Commit messages**: subjects that say something was removed, disabled or commented out, grouped into "
         "cuts of game content. / **Описания коммитов**: удаления контента, сгруппированные по смыслу.", "",
         "See also the feature timeline: [features.md](features.md#cuts--вырезанное). / См. также таймлайн фич.", "",
         "## 1. Registries / Реестры", ""]
    for verdict in ("cut", "replaced", "test", "unclear"):
        rows = sorted((r for r in reg if r["verdict"] == verdict), key=lambda r: (r.get("date") or "", r["name"]))
        if not rows:
            continue
        L += [f"### {V[verdict]} ({len(rows)})", "", "| Date | Kind | Name | Group | Commit | What happened | Что произошло |",
              "|---|---|---|---|---|---|---|"]
        for r in rows:
            L.append(f"| {r.get('date') or ''} | {r['kind']} | `{r['name']}` | {r.get('group', '')} | "
                     f"{('`' + r['sha'] + '` ' + (r.get('author') or '')) if r.get('sha') else ''} | {r['en']} | {r['ru']} |")
        L.append("")
    L += ["## 2. Commit messages / Описания коммитов", "",
          "| Date | Area | Cut | State | Commits | What happened | Что произошло |", "|---|---|---|---|---|---|---|"]
    for r in sorted(msg, key=lambda r: r["date"]):
        shas = ", ".join(f"`{s}`" for s in r["shas"][:4]) + (" …" if len(r["shas"]) > 4 else "")
        L.append(f"| {r['date']} | {r['area']} | {r['group']} | {OFF[r['still_off_at_2947']]} | {shas} | {r['en']} | {r['ru']} |")
    (A / "cuts.md").write_text("\n".join(L) + "\n", "utf-8", newline="\n")
    print(len(reg), "registry,", len(msg), "message cuts -> cuts.md")


if __name__ == "__main__":
    main()
