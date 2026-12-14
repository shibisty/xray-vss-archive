"""The "In numbers / В цифрах" section of fork-readme/README.md: Mermaid charts and tables from analysis/.

Writes the block between <!-- infographic:start --> and <!-- infographic:end --> (inserted before "## License"
the first time). Afterwards run tools/commit_fork_readme.py to put the README on top of `default`.

Usage: python tools/infographic.py
"""
import collections
import csv
import json
import re
from pathlib import Path

NOTES = Path(__file__).resolve().parent.parent
A = NOTES / "analysis"
README = NOTES / "fork-readme" / "README.md"
NB = "https://github.com/shibisty/xray-vss-archive/blob/museum-notes"
TAG = "https://github.com/shibisty/xray-vss-archive/releases/tag"
CODE = ["render", "engine core", "AI/A-Life", "physics", "UI", "multiplayer", "game code", "Lua bindings"]
CONTENT = ["scripts", "configs", "xml/text"]

# Milestones picked from analysis/features.json and the build texts: (date, tag, English, Russian)
MILESTONES = [
    ("2002-02", "build-1097", "first build in the archive: DX8 renderer inside the exe, xrLC lightmaps",
     "первый билд архива: рендер DX8 в exe, лайтмапы xrLC"),
    ("2002-05", "build-1114", "stalker AI, ODE physics, rain, EAX sound; rats, zombies, crows",
     "ИИ сталкеров, физика ODE, дождь, звук EAX; крысы, зомби, вороны"),
    ("2002-08", "build-1154", "first car, anomalies, Level Editor", "первая машина, аномалии, Level Editor"),
    ("2002-11", "build-1230", "multiplayer Deathmatch with buy menu, save/load", "мультиплеер Deathmatch с меню покупки, сохранения"),
    ("2002-12", "build-1265", "A-Life offline simulation, level graph navigation, dogs",
     "офлайн-симуляция A-Life, навигация по графу уровня, собаки"),
    ("2003-03", "no-1488", "renderer moved into xrRender_R1.dll", "рендер вынесен в xrRender_R1.dll"),
    ("2003-04", "no-1479", "R2 deferred renderer with sun shadows", "отложенный рендер R2 с тенями от солнца"),
    ("2003-07", "build-1475", "Lua scripting, surge, trader, inventory; flesh and chimera",
     "скрипты Lua, выброс, торговец, инвентарь; плоть и химера"),
    ("2003-09", "build-1537", "weather system, bloodsucker, outfits", "система погоды, кровосос, костюмы"),
    ("2004-01", "build-1851", "PDA", "КПК"),
    ("2004-02", "build-1844", "helicopter", "вертолёт"),
    ("2004-02", "build-1849", "GOAP planner for stalkers, new HUD", "GOAP-планировщик сталкеров, новый HUD"),
    ("2004-05", "build-1833", "Team Deathmatch, Artefact Hunt, dedicated server; burer, controller",
     "Team Deathmatch, Artefact Hunt, выделенный сервер; бюрер, контролёр"),
    ("2004-06", "build-1842", "level Escape, task manager, Lua debugger", "уровень Escape, менеджер заданий, отладчик Lua"),
    ("2004-08", "build-1865", "smart terrains (gulags), encyclopedia and diary", "смарт-террейны (гулаги), энциклопедия и дневник"),
    ("2004-10", "build-1935", "factions and reputation, level Garbage; snork", "группировки и репутация, уровень Свалка; снорк"),
    ("2005-02", "", "Dean Sharpe at GSC; the May 2005 release is postponed", "Дин Шарп в GSC; релиз мая 2005 отложен"),
    ("2006-02", "", "old human AI classes and the rat removed", "удалены старые классы людей и крыса"),
    ("2006-05", "", "Dead City and Darkscape switched off in the level list", "Мёртвый город и Darkscape выключены в списке уровней"),
    ("2007-02", "build-2947", "retail 1.0000", "розничная 1.0000"),
    ("2007-03", "build-2947-patch1", "patch 1.0001", "патч 1.0001"),
    ("2007-05", "build-2947-patch3", "patch 1.0003 (selective: 10 of 14 check-ins)", "патч 1.0003 (выборочно: 10 из 14 чекинов)"),
]

