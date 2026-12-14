"""Feature timeline: analysis/features.json (events extracted from the build and checkpoint texts, feature names
merged) -> analysis/features.md: per area, one line per feature with its life span and events, plus a list of cuts.

Usage: python tools/features_md.py
"""
import collections
import json
from pathlib import Path

A = Path(__file__).resolve().parent.parent / "analysis"
AREAS = ["render", "engine", "AI/A-Life", "monsters", "weapons", "vehicles", "anomalies/artefacts", "levels",
         "story/quests", "UI", "multiplayer", "sound", "physics", "tools", "scripting"]
MARK = {"appears": "●", "grows": "▲", "changes": "◆", "removed": "✖", "restored": "↺"}
Y0, Y1 = 2002, 2007


def lane(evs):
    """A 24-cell strip, one cell per quarter of 2002–2007, with the strongest event of each quarter."""
    cells = [" "] * ((Y1 - Y0 + 1) * 4)
    rank = {"grows": 1, "changes": 2, "appears": 3, "restored": 4, "removed": 5}
    best = {}
    for e in evs:
        y, m = int(e["date"][:4]), int(e["date"][5:7])
        if Y0 <= y <= Y1:
            i = (y - Y0) * 4 + (m - 1) // 3
            if rank[e["event"]] > best.get(i, 0):
                best[i] = rank[e["event"]]
                cells[i] = MARK[e["event"]]
    first = min((i for i, c in enumerate(cells) if c != " "), default=0)
    last = max((i for i, c in enumerate(cells) if c != " "), default=0)
    alive = True
    for i in range(first, last + 1):
        if cells[i] == " " and alive:
            cells[i] = "─"
        if cells[i] == "✖":
            alive = False
        elif cells[i] in "●↺":
            alive = True
    return "".join(cells)


def main():
    evs = json.load(open(A / "features.json", encoding="utf-8"))
    by = collections.defaultdict(list)
    for e in evs:
        by[(e["area"], e["feature"])].append(e)
    head_years = "".join(f"{str(y)[2:]}  " for y in range(Y0, Y1 + 1))
    L = ["# Feature timeline / Таймлайн фич", "",
         f"{len(evs)} events of {len(by)} features, taken from the texts of the 65 official build tags and the 39 "
         "unofficial render checkpoints (`builds/`, `unofficial/`), so it shows what those texts name; cuts of levels or monsters that the texts do not mention are not here. Dates are those of the change, or of the tag "
         "when the text gives none. / События фич из текстов 65 официальных билдов и 39 неофициальных чекпоинтов.", "",
         "Legend / легенда: ● appears / появляется · ▲ grows / растёт · ◆ changes / переделка · ✖ removed / "
         "вырезано · ↺ restored / возвращено · ─ exists / существует. One cell = one quarter, 2002–2007.", ""]
    L += ["## Contents / Содержание", ""] + [f"- [{a}](#{a.lower().replace('/', '').replace(' ', '-')})"
                                           for a in AREAS if any(k[0] == a for k in by)] + ["- [Cuts / Вырезанное](#cuts--вырезанное)", ""]
    for a in AREAS:
        feats = sorted((k for k in by if k[0] == a), key=lambda k: min(e["date"] for e in by[k]))
        if not feats:
            continue
        L += [f"## {a}", "", "```", f"{'':34} {head_years}"]
        for k in feats:
            L.append(f"{k[1][:34]:34} {lane(by[k])}")
        L += ["```", ""]
        for k in feats:
            es = sorted(by[k], key=lambda e: e["date"])
            L.append(f"**{k[1]}**")
            for e in es:
                L.append(f"- {e['date']} {MARK[e['event']]} [`{e['tag']}`](../builds/{e['tag']}.md): {e['en']} / {e['ru']}"
                         if e["tag"].startswith("build-") else
                         f"- {e['date']} {MARK[e['event']]} [`{e['tag']}`](../unofficial/{e['tag']}.md): {e['en']} / {e['ru']}")
            L.append("")
    cuts = sorted((e for e in evs if e["event"] == "removed" or e.get("partial_removal")), key=lambda e: e["date"])
    L += ["## Cuts / Вырезанное", "",
          "✖ the whole feature is gone / фича убрана целиком; ◆ a part of it is removed / убрана часть.", "",
          "| Date | | Area | Feature | What happened | Что произошло |", "|---|---|---|---|---|---|"]
    for e in cuts:
        L.append(f"| {e['date']} | {MARK[e['event']]} | {e['area']} | {e['feature']} | {e['en']} | {e['ru']} |")
    (A / "features.md").write_text("\n".join(L) + "\n", "utf-8", newline="\n")
    print(len(evs), "events,", len(by), "features,", len(cuts), "cuts -> features.md")


if __name__ == "__main__":
    main()
