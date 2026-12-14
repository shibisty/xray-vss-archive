# Roadmap / План

The stages after the per-build annotation. Each stage starts only when the previous one is done.
Этапы после разметки по билдам. Каждый следующий начинается после завершения предыдущего.

## 1. Official builds / Официальные билды

Describe every commit of every official build segment (see `progress.md`; checkpoints are already checked against
the binaries in `binaries.md`). After build 2947 (probably the retail 1.0000) 109 more VSS check-ins up to
2007-06-28 belong to no known build; they are likely work on the first patches.

Описать все коммиты всех сегментов официальных билдов (см. `progress.md`; чекпоинты уже сверены с бинарниками в
`binaries.md`). После билда 2947 (вероятно, релиз 1.0000) ещё 109 check-in'ов VSS до 28.06.2007 не относятся ни
к одному известному билду; скорее всего, это работа над первыми патчами.

## 2. Unofficial render checkpoints / Неофициальные чекпоинты рендера

The developers, the render programmers above all, built and tested the engine many times a day. Add a second,
clearly separate group of tags at the dates where the renderer really changes (`xrRender_R1`, `xrRender_R2`,
blenders, shaders, `xr_3da` device code). Number them with the build number formula (`xr_3da/log.cpp`: days
counted only from July) and keep them apart from the official builds in the tables and README.

Разработчики, и прежде всего программисты рендера, собирали и проверяли движок по много раз в день. Добавить
вторую, явно отделённую группу тегов в даты, где рендер реально меняется (`xrRender_R1`, `xrRender_R2`, блендеры,
шейдеры, код устройства в `xr_3da`). Номера считать по формуле номера билда (`xr_3da/log.cpp`: дни считаются
только с июля) и держать их в таблицах и README отдельно от официальных билдов.

**Done (2026-12-14):** 39 checkpoints tagged `no-<N>` ("no official"; month added where two dates give one
number), chosen from `tools/render_activity.py` (render work per day and segment) and the render commit
messages; list in `unofficial.tsv`, texts in `unofficial/`. / **Сделано:** 39 чекпоинтов с тегами `no-<N>`.

## 3. Analysis / Аналитика

When all commits are described and the unofficial render checkpoints are set:

- **Participants:** how many people can be seen in the archive, when each one appears and leaves, their roles.
- **Quantitative contribution:** check-ins, changed files and lines per person, per year and per subsystem
  (engine, renderer, AI, physics, multiplayer, UI, scripts, configs, levels, tools).
- **Qualitative contribution:** what each person actually built: features, subsystems, rewrites, fixes.
- **Before and after Dean Sharpe's arrival** (early 2005; in February 2005 THQ postponed the May 2005 release):
  how the pace, the composition of the work and the build cadence changed. A first look at the data (2026-12-12):
  the volume peaks in 2004 (26 216 check-ins, September 2004 is the busiest month), while 2005 has 21 577; the
  share of content (configs, scripts, xml) jumps from 30 % in 2004 to 51 % in 2005, the renderer and core exe fall
  to about 4 %, tools to 15 %; official builds go from ~30 a year to 7; April–May 2005 is a dip (1 432 and 611).
- **Feature timeline:** when each feature appears, grows and is cut, from the build notes and commit messages.
- **Bugs of the release build:** find the known bugs of the release (build 2947 / 1.0000) in the code and trace
  each one to the check-in and the author that introduced it (`git blame` on the described history).

**Data:** `tools/participant_stats.py` (no binaries needed) writes `analysis/participants.json`,
`analysis/participants.md` and `analysis/team_monthly.csv`: per person commits, dates, active months, lines,
areas (render, engine core, AI/A-Life, physics, UI, multiplayer, game code, Lua bindings, scripts, configs, xml,
tools), builds, and the split before and from February 2005.

**Form:** an improvised infographic right in the README of the fork (branch `default`), rendered by GitHub without images: Mermaid charts
(`pie`, `gantt` and `timeline` for the build cadence and features, `xychart-beta` for check-ins per month and
year), text bar charts in tables (`████▌` scaled to the maximum), short cards per person and per period. Every
figure is computed by a script in `tools/` from the described history, so it can be regenerated.