# Cuts picked from analysis/cuts.md (all checked to be off at build 2947): (date, English, Russian)
CUTS = [
    ("2002-11", "hen monster (class and factory entry; sources deleted in 2003)", "монстр «курица» (класс и фабрика; исходники удалены в 2003)"),
    ("2004-03", "buy-weapon window and map hotkey in single player", "окно покупки оружия и клавиша карты в одиночной игре"),
    ("2004-11", "car speedometer, auto-fire, body search; the car explosion call is commented out",
     "спидометр, автоогонь и обыск машины; вызов взрыва машины закомментирован"),
    ("2005-02", "fog of war on the map", "туман войны на карте"),
    ("2005-06", "artefact merger window", "окно слияния артефактов"),
    ("2005-07", "artefacts born in radioactive, torrid, teleport and other zones", "рождение артефактов в радиоактивных, torrid, teleport и других зонах"),
    ("2005-08", "phantoms at the psy antenna and of the psy dog", "фантомы у пси-антенны и у пси-собаки"),
    ("2006-02", "rat, human zombie, soldier and dwarf classes", "классы крысы, зомби-человека, солдата и карлика"),
    ("2006-03", "intro_kill video of the tutorial; Pripyat multiplayer map", "ролик intro_kill в обучении; мультиплеерная карта Припяти"),
    ("2006-04", "sleep and satiety of the actor", "сон и сытость актора"),
    ("2006-05", "levels Dead City (L09_Deadcity) and Darkscape (k01_darkscape) switched off; their scripts, dialogs and tasks remain",
     "уровни Мёртвый город (L09_Deadcity) и Darkscape (k01_darkscape) выключены; их скрипты, диалоги и задания остались"),
    ("2006-12", "multiplayer maps Bath, Garbage, Military 2", "мультиплеерные карты Bath, Garbage, Military 2"),
    ("2007-01", "level l23_final_battle switched off", "уровень l23_final_battle выключен"),
]


