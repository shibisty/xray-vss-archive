"""Usage: python tools/gen_blender_xray_readme.py [path-to-blender-xray]

Regenerate the 'X-Ray 1.0 development builds' section of blender-xray README.md / README.ru.md
from museum-notes builds.tsv and progress.md."""
import csv
import re
import sys
from pathlib import Path

NOTES = Path(__file__).resolve().parent.parent
BX = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(r"C:/OSPanel6/home/blender/blender-xray")
FORK = "https://github.com/shibisty/xray-vss-archive"

rows = [r for r in csv.DictReader(open(NOTES / "builds.tsv", encoding="utf-8"), delimiter="\t")
        if r["original_sha"] != "-"]
done = set(re.findall(r"^\| build-([\w-]+) \| \d+ \| ✅", (NOTES / "progress.md").read_text("utf-8"), re.M))
moved = {"1233", "1265", "1469", "1472", "1475", "1510", "1512", "1537", "1558", "1569", "1580", "1610", "1623", "1629", "1632", "1851", "1828", "1829", "1834", "1835", "1844", "1849", "1833", "1850", "1893", "1911", "1917", "1925", "1935", "1964", "1971", "1994", "2212", "2218", "2215", "2217", "2232", "2307", "1834-may", "2571", "2588", "2590", "2604", "2945", "2939", "2947", "2947-patch1"}
# numbers not in date order (see the formula note)
order = [int(r["build"].split("-")[0]) for r in rows]
out_of_order = {rows[i]["build"] for i, b in enumerate(order) if i > 0 and b < order[i - 1]}

REN = {"DX8-exe": ("R1 inside the exe (DX8)", "R1 в exe (DX8)"),
       "DX9-exe": ("R1 inside the exe (DX9)", "R1 в exe (DX9)"),
       "DX9-dll": ("R1, R2 as DLLs (DX9)", "R1, R2 — DLL (DX9)")}


def table(lang):
    en = lang == "en"
    head = ("| Build | xrCore build date | Tag in `shibisty/xray-vss-archive` | Renderer | Commits described | Status |"
            if en else
            "| Билд | Дата сборки xrCore | Тег в `shibisty/xray-vss-archive` | Рендер | Коммиты описаны | Состояние |")
    lines = [head, "|---|---|---|---|---|---|"]
    for r in rows:
        b = r["build"]
        mark = (" ¹" if b in out_of_order else "") + (" ²" if b in moved else "")
        tag = f"[`build-{b}`]({FORK}/releases/tag/build-{b})"
        ren = REN[r["renderer"]][0 if en else 1]
        if r["build"] == "1465":
            ren = ("R1 inside the exe (**DX9**, first), `xrCore.dll`" if en
                   else "R1 в exe (**DX9**, первый), `xrCore.dll`")
        desc = ("✅ " if b in done else "— / ") + r["commits_in_segment"]
        status = "planned" if en else "планируется"
        label = b.replace("-may", " (May)" if en else " (май)")
        if b.endswith("-patch1"):
            label = "patch 1.0001" if en else "патч 1.0001"
            ren = "DLL diffs (sources not in the archive)" if en else "диффы DLL (исходников в архиве нет)"
            status = "first patch" if en else "первый патч"
        if b.endswith("-patch3"):
            label = "patch 1.0003" if en else "патч 1.0003"
            ren = "DLL diffs (sources not in the archive)" if en else "диффы DLL (исходников в архиве нет)"
            status = "selective: 10 of 14" if en else "выборочно: 10 из 14"
        if b.endswith("-tail"):
            label = "after 1.0003 (not a build)" if en else "после 1.0003 (не билд)"
            ren = "no engine changes" if en else "движок не меняется"
            status = "last VSS check-in" if en else "последний чекин VSS"
        lines.append(f"| {label}{mark} | {r['xrcore_date']} | {tag} | {ren} | {desc} | {status} |")
    return "\n".join(lines)