Sketch of the style (data of 2026-12-12):

| Year | Check-ins | | Content share |
|---|---:|---|---:|
| 2003 | 14 689 | `███████████▏` | 10 % |
| 2004 | 26 216 | `████████████████████` | 30 % |
| 2005 | 21 577 | `████████████████▍` | 51 % |
| 2006 | 10 698 | `████████▏` | 51 % |

Когда все коммиты описаны и неофициальные чекпоинты рендера расставлены:

- **Участники:** сколько людей видно в архиве, когда каждый появляется и уходит, их роли.
- **Количественный вклад:** check-in'ы, изменённые файлы и строки по людям, годам и подсистемам (движок, рендер,
  ИИ, физика, мультиплеер, UI, скрипты, конфиги, уровни, инструменты).
- **Качественный вклад:** что каждый на самом деле сделал: фичи, подсистемы, переписывания, исправления.
- **До и после приезда Дина Шарпа** (начало 2005 г.; в феврале 2005 г. THQ перенесла релиз с мая 2005 г.): как
  поменялись темп, состав работы и частота билдов. Первый взгляд на данные (2026-12-12): пик объёма — 2004 г.
  (26 216 check-in'ов, самый плотный месяц — сентябрь 2004 г.), в 2005 г. — 21 577; доля контента (конфиги,
  скрипты, xml) растёт с 30 % в 2004 г. до 51 % в 2005 г., рендер и ядро exe падают примерно до 4 %, инструменты
  до 15 %; официальных билдов было ~30 в год, стало 7; апрель–май 2005 г. — провал (1 432 и 611).
- **Таймлайн фич:** когда каждая фича появляется, развивается и вырезается, по описаниям билдов и коммитов.
- **Баги релизного билда:** найти известные баги релиза (билд 2947 / 1.0000) в коде и проследить каждый до
  check-in'а и автора, который его внёс (`git blame` по размеченной истории).

**Форма:** импровизированная инфографика прямо в README форка (ветка `default`), которую GitHub рисует без картинок: диаграммы Mermaid
(`pie`, `gantt` и `timeline` для частоты билдов и фич, `xychart-beta` для check-in'ов по месяцам и годам),
текстовые столбики в таблицах (`████▌` в масштабе максимума), короткие карточки по людям и периодам. Каждая цифра
считается скриптом из `tools/` по размеченной истории, чтобы её можно было пересчитать.

**Progress (2026-12-14):** roles and profiles of all 46 people in `analysis/people.md`; the year before vs the year
from February 2005 in `analysis/sharpe.md`. Commit dates in all analysis scripts are now days in UTC+3 (`TZ=UTC-3`;
git on Windows ignored zone names). Feature timeline in `analysis/features.md` (830 events, 259 features, 28 cuts). Cut content in `analysis/cuts.md` (68 registry differences: 19 cut, 30 replaced, 19 test; 58 cuts from commit messages). Infographic in the fork README (`tools/infographic.py`, section "In numbers" between markers). Release bugs in `analysis/release_bugs.md`: 28 bugs of 1.0000 fixed after the release, traced to their origin commits. Stage 3 is done. / Этап 3 завершён.
**2026-12-15:** patch 1.0003 rebuilt from its bsdiff diffs and tagged `build-2947-patch3` (10 of 14 check-ins). The
`gamedata.db*` archives of 1.0000–1.0006 are now readable (`tools/xrdb.py`); `analysis/post_vss.md` shows which of
the last 23 check-ins reached patches 1.0004–1.0006 and what the patches changed outside VSS. / Патч 1.0003
восстановлен из диффов bsdiff и отмечен тегом `build-2947-patch3`; архивы `gamedata.db*` версий 1.0000–1.0006
читаются, а `analysis/post_vss.md` показывает, какие из последних 23 чекинов дошли до патчей 1.0004–1.0006 и что
патчи меняли вне VSS. / **Ход:** роли и профили 46
участников; сравнение года до и года после февраля 2005.