def chart(title, xs, series, ymax=None):
    L = ["```mermaid", "xychart-beta", f'  title "{title}"', "  x-axis [" + ", ".join(f'"{x}"' for x in xs) + "]"]
    top = ymax or int(-(-max(max(v) for _, v in series) // 1))
    L.append(f"  y-axis 0 --> {top}")
    for kind, v in series:
        L.append(f"  {kind} [" + ", ".join(str(round(x)) for x in v) + "]")
    return L + ["```"]


def main():
    P = json.load(open(A / "participants.json", encoding="utf-8"))
    team = P["team_monthly"]
    roles = {p["name"]: p for p in json.load(open(A / "people.json", encoding="utf-8"))}
    sh = json.load(open(A / "sharpe.json", encoding="utf-8"))
    feats = json.load(open(A / "features.json", encoding="utf-8"))
    builds = [r for r in csv.DictReader(open(NOTES / "builds.tsv", encoding="utf-8"), delimiter="\t")
              if r["original_sha"] != "-" and re.fullmatch(r"\d+(-may)?", r["build"])]
    unoff = list(csv.DictReader(open(NOTES / "unofficial.tsv", encoding="utf-8"), delimiter="\t"))
    years = [str(y) for y in range(2002, 2008)]
    per_year = collections.Counter()
    for t in team:
        per_year[t["month"][:4]] += t["commits"]
    quarters = collections.OrderedDict()
    for t in team:
        if "2002-01" <= t["month"] <= "2007-06":
            q = f"{t['month'][2:4]}Q{(int(t['month'][5:]) - 1) // 3 + 1}"
            quarters.setdefault(q, []).append(t)
    qx = list(quarters)
    people_q = [sum(t["people"] for t in v) / len(v) for v in quarters.values()]
    content_q = [100 * sum(t[c] for t in v for c in CONTENT) / max(1, sum(t["file_changes"] for t in v)) for v in quarters.values()]
    code_q = [100 * sum(t[c] for t in v for c in CODE) / max(1, sum(t["file_changes"] for t in v)) for v in quarters.values()]
    b_year = collections.Counter(b["xrcore_date"][:4] for b in builds)
    u_year = collections.Counter(u["date_utc+3"][:4] for u in unoff)
    top = P["people"][:12]
    b, a = sh["before"], sh["after"]

    L = ["<!-- infographic:start -->", "## In numbers / В цифрах", "",
         f"Generated by [`tools/infographic.py`]({NB}/tools/infographic.py) from [`analysis/`]({NB}/analysis). "
         "Development history up to 2007 (71 931 commits without Visual Studio probe check-ins and the Admin "
         "imports); commit dates in UTC+3. / История разработки до 2007 г. (71 931 коммит без служебных check-in'ов "
         "Visual Studio и импортов Admin); даты в UTC+3.", "",
         "### Commits per year / Коммиты по годам", ""]
    L += chart("Commits per year", years, [("bar", [per_year[y] for y in years])])
    L += ["", "### Team size / Размер команды", "",
          "People with at least one commit, average per month of each quarter. / Людей с коммитами, в среднем в месяц по кварталам.", ""]
    L += chart("Active people per month", qx, [("bar", people_q)])
    L += ["", "### From code to content / От кода к контенту", "",
          "Share of file changes, %: bars — scripts, configs and texts; line — engine and game code. Game configs "
          "and scripts entered VSS only in mid-2003, so the bars start there. "
          "/ Доля изменений файлов, %: столбцы — скрипты, конфиги и тексты; линия — код движка и игры. Конфиги и "
          "скрипты игры появились в VSS только в середине 2003 г.", ""]
    L += chart("Content (bars) vs code (line), %", qx, [("bar", content_q), ("line", code_q)], 100)
    L += ["", "### Builds / Билды", "",
          f"Official builds tagged [`build-<N>`]({NB}/builds.tsv) (bars) and unofficial render checkpoints "
          f"[`no-<N>`]({NB}/unofficial.tsv) (line) per year. / Официальные билды (столбцы) и неофициальные чекпоинты рендера (линия) по годам.", ""]
    L += chart("Builds per year", years, [("bar", [b_year[y] for y in years]), ("line", [u_year[y] for y in years])])
    L += ["", "### Milestones / Вехи", "", "| When | Tag | Milestone | Веха |", "|---|---|---|---|"]
    for d, t, en, ru in MILESTONES:
        L.append(f"| {d} | {f'[`{t}`]({TAG}/{t})' if t else ''} | {en} | {ru} |")
    L += ["", f"Full timeline: [`analysis/features.md`]({NB}/analysis/features.md) — {len(feats)} events of "
          f"{len({e['feature'] for e in feats})} features. / Полный таймлайн фич.", "",
          "### People / Участники", "",
          "| Login | Role | Роль | Years | Commits | Share |", "|---|---|---|---|---:|---|"]
    for p in top:
        r = roles.get(p["name"], {})
        share = p["share"]
        L.append(f"| {p['name']} | {r.get('role_en', '')} | {r.get('role_ru', '')} | {p['first'][:4]}–{p['last'][:4]} | "
                 f"{p['commits']:,} | `{'█' * round(share / 1.5) or '▏'}` {share:.1f} % |".replace(f"{p['commits']:,}", f"{p['commits']:,}".replace(",", " ")))
    L += ["", f"All 46 people with profiles: [`analysis/people.md`]({NB}/analysis/people.md). / Все 46 участников с профилями.", "",
          "### Before and from February 2005 / До и с февраля 2005", "",
          "A year before against a year after Dean Sharpe's first visit. / Год до и год после первого приезда Дина Шарпа.", "",
          "| | 2004-02 … 2005-01 | 2005-02 … 2006-01 |", "|---|---:|---:|",
          f"| Commits per month / Коммитов в месяц | {b['commits_per_month']} | {a['commits_per_month']} |",
          f"| Active people per month / Активных в месяц | {b['avg_active_per_month']} | {a['avg_active_per_month']} |",
          f"| Official builds / Официальных билдов | {b['official_builds']} | {a['official_builds']} |",
          f"| Code / Код | {b['code_share']} % | {a['code_share']} % |",
          f"| Content / Контент | {b['content_share']} % | {a['content_share']} % |"]
    def night(x):
        return round(100 * x["hours"].get("evening/night (19-07)", 0) / max(1, x["hours"]["weekday"] + x["hours"]["weekend"]))
    L += [f"| Evening and night commits / Вечером и ночью | {night(b)} % | {night(a)} % |", "",
          f"Details: [`analysis/sharpe.md`]({NB}/analysis/sharpe.md). / Подробно.", "",
          "### Cut / Вырезано", "", "| When | What | Что |", "|---|---|---|"]
    for d, en, ru in CUTS:
        L.append(f"| {d} | {en} | {ru} |")
    rb = json.load(open(A / "release_bugs.json", encoding="utf-8"))
    rf = [x for x in rb if x["kind"] == "bug fix" and x.get("in_1_0000", True)]
    builds_of = collections.Counter(x.get("first_build") or "?" for x in rf)
    L += ["", f"All of it, with commits: [`analysis/cuts.md`]({NB}/analysis/cuts.md). / Всё вырезанное с коммитами.", "",
          "### Bugs of 1.0000 / Баги 1.0000", "",
          f"The 109 check-ins after the retail build fix {len(rf)} bugs of 1.0000 in scripts, configs and texts; "
          f"most of the buggy code first shipped in build 2945 ({builds_of['2945']}) and 2571 ({builds_of['2571']}). "
          f"Every bug is traced to the commit that brought it in: [`analysis/release_bugs.md`]({NB}/analysis/release_bugs.md). "
          f"/ 109 чекинов после релиза исправляют {len(rf)} багов 1.0000 в скриптах, конфигах и текстах; больше всего "
          f"ошибочного кода впервые вышло в билдах 2945 ({builds_of['2945']}) и 2571 ({builds_of['2571']}). Для каждого бага найден коммит, который его внёс.",
          "<!-- infographic:end -->"]
    block = "\n".join(L)
    s = README.read_text("utf-8")
    if "<!-- infographic:start -->" in s:
        s = re.sub(r"<!-- infographic:start -->.*?<!-- infographic:end -->", lambda m: block, s, flags=re.S)
    else:
        s = s.replace("## License", block + "\n\n## License", 1)
    README.write_text(s, "utf-8", newline="\n")
    print("infographic:", len(L), "lines")


if __name__ == "__main__":
    main()
