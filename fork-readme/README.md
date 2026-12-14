# X-Ray Archive

Converted repository with the history of *X-Ray* 1.0 game engine development

## Overview

The history stored in this repository covers the period of development of *X-Ray* 1.0 game engine from 2002 to 2007. This engine was used by **S.T.A.L.K.E.R. Oblivion Lost** which was then replaced by **S.T.A.L.K.E.R. Shadow of Chernobyl**

Initially development repository was managed through the *Visual SourceSafe* which was converted to *Git* after publication. **Some data may be lost!**

## This fork: the annotated history

This is a fork of [`ixray-team/xray-vss-archive`](https://github.com/ixray-team/xray-vss-archive), part of the
X-Ray renderer museum ([blender-xray](https://github.com/shibisty/blender-xray)). Code, authors, dates and
commit order are untouched; only the messages are new.

- **Every commit has a message** in English and Russian that says what its diff really changes
  (83 868 of 83 869; the 90 commits of 2018–2020 that added missed files to the published archive are described
  as such, see [`archive-additions.md`](https://github.com/shibisty/xray-vss-archive/blob/museum-notes/archive-additions.md);
  the last commit, README and license of 2022, keeps its message).
- **Every official build is a tag** [`build-<N>`](https://github.com/shibisty/xray-vss-archive/tags): 63 builds
  from 1097 (February 2002) to 2947 (March 2007). The tag sits on the last check-in that made it into the
  build, checked against the link times of the leaked binaries, and its text describes what appeared since
  the previous build. Of the 109 check-ins after 2947, the 72 that went into patch 1.0001 end at
  [`build-2947-patch1`](https://github.com/shibisty/xray-vss-archive/releases/tag/build-2947-patch1), the next 14 at [`build-2947-patch3`](https://github.com/shibisty/xray-vss-archive/releases/tag/build-2947-patch3)
  (patch 1.0003, assembled selectively: 10 of them are in it, the tag text lists the 4 that are not), and the rest, up to the last one of the
  VSS history (2007-06-28), at [`build-2947-tail`](https://github.com/shibisty/xray-vss-archive/releases/tag/build-2947-tail).
- **Unofficial render checkpoints** are tagged [`no-<N>`](https://github.com/shibisty/xray-vss-archive/tags) ("no official"): 39 dates
  between official builds where the renderer really changed, numbered by the same formula, listed in
  [`unofficial.tsv`](https://github.com/shibisty/xray-vss-archive/blob/museum-notes/unofficial.tsv).
- **The original history** is kept as branch `original/default` and tags `refs/original-tags/build-*`, `refs/original-tags/no-*`.

### Notes, methods and statistics: branch [`museum-notes`](https://github.com/shibisty/xray-vss-archive/tree/museum-notes)

| What | Where |
|---|---|
| How the work is done, rules, build number formula | [`README.md`](https://github.com/shibisty/xray-vss-archive/blob/museum-notes/README.md) |
| What is new in each build | [`builds/`](https://github.com/shibisty/xray-vss-archive/tree/museum-notes/builds) |
| Checkpoints and binary evidence | [`builds.tsv`](https://github.com/shibisty/xray-vss-archive/blob/museum-notes/builds.tsv), [`binaries.md`](https://github.com/shibisty/xray-vss-archive/blob/museum-notes/binaries.md) |
| Participants: commits, areas, before and after February 2005 | [`analysis/participants.md`](https://github.com/shibisty/xray-vss-archive/blob/museum-notes/analysis/participants.md) |
| People: roles and profiles | [`analysis/people.md`](https://github.com/shibisty/xray-vss-archive/blob/museum-notes/analysis/people.md) |
| Before and from February 2005 | [`analysis/sharpe.md`](https://github.com/shibisty/xray-vss-archive/blob/museum-notes/analysis/sharpe.md) |
| Feature timeline, cut content | [`analysis/features.md`](https://github.com/shibisty/xray-vss-archive/blob/museum-notes/analysis/features.md), [`analysis/cuts.md`](https://github.com/shibisty/xray-vss-archive/blob/museum-notes/analysis/cuts.md) |
| Bugs of 1.0000 and where they came from | [`analysis/release_bugs.md`](https://github.com/shibisty/xray-vss-archive/blob/museum-notes/analysis/release_bugs.md) |
| Patches 1.0001–1.0006 against VSS | [`analysis/post_vss.md`](https://github.com/shibisty/xray-vss-archive/blob/museum-notes/analysis/post_vss.md) |
| Plan: render checkpoints, analysis, infographic | [`ROADMAP.md`](https://github.com/shibisty/xray-vss-archive/blob/museum-notes/ROADMAP.md) |
| Messages per segment and scripts | [`messages/`](https://github.com/shibisty/xray-vss-archive/tree/museum-notes/messages), [`tools/`](https://github.com/shibisty/xray-vss-archive/tree/museum-notes/tools) |

## Этот форк: размеченная история

Форк [`ixray-team/xray-vss-archive`](https://github.com/ixray-team/xray-vss-archive), часть музея рендеров
X-Ray ([blender-xray](https://github.com/shibisty/blender-xray)). Код, авторы, даты и порядок коммитов не
тронуты, новые только сообщения.

- **У каждого коммита есть сообщение** на английском и русском о том, что на самом деле меняет его дифф
  (83 868 из 83 869; 90 коммитов 2018–2020 годов, которыми в опубликованный архив добавляли пропущенные файлы,
  описаны именно так, см. [`archive-additions.md`](https://github.com/shibisty/xray-vss-archive/blob/museum-notes/archive-additions.md);
  последний коммит, README и лицензия 2022 года, сохраняет своё сообщение).
- **Каждый официальный билд — тег** [`build-<N>`](https://github.com/shibisty/xray-vss-archive/tags): 63 билда
  от 1097 (февраль 2002) до 2947 (март 2007). Тег стоит на последнем чекине, который попал в билд (проверено
  по времени линковки утёкших бинарников), а текст тега описывает, что появилось с предыдущего билда. Из 109 чекинов после 2947 те 72, что вошли в патч 1.0001, заканчиваются тегом
  [`build-2947-patch1`](https://github.com/shibisty/xray-vss-archive/releases/tag/build-2947-patch1), следующие 14 — тегом [`build-2947-patch3`](https://github.com/shibisty/xray-vss-archive/releases/tag/build-2947-patch3)
  (патч 1.0003 собран выборочно: в него вошли 10 из них, 4 невошедших перечислены в тексте тега), а остальные, до последнего в истории VSS
  (2007-06-28), — тегом [`build-2947-tail`](https://github.com/shibisty/xray-vss-archive/releases/tag/build-2947-tail).
- **Неофициальные чекпоинты рендера** отмечены тегами [`no-<N>`](https://github.com/shibisty/xray-vss-archive/tags) («no official»):
  39 дат между официальными билдами, когда рендер реально менялся, с номерами по той же формуле, список — в
  [`unofficial.tsv`](https://github.com/shibisty/xray-vss-archive/blob/museum-notes/unofficial.tsv).
- **Исходная история** сохранена в ветке `original/default` и тегах `refs/original-tags/build-*`, `refs/original-tags/no-*`.

Заметки, методика и статистика — в ветке [`museum-notes`](https://github.com/shibisty/xray-vss-archive/tree/museum-notes)
(таблица выше): описания билдов, доказательства по бинарникам, участники и их роли, сравнение до и после
февраля 2005, таймлайн фич, вырезанное, баги 1.0000, план. Сводка — в разделе «В цифрах» ниже.

<!-- infographic:start -->
## In numbers / В цифрах

Generated by [`tools/infographic.py`](https://github.com/shibisty/xray-vss-archive/blob/museum-notes/tools/infographic.py) from [`analysis/`](https://github.com/shibisty/xray-vss-archive/blob/museum-notes/analysis). Development history up to 2007 (71 931 commits without Visual Studio probe check-ins and the Admin imports); commit dates in UTC+3. / История разработки до 2007 г. (71 931 коммит без служебных check-in'ов Visual Studio и импортов Admin); даты в UTC+3.

### Commits per year / Коммиты по годам

```mermaid
xychart-beta
  title "Commits per year"
  x-axis ["2002", "2003", "2004", "2005", "2006", "2007"]
  y-axis 0 --> 21490
  bar [8226, 11386, 21490, 19821, 9854, 1154]
```

### Team size / Размер команды

People with at least one commit, average per month of each quarter. / Людей с коммитами, в среднем в месяц по кварталам.

```mermaid
xychart-beta
  title "Active people per month"
  x-axis ["02Q1", "02Q2", "02Q3", "02Q4", "03Q1", "03Q2", "03Q3", "03Q4", "04Q1", "04Q2", "04Q3", "04Q4", "05Q1", "05Q2", "05Q3", "05Q4", "06Q1", "06Q2", "06Q3", "06Q4", "07Q1", "07Q2"]
  y-axis 0 --> 26
  bar [2, 3, 3, 5, 5, 8, 8, 10, 14, 17, 20, 21, 24, 24, 26, 26, 25, 23, 17, 18, 12, 4]
```

### From code to content / От кода к контенту

Share of file changes, %: bars — scripts, configs and texts; line — engine and game code. Game configs and scripts entered VSS only in mid-2003, so the bars start there. / Доля изменений файлов, %: столбцы — скрипты, конфиги и тексты; линия — код движка и игры. Конфиги и скрипты игры появились в VSS только в середине 2003 г.

```mermaid
xychart-beta
  title "Content (bars) vs code (line), %"
  x-axis ["02Q1", "02Q2", "02Q3", "02Q4", "03Q1", "03Q2", "03Q3", "03Q4", "04Q1", "04Q2", "04Q3", "04Q4", "05Q1", "05Q2", "05Q3", "05Q4", "06Q1", "06Q2", "06Q3", "06Q4", "07Q1", "07Q2"]
  y-axis 0 --> 100
  bar [0, 0, 0, 0, 0, 5, 7, 13, 14, 14, 26, 32, 36, 43, 51, 38, 55, 54, 27, 40, 88, 96]
  line [36, 36, 54, 65, 56, 64, 61, 52, 51, 52, 44, 46, 45, 46, 34, 35, 37, 39, 69, 49, 9, 0]
```

### Builds / Билды

Official builds tagged [`build-<N>`](https://github.com/shibisty/xray-vss-archive/blob/museum-notes/builds.tsv) (bars) and unofficial render checkpoints [`no-<N>`](https://github.com/shibisty/xray-vss-archive/blob/museum-notes/unofficial.tsv) (line) per year. / Официальные билды (столбцы) и неофициальные чекпоинты рендера (линия) по годам.

```mermaid
xychart-beta
  title "Builds per year"
  x-axis ["2002", "2003", "2004", "2005", "2006", "2007"]
  y-axis 0 --> 23
  bar [9, 15, 23, 7, 6, 3]
  line [9, 11, 8, 6, 4, 1]
```

### Milestones / Вехи

| When | Tag | Milestone | Веха |
|---|---|---|---|
| 2002-02 | [`build-1097`](https://github.com/shibisty/xray-vss-archive/releases/tag/build-1097) | first build in the archive: DX8 renderer inside the exe, xrLC lightmaps | первый билд архива: рендер DX8 в exe, лайтмапы xrLC |
| 2002-05 | [`build-1114`](https://github.com/shibisty/xray-vss-archive/releases/tag/build-1114) | stalker AI, ODE physics, rain, EAX sound; rats, zombies, crows | ИИ сталкеров, физика ODE, дождь, звук EAX; крысы, зомби, вороны |
| 2002-08 | [`build-1154`](https://github.com/shibisty/xray-vss-archive/releases/tag/build-1154) | first car, anomalies, Level Editor | первая машина, аномалии, Level Editor |
| 2002-11 | [`build-1230`](https://github.com/shibisty/xray-vss-archive/releases/tag/build-1230) | multiplayer Deathmatch with buy menu, save/load | мультиплеер Deathmatch с меню покупки, сохранения |
| 2002-12 | [`build-1265`](https://github.com/shibisty/xray-vss-archive/releases/tag/build-1265) | A-Life offline simulation, level graph navigation, dogs | офлайн-симуляция A-Life, навигация по графу уровня, собаки |
| 2003-03 | [`no-1488`](https://github.com/shibisty/xray-vss-archive/releases/tag/no-1488) | renderer moved into xrRender_R1.dll | рендер вынесен в xrRender_R1.dll |
| 2003-04 | [`no-1479`](https://github.com/shibisty/xray-vss-archive/releases/tag/no-1479) | R2 deferred renderer with sun shadows | отложенный рендер R2 с тенями от солнца |
| 2003-07 | [`build-1475`](https://github.com/shibisty/xray-vss-archive/releases/tag/build-1475) | Lua scripting, surge, trader, inventory; flesh and chimera | скрипты Lua, выброс, торговец, инвентарь; плоть и химера |
| 2003-09 | [`build-1537`](https://github.com/shibisty/xray-vss-archive/releases/tag/build-1537) | weather system, bloodsucker, outfits | система погоды, кровосос, костюмы |
| 2004-01 | [`build-1851`](https://github.com/shibisty/xray-vss-archive/releases/tag/build-1851) | PDA | КПК |
| 2004-02 | [`build-1844`](https://github.com/shibisty/xray-vss-archive/releases/tag/build-1844) | helicopter | вертолёт |
| 2004-02 | [`build-1849`](https://github.com/shibisty/xray-vss-archive/releases/tag/build-1849) | GOAP planner for stalkers, new HUD | GOAP-планировщик сталкеров, новый HUD |
| 2004-05 | [`build-1833`](https://github.com/shibisty/xray-vss-archive/releases/tag/build-1833) | Team Deathmatch, Artefact Hunt, dedicated server; burer, controller | Team Deathmatch, Artefact Hunt, выделенный сервер; бюрер, контролёр |
| 2004-06 | [`build-1842`](https://github.com/shibisty/xray-vss-archive/releases/tag/build-1842) | level Escape, task manager, Lua debugger | уровень Escape, менеджер заданий, отладчик Lua |
| 2004-08 | [`build-1865`](https://github.com/shibisty/xray-vss-archive/releases/tag/build-1865) | smart terrains (gulags), encyclopedia and diary | смарт-террейны (гулаги), энциклопедия и дневник |
| 2004-10 | [`build-1935`](https://github.com/shibisty/xray-vss-archive/releases/tag/build-1935) | factions and reputation, level Garbage; snork | группировки и репутация, уровень Свалка; снорк |
| 2005-02 |  | Dean Sharpe at GSC; the May 2005 release is postponed | Дин Шарп в GSC; релиз мая 2005 отложен |
| 2006-02 |  | old human AI classes and the rat removed | удалены старые классы людей и крыса |
| 2006-05 |  | Dead City and Darkscape switched off in the level list | Мёртвый город и Darkscape выключены в списке уровней |
| 2007-02 | [`build-2947`](https://github.com/shibisty/xray-vss-archive/releases/tag/build-2947) | retail 1.0000 | розничная 1.0000 |
| 2007-03 | [`build-2947-patch1`](https://github.com/shibisty/xray-vss-archive/releases/tag/build-2947-patch1) | patch 1.0001 | патч 1.0001 |
| 2007-05 | [`build-2947-patch3`](https://github.com/shibisty/xray-vss-archive/releases/tag/build-2947-patch3) | patch 1.0003 (selective: 10 of 14 check-ins) | патч 1.0003 (выборочно: 10 из 14 чекинов) |

Full timeline: [`analysis/features.md`](https://github.com/shibisty/xray-vss-archive/blob/museum-notes/analysis/features.md) — 830 events of 258 features. / Полный таймлайн фич.

### People / Участники

| Login | Role | Роль | Years | Commits | Share |
|---|---|---|---|---:|---|
| Oles | engine and renderer programmer | программист движка и рендера | 2002–2007 | 13 319 | `████████████` 18.5 % |
| Dima | AI and A-Life programmer | программист ИИ и A-Life | 2002–2007 | 8 721 | `████████` 12.1 % |
| Alexmx | editor and tools programmer | программист редакторов и инструментов | 2002–2006 | 6 186 | `██████` 8.6 % |
| Stohe | gameplay scripter and config editor | геймплейный скриптер и редактор конфигов | 2004–2007 | 5 301 | `█████` 7.4 % |
| Andy | gameplay and UI programmer | программист геймплея и интерфейса | 2004–2007 | 3 915 | `████` 5.4 % |
| Sidorovych | level scripter (Military) | скриптер уровня (Military) | 2003–2006 | 2 505 | `██` 3.5 % |
| Jim | monster AI programmer | программист ИИ монстров | 2003–2006 | 2 381 | `██` 3.3 % |
| Dandy | gameplay programmer (inventory, weapons, PDA) | программист геймплея (инвентарь, оружие, КПК) | 2003–2005 | 2 272 | `██` 3.2 % |
| Yuriy | weapon and physics config tuner | настройщик конфигов оружия и физики | 2004–2007 | 2 211 | `██` 3.1 % |
| Slipch | physics programmer | программист физики | 2002–2007 | 2 175 | `██` 3.0 % |
| Koan | game designer, configs and dialogs | гейм-дизайнер, конфиги и диалоги | 2003–2007 | 2 155 | `██` 3.0 % |
| Mad Max | multiplayer programmer and balancer | программист и балансировщик мультиплеера | 2003–2007 | 2 047 | `██` 2.9 % |

All 46 people with profiles: [`analysis/people.md`](https://github.com/shibisty/xray-vss-archive/blob/museum-notes/analysis/people.md). / Все 46 участников с профилями.

### Before and from February 2005 / До и с февраля 2005

A year before against a year after Dean Sharpe's first visit. / Год до и год после первого приезда Дина Шарпа.

| | 2004-02 … 2005-01 | 2005-02 … 2006-01 |
|---|---:|---:|
| Commits per month / Коммитов в месяц | 1803 | 1622 |
| Active people per month / Активных в месяц | 18.8 | 25.0 |
| Official builds / Официальных билдов | 23 | 5 |
| Code / Код | 50 % | 39 % |
| Content / Контент | 23 % | 43 % |
| Evening and night commits / Вечером и ночью | 13 % | 6 % |

Details: [`analysis/sharpe.md`](https://github.com/shibisty/xray-vss-archive/blob/museum-notes/analysis/sharpe.md). / Подробно.

### Cut / Вырезано

| When | What | Что |
|---|---|---|
| 2002-11 | hen monster (class and factory entry; sources deleted in 2003) | монстр «курица» (класс и фабрика; исходники удалены в 2003) |
| 2004-03 | buy-weapon window and map hotkey in single player | окно покупки оружия и клавиша карты в одиночной игре |
| 2004-11 | car speedometer, auto-fire, body search; the car explosion call is commented out | спидометр, автоогонь и обыск машины; вызов взрыва машины закомментирован |
| 2005-02 | fog of war on the map | туман войны на карте |
| 2005-06 | artefact merger window | окно слияния артефактов |
| 2005-07 | artefacts born in radioactive, torrid, teleport and other zones | рождение артефактов в радиоактивных, torrid, teleport и других зонах |
| 2005-08 | phantoms at the psy antenna and of the psy dog | фантомы у пси-антенны и у пси-собаки |
| 2006-02 | rat, human zombie, soldier and dwarf classes | классы крысы, зомби-человека, солдата и карлика |
| 2006-03 | intro_kill video of the tutorial; Pripyat multiplayer map | ролик intro_kill в обучении; мультиплеерная карта Припяти |
| 2006-04 | sleep and satiety of the actor | сон и сытость актора |
| 2006-05 | levels Dead City (L09_Deadcity) and Darkscape (k01_darkscape) switched off; their scripts, dialogs and tasks remain | уровни Мёртвый город (L09_Deadcity) и Darkscape (k01_darkscape) выключены; их скрипты, диалоги и задания остались |
| 2006-12 | multiplayer maps Bath, Garbage, Military 2 | мультиплеерные карты Bath, Garbage, Military 2 |
| 2007-01 | level l23_final_battle switched off | уровень l23_final_battle выключен |

All of it, with commits: [`analysis/cuts.md`](https://github.com/shibisty/xray-vss-archive/blob/museum-notes/analysis/cuts.md). / Всё вырезанное с коммитами.

### Bugs of 1.0000 / Баги 1.0000

The 109 check-ins after the retail build fix 28 bugs of 1.0000 in scripts, configs and texts; most of the buggy code first shipped in build 2945 (10) and 2571 (6). Every bug is traced to the commit that brought it in: [`analysis/release_bugs.md`](https://github.com/shibisty/xray-vss-archive/blob/museum-notes/analysis/release_bugs.md). / 109 чекинов после релиза исправляют 28 багов 1.0000 в скриптах, конфигах и текстах; больше всего ошибочного кода впервые вышло в билдах 2945 (10) и 2571 (6). Для каждого бага найден коммит, который его внёс.
<!-- infographic:end -->

## License

See [this](LICENSE.md) file for details