def unofficial(lang):
    en = lang == "en"
    rows_u = list(csv.DictReader(open(NOTES / "unofficial.tsv", encoding="utf-8"), delimiter="\t"))
    titles = {}
    for r in rows_u:
        body = (NOTES / "unofficial" / f"{r['tag']}.md").read_text("utf-8")
        mark = "**Milestone:** " if en else "**Веха:** "
        titles[r["tag"]] = body.split(mark, 1)[1].split("\n", 1)[0].rstrip(".")
    head = (f"### Unofficial render checkpoints (`no-*`)\n\nNot official builds: {len(rows_u)} dates between them where "
            "the renderer really changed, tagged at the end of the day as if a render programmer had built the engine "
            "that evening. The number comes from the same formula; where two dates give the same number, the month is "
            "added. No binaries of these dates are known.\n\n| Checkpoint | Date | Tag | Inside segment | What the renderer can do |\n|---|---|---|---|---|"
            if en else
            f"### Неофициальные чекпоинты рендера (`no-*`)\n\nНе официальные билды: {len(rows_u)} дат между ними, когда "
            "рендер реально менялся; тег стоит на конце дня, как если бы программист рендера собрал движок в тот вечер. "
            "Номер считается по той же формуле; если две даты дают один номер, к нему добавлен месяц. Бинарники этих дат "
            "неизвестны.\n\n| Чекпоинт | Дата | Тег | Внутри сегмента | Что умеет рендер |\n|---|---|---|---|---|")
    lines = [head]
    for r in rows_u:
        t = r["tag"]
        lines.append(f"| {t[3:]} | {r['date_utc+3']} | [`{t}`]({FORK}/releases/tag/{t}) | {r['segment']} | {titles[t]} |")
    return "\n".join(lines)


EN = f"""## X-Ray 1.0 development builds (planned)

Sources: the fork [`shibisty/xray-vss-archive`]({FORK}) of
[`ixray-team/xray-vss-archive`](https://github.com/ixray-team/xray-vss-archive) (formerly `ugozapad/gitxray`):
the GSC Visual SourceSafe history from 15.01.2002 to 06.2007 converted to git, 83 869 per-file commits that came
without messages or build labels. In the fork every commit gets a message describing its diff (English and
Russian), and every build below is a tag `build-<N>` whose text describes what appeared since the previous build;
the untouched history is kept in branch `original/default`, the method and tools in branch
[`museum-notes`]({FORK}/tree/museum-notes). The work goes build by build; the column
"Commits described" shows the segments done (✅) and the size of those still planned (— / N); all checkpoints
are already checked against the binaries where binaries exist. After build 2947 the archive has 109 more
VSS check-ins (until 28.06.2007): 72 went into patch 1.0001, 10 of the next 14 into patch 1.0003 (its `.bdd` diffs
are bsdiff 4.0 and were applied without running the patch), and 23 belong to no known build.
Each build is a binary build from a collection of leaked builds. Its tag points to the **last archive commit
before the build's binaries were linked** (PE time stamp, UTC); for the described segments this is checked
against the binaries (time stamps, `engine.log`, string literals present in the exe/dll), for the others it is
still the last commit of the xrCore build date.
One build = one exhibit `build-<N>` (submodule pinned to that tag), same bridge protocol.

What the archive shows:
- **DX8** until 21.02.2003, when `xr_3da/stdafx.h` switches from `d3d8.h` to `d3d9.h`; build 1465 (05.03.2003)
  is the first DirectX 9 build and the first with `xrCore.dll`;
- the renderer lives **inside the exe** (`FStaticRender`) until spring 2003: `xrRender_R1` is split out on
  27.03.2003 and `xrRender_R2` (the deferred renderer, prototyped since December 2002 in `TestBed/xray2render`)
  is created on 01.04.2003 and chosen with `-r2`; build 1469 (09.05.2003) is the first with both DLLs;
- builds 749, 756, 788 (2001) predate the archive (no sources); 3120 (19.08.2007) and later are after it.

{table("en")}

¹ build numbers are not in date order because the engine computes them from the compile date and counts days
only from July (`xr_3da/log.cpp`: `for (mcnt=6; mcnt<mnum; mcnt++)`), so from January to June the number is just
*day of month + (year−1999)·365*: 1 Jun 2002 gives 1096, after 1114 of 19 May. The mark is on the build
whose number is lower than that of the build before it. The formula reproduces every build
from 749 to 2947 and gives 1834 to both 9 February and 9 May 2004, so the dates are authoritative and the table is in date order.
² the tag was moved from the last commit of the day to the last commit before the build: 1233 was linked at
12:08 UTC while the day's last check-in is 17:50; the 1265 exe still contains strings removed at 07:58 although
it was linked at 08:04 UTC. This build also shows that the commit dates are UTC. 1469 was built from sources
taken between 10:06 and 10:58 (strings of later check-ins are missing); for 1472 two archives hold the day build
of 12 May, whose R2 DLL was relinked at 12:04, and one holds a night build of 11→12 May. 1475 was built from sources taken between 05:54 and 07:49 and ships
an older R2 DLL from 11 July. For 1510 the archive holds only binaries of the next day (build 1511); the tag is
the last check-in before the logged run of 1510, an upper bound. 1512 is the last check-in before its link at
11:20 UTC. The binaries in the 1537 archive are the 1569 build with the date in xrCore.dll overwritten, so the 1537 tag stays on
the last check-in of 15 September as an upper bound. 1558 matches its xrGame.dll (09:37 UTC): the tag is the last
check-in before the first one missing from it. 1569 and 1580 are the last check-ins before their engine builds; 1610, 1834 (May), 2215, 2217, 2232 and 2571 are the last check-ins before the first one missing from their binaries; 1623, 1629, 1632, 1851, 1828, 1829, 1834, 1835, 1844, 1849, 1833, 1850, 1893, 1911, 1917, 1925, 1935, 1964, 1971, 1994, 2212, 2218, 2307, 2588, 2604 and 2939 are the last check-ins before their core links (for 1834 and 1849, the later of two links). 2590 has no archive of its own: its tag is the last check-in before the xrGame.dll relinked on 4 August 2006 and found in the 2588 archive. In 2945 the core DLLs carry PE stamps of August–September 2007, after the end of the archive, so its anchor is xrCPU_Pipe (17:34 UTC); 2939 and 2945 come as Inno Setup installers. 2947 is the retail 1.0000 (xrCore of 27 February 2007); its code has no C++ changes after 2939, and the uncompressed configs in its `gamedata.dba` date the content between 27 February 17:30 and 28 February 09:41 UTC, so its tag is the last check-in of 27 February. Patch 1.0001 (installer of 23 March 2007) carries configs and scripts as of 22 March 19:26 UTC, found byte-exact in its `gamedata.dbb`.

{unofficial("en")}
"""

