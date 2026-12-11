X-Ray 1.0 build 1971 (xrCore 2004-11-23)

[![Patreon](https://c5.patreon.com/external/logo/become_a_patron_button.png)](https://www.patreon.com/cw/shibisty)

Part of the X-Ray renderer museum / часть музея рендеров X-Ray:
[blender-xray](https://github.com/shibisty/blender-xray) — the original X-Ray renderers inside Blender
(оригинальные рендеры X-Ray внутри Blender). Commit messages and tags written with
[claude-commit-changer](https://github.com/shibisty/claude-commit-changer).

## English

One week after build 1964. Alexmx reorganises the game configs: the flat `xrStalker` folder becomes
`xrStalkerOld`, and a new `xrStalker/Config` tree with subfolders for creatures, gameplay, multiplayer, text, UI
and weathers is included from one `System.ltx`. Lua menus move onto a shared base dialog, with load and save
dialogs. The actor can sprint, `xrCompress` builds difference packages with `-dpack`, and R1 culls lights with the
hierarchical occlusion map. New names appear in the log: Satan works on the UI, and "Version" checks in build
files.
**Segment:** build-1964 → 2004-11-23 09:55 UTC, **344 check-ins**: Satan 67, Oles 49, Alexmx 46, Slipch 43,
Dima 29, Dandy 27, Mad Max 18, Yuriy 17, Jim 13, Andy 13, Version 9, Prof 6, Stohe 4, Jon 3.
**Engine:** DirectX 9, `xrCore.dll`, `xrRender_R1.dll`, `xrRender_R2.dll`, `xrSound.dll`, `xrCDB.dll`,
`xrParticles.dll`, `xrNetServer.dll`, `xrLUA.dll`, `xrXMLParser.dll`, `xrSE_Factory.dll`, `xrCPU_Pipe.dll`,
`ode.dll`, with the Ogg Vorbis and OpenAL DLLs and the .NET `xrLauncher.dll`.
**Binaries checked:** the core DLLs (`xrCore`, `xrLUA`, `xrCDB`, `xrSound`) were linked on 2004-11-23 at
10:40–10:41 UTC, `XR_3DA.exe` at 10:41, `ode` at 10:42, `xrRender_R2` at 10:43 and `xrRender_R1` at 10:47. The
archive's `xrGame` was relinked three days later (11-26 10:23), so it also has later check-ins of 11-23. The
original checkpoint, Slipch's 16:17 check-in, is five and a half hours after the core link, so the tag was moved
to Jim's 09:55 check-in, the last one before 10:40.

### What appeared in this segment

- **Config tree** (Alexmx, Dandy): the new `xrStalker/Config` tree splits the configs into creatures, gameplay
  (character descriptions, dialogs, encyclopedia), multiplayer, Russian text, UI and weathers. `System.ltx`
  includes files from subfolders, nested includes resolve relative to the including file, and configs load from
  `$game_config$`. XML files are found through folder aliases, and 232 Lua scripts move under `xrStalker/Scripts`.
- **Lua menus** (Satan, Andy): main menu, options, new game, load and save dialogs share a `base_dialog` class.
  Save lists show file names and dates sorted by modification time, and a new tab button control appears.
- **Packaging and tools** (Andy, Alexmx): `xrCompress` packs the differences against the game data with
  `-dpack` and adds the level graph and game graph to the archives. A new MFC tool, `xrUpdate`, runs copy and
  execute tasks from a task tree. A comment in `evaluation.ltx` marks a build given to KD Labs for internal review.
- **Rendering** (Oles): R1 culls lights against the hierarchical occlusion map, and the occlusion test becomes
  simpler. Anisotropic filtering and mip bias get console variables, blended particles use a clipping vertex
  shader, and the `ICF` macro marks the few functions the profiler says must be force-inlined.
- **Actor and physics** (Slipch, Mad Max): the actor can sprint, and weapons are hidden while sprinting or doing
  other actions. The actor's physics body gets a sphere that only collides with stalkers, and creatures send torso
  roll over the network.
- **Scripts and AI** (Dima, Stohe, Jim, Prof): `smart_cast` gets more specializations and a report of
  unoptimised cases. A script-exported game time class appears, and a batch of new Lua schemes adds campers,
  helicopters, spawners, outcasts and a secret lab killer. The chimera and pseudo-giant are rebalanced.

## Русский

Неделя после билда 1964. Alexmx перестраивает конфиги игры: плоская папка `xrStalker` становится `xrStalkerOld`,
а новое дерево `xrStalker/Config` с подпапками для существ, геймплея, мультиплеера, текстов, интерфейса и погоды
подключается из одного `System.ltx`. Меню на Lua переведены на общий базовый диалог, появились диалоги загрузки и
сохранения. Актёр умеет бегать спринтом, `xrCompress` собирает пакеты разницы ключом `-dpack`, а R1 отсекает
источники света по иерархической карте перекрытий. В логе появляются новые имена: Satan работает над интерфейсом,
а «Version» кладёт файлы сборки.
**Сегмент:** build-1964 → 2004-11-23 09:55 UTC, **344 check-in'а**: Satan 67, Oles 49, Alexmx 46, Slipch 43,
Dima 29, Dandy 27, Mad Max 18, Yuriy 17, Jim 13, Andy 13, Version 9, Prof 6, Stohe 4, Jon 3.
**Движок:** DirectX 9, `xrCore.dll`, `xrRender_R1.dll`, `xrRender_R2.dll`, `xrSound.dll`, `xrCDB.dll`,
`xrParticles.dll`, `xrNetServer.dll`, `xrLUA.dll`, `xrXMLParser.dll`, `xrSE_Factory.dll`, `xrCPU_Pipe.dll`,
`ode.dll`, DLL Ogg Vorbis и OpenAL и `xrLauncher.dll` на .NET.
**Сверено с бинарниками:** DLL ядра (`xrCore`, `xrLUA`, `xrCDB`, `xrSound`) слинкованы 2004-11-23 в 10:40–10:41 UTC,
`XR_3DA.exe` — в 10:41, `ode` — в 10:42, `xrRender_R2` — в 10:43, `xrRender_R1` — в 10:47. `xrGame` в архиве
перелинкован через три дня (26.11 в 10:23), поэтому в нём есть и более поздние check-in'ы 23.11. Исходная
контрольная точка, check-in Slipch в 16:17, на пять с половиной часов позже линковки ядра, поэтому тег перенесён
на check-in Jim в 09:55 — последний до 10:40.

### Что появилось в этом сегменте

- **Дерево конфигов** (Alexmx, Dandy): новое дерево `xrStalker/Config` разделяет конфиги на существ, геймплей
  (описания персонажей, диалоги, энциклопедия), мультиплеер, русские тексты, интерфейс и погоду. `System.ltx`
  подключает файлы из подпапок, вложенные include ищутся относительно подключающего файла, а конфиги грузятся из
  `$game_config$`. XML-файлы находятся через псевдонимы папок, а 232 скрипта Lua перенесены в `xrStalker/Scripts`.
- **Меню на Lua** (Satan, Andy): главное меню, настройки, новая игра, загрузка и сохранение используют общий класс
  `base_dialog`. Списки сохранений показывают имена файлов и даты с сортировкой по времени изменения, появился
  элемент-вкладка.
- **Упаковка и инструменты** (Andy, Alexmx): `xrCompress` упаковывает разницу с игровыми данными ключом `-dpack`
  и добавляет в архивы граф уровня и игровой граф. Новый инструмент на MFC, `xrUpdate`, выполняет задачи
  копирования и запуска из дерева задач. Комментарий в `evaluation.ltx` отмечает сборку, переданную KD Labs для
  внутреннего ознакомления.
- **Рендер** (Oles): R1 отсекает источники света по иерархической карте перекрытий, а проверка перекрытий
  упростилась. У анизотропной фильтрации и смещения mip-уровней появились консольные переменные, полупрозрачные
  частицы используют вершинный шейдер с отсечением, а макрос `ICF` помечает те немногие функции, которые по
  данным профайлера нужно встраивать принудительно.
- **Актёр и физика** (Slipch, Mad Max): актёр умеет бегать спринтом, а оружие прячется во время спринта и других
  действий. У физического тела актёра появилась сфера, которая сталкивается только со сталкерами, а существа
  передают по сети наклон торса.
- **Скрипты и ИИ** (Dima, Stohe, Jim, Prof): у `smart_cast` появились новые специализации и отчёт о
  неоптимизированных случаях. Появился экспортированный в скрипты класс игрового времени, а пачка новых схем на
  Lua добавляет засадных, вертолёты, спавнеры, изгоев и убийцу из секретной лаборатории. Химера и псевдогигант
  перебалансированы.

---

## Links / Ссылки

- [blender-xray](https://github.com/shibisty/blender-xray): X-Ray renderer museum in Blender / музей рендеров X-Ray в Blender
- [claude-commit-changer](https://github.com/shibisty/claude-commit-changer): the tool used to rewrite the commit messages / инструмент, которым переписаны сообщения коммитов
- [museum-notes](https://github.com/shibisty/xray-vss-archive/tree/museum-notes): method, build table, per-build texts / методика, таблица билдов, тексты билдов
- Source archive / исходный архив: [ixray-team/xray-vss-archive](https://github.com/ixray-team/xray-vss-archive)

[![Patreon](https://c5.patreon.com/external/logo/become_a_patron_button.png)](https://www.patreon.com/cw/shibisty)

If this project helps you, consider supporting its development on Patreon ❤️