RU = f"""## Билды X-Ray 1.0 времён разработки (план)

Исходники: форк [`shibisty/xray-vss-archive`]({FORK}) репозитория
[`ixray-team/xray-vss-archive`](https://github.com/ixray-team/xray-vss-archive) (бывший `ugozapad/gitxray`):
история Visual SourceSafe GSC с 15.01.2002 по 06.2007, сконвертированная в git, 83 869 пофайловых коммитов без
сообщений и меток билдов. В форке каждый коммит получает сообщение, описывающее его дифф (на английском и
русском), а каждый билд ниже — тег `build-<N>`, текст которого описывает, что появилось с предыдущего билда;
нетронутая история хранится в ветке `original/default`, методика и инструменты — в ветке
[`museum-notes`]({FORK}/tree/museum-notes). Работа идёт по билдам; столбец
«Коммиты описаны» показывает готовые сегменты (✅) и размер ещё не описанных (— / N); все чекпоинты уже
сверены с бинарниками там, где они есть. После билда 2947 в архиве ещё 109 check-in'ов VSS (до 28.06.2007):
72 вошли в патч 1.0001, 10 из следующих 14 — в патч 1.0003 (его диффы `.bdd` —
это bsdiff 4.0, они применены без запуска патча), а 23 не относятся ни к одному известному билду.
Каждый билд — бинарный билд из коллекции утёкших сборок. Его тег указывает на **последний коммит архива перед
линковкой бинарников билда** (метка времени PE, UTC); для описанных сегментов это сверено с бинарниками (метки
времени, `engine.log`, строки в exe/dll), для остальных пока это последний коммит в дату сборки xrCore.
Один билд — один экспонат `build-<N>` (подмодуль на этом теге), протокол моста тот же.

Что видно по архиву:
- **DX8** — до 21.02.2003, когда `xr_3da/stdafx.h` переходит с `d3d8.h` на `d3d9.h`; билд 1465 (05.03.2003) —
  первый билд на DirectX 9 и первый с `xrCore.dll`;
- рендер — **внутри exe** (`FStaticRender`) до весны 2003 г.: `xrRender_R1` выделен 27.03.2003, а `xrRender_R2`
  (отложенный рендер, прототип которого с декабря 2002 г. живёт в `TestBed/xray2render`) создан 01.04.2003 и
  включается ключом `-r2`; билд 1469 (09.05.2003) — первый с обеими DLL;
- билды 749, 756, 788 (2001) старше архива (исходников нет); 3120 (19.08.2007) и позже — после него.

{table("ru")}

¹ номера билдов идут не по датам: движок считает номер по дате компиляции и прибавляет дни только с июля
(`xr_3da/log.cpp`: `for (mcnt=6; mcnt<mnum; mcnt++)`), поэтому с января по июнь номер равен *день месяца +
(год−1999)·365*: 1 июня 2002 даёт 1096, после 1114 от 19 мая. Отмечен билд, номер которого меньше
номера предыдущего. Формула воспроизводит все билды от 749 до 2947 и даёт 1834 и 9 февраля, и 9 мая 2004 г.,
поэтому даты достоверны, и таблица идёт по датам.
² тег перенесён с последнего коммита дня на последний коммит перед сборкой: 1233 слинкован в 12:08 UTC, а
последний check-in дня — в 17:50; в exe 1265 остались строки, удалённые в 07:58, хотя он слинкован в 08:04 UTC.
Этот же билд показывает, что даты коммитов — UTC. 1469 собран из исходников, взятых между 10:06 и 10:58 (строк
более поздних check-in'ов в нём нет); для 1472 два архива содержат дневную сборку 12 мая, DLL R2 которой
пересобрана в 12:04, а один — ночную сборку 11→12 мая. 1475 собран из исходников, взятых между 05:54 и 07:49, а DLL R2 в нём
старая, от 11 июля. Для 1510 в архиве только бинарники следующего дня (билд 1511); тег стоит на последнем
check-in'е перед записанным в логе запуском 1510 — это верхняя граница. 1512 — последний check-in перед
линковкой в 11:20 UTC. Бинарники в архиве 1537 — это сборка 1569 с переписанной датой в xrCore.dll, поэтому тег 1537
остаётся на последнем check-in'е 15 сентября как верхняя граница. 1558 сверен по xrGame.dll (09:37 UTC): тег — последний
check-in перед первым, которого в нём нет. 1569 и 1580 — последние check-in'ы перед сборкой движка; 1610, 1834 (май), 2215, 2217, 2232 и 2571 — последние check-in'ы перед первым, которого нет в их бинарниках; 1623, 1629, 1632, 1851, 1828, 1829, 1834, 1835, 1844, 1849, 1833, 1850, 1893, 1911, 1917, 1925, 1935, 1964, 1971, 1994, 2212, 2218, 2307, 2588, 2604 и 2939 — последние check-in'ы перед линковкой ядра (для 1834 и 1849 — перед более поздней из двух). У 2590 своего архива нет: его тег — последний check-in перед xrGame.dll, пересобранной 4 августа 2006 г. и лежащей в архиве 2588. В 2945 у DLL ядра метки PE от августа–сентября 2007 г., позже конца архива, поэтому опорой служит xrCPU_Pipe (17:34 UTC); 2939 и 2945 упакованы инсталляторами Inno Setup. 2947 — розничная 1.0000 (xrCore от 27 февраля 2007 г.); C++ после 2939 не менялся, а несжатые конфиги в её `gamedata.dba` датируют контент между 27 февраля 17:30 и 28 февраля 09:41 UTC, поэтому её тег — последний check-in 27 февраля. Патч 1.0001 (установщик от 23 марта 2007 г.) несёт конфиги и скрипты на 22 марта 19:26 UTC, найденные побайтово в его `gamedata.dbb`.

{unofficial("ru")}
"""


def replace(path, start, end, text):
    s = path.read_text("utf-8")
    i, j = s.index(start), s.index(end)
    path.write_text(s[:i] + text + "\n" + s[j:], "utf-8", newline="\n")


replace(BX / "README.md", "## X-Ray 1.0 development builds (planned)", "## What works", EN)
replace(BX / "README.ru.md", "## Билды X-Ray 1.0 времён разработки (план)", "## Что работает", RU)
print("done", len(rows), "rows; described:", sorted(done, key=lambda b: int(b.split("-")[0])))
