X-Ray 1.0 build 2205 (xrCore 2005-04-15)

[![Patreon](https://c5.patreon.com/external/logo/become_a_patron_button.png)](https://www.patreon.com/cw/shibisty)

Part of the X-Ray renderer museum / часть музея рендеров X-Ray:
[blender-xray](https://github.com/shibisty/blender-xray) — the original X-Ray renderers inside Blender
(оригинальные рендеры X-Ray внутри Blender). Commit messages and tags written with
[claude-commit-changer](https://github.com/shibisty/claude-commit-changer).

## English

Eleven weeks after build 2218, the longest segment so far in this part of the archive. Stohe builds a Lua state
manager for stalkers, Lua modules now load on first use, and all script callbacks go through one `set_callback`. The
Bar, Dark Valley and Garbage get quests, gulags and thousands of lines of dialogs. Oles moves level geometry into
`level.geom` and the visual classes into the renderer DLLs, and Dima builds a sector navigation graph over the AI map.
Multiplayer gets a null Direct3D device for a dedicated server, a new buy menu, kill icons and a data check against
cheating. Sound gets an occlusion map, and the helicopter, phantoms and artefact activation arrive.
**Segment:** build-2218 → 2005-04-15 15:13 UTC, **5963 check-ins**: Stohe 528, Andy 497, Oles 494, Dima 455,
Mad Max 411, Alexmx 386, Sidorovych 339, Slipch 335, Jim 325, Zmey 283, Yuriy 268, Koan 251, Prof 238, Krondor 235,
Satan 211, Chugai 193, Version 135, Shyshkin 89, Rainbow 72, Lestat 64, Mustdie 59, Vovan 44, Anton 20, Glory 18,
Dk 12, Dandy 1.
**Engine:** DirectX 9, `xrCore.dll`, `xrRender_R1.dll`, `xrRender_R2.dll`, `xrSound.dll`, `xrCDB.dll`,
`xrParticles.dll`, `xrNetServer.dll`, `xrLUA.dll`, `xrXMLParser.dll`, `xrSE_Factory.dll`, `xrCPU_Pipe.dll`,
`ode.dll`, with the Ogg Vorbis and OpenAL DLLs and the .NET `xrLauncher.dll`. The `Stalker_net` project for the
dedicated server `Stalker_net.exe` appears in this segment.
**Binaries checked:** there are no genuine binaries of build 2205. The archive `xrCore_build_2205_-_Apr_15_2005.7z`
holds the engine of build 2215: its `xrCore.dll` (linked 2005-04-25 at 14:34 UTC, `__DATE__` "Apr 25 2005"),
`xrRender_R1`, `xrRender_R2`, `xrLUA` and `xrSound` are byte-identical to the 2215 archive, `xrGame.dll` differs in
2 bytes, and `XR_3DA.exe` is a different, repacked file with the same link time. Only `xrSE_Factory.dll` (linked
2005-04-15 at 12:08 UTC) and the tools `dxt.dll` and `ETools.dll` date from April 15. The Borland editor libraries
`xrCoreB`, `xrECoreB` and `xrSoundB` are from April 12–13, and two older cores, `1_xrCore.dll` (03-23) and
`_xrCore.dll` (03-20), lie beside them. The checkpoint is therefore kept on the last check-in of 2005-04-15, Andy's at
15:13 UTC, as an upper bound, as for build 2008.

### What appeared in this segment

- **Lua and NPC logic** (Stohe, Zmey, Dima, Chugai, Sidorovych): the state manager (`state_mgr*.script`,
  `state_lib.script`, design doc `state_manager.doc`) drives stalker body, weapon, mental and animation states.
  `module()` is dropped: `_G` loads a `.script` on first use. Callbacks become `set_callback(callback.<type>, ...)`.
  New schemes include `xr_attendant`, `xr_companion` (it replaces `xr_follower`), `xr_combat_monolith`, `xr_use`,
  `sr_sound` and `level_weathers`. Logic state is now saved with the game.
- **Story content** (Koan, Krondor, Stohe, Sidorovych, Chugai): the Bar gets Dolg, arena, barman and hunter quests in
  a `dialogs_bar.xml` rewritten dozens of times. Dark Valley gets the bandit camp, prisoner, escort and code locks,
  Garbage and Radar get gulags, and Military the Freedom base. Item and money transfers produce news, and quest map
  spots move into per-level XML files pulled in by the new `#include` of `xrXMLParser`.
- **AI and monsters** (Dima, Jim, Alexmx): `CLevelNavigationGraph` builds convex sectors over the AI map and stores
  them in `level_sectors.ai`. A GUID now ties the AI map, game graph, cross table, spawn and saves together
  ("REBUILD SPAWN!"). The Controller can take over other monsters, the psy-antenna spawns phantoms
  (`CSE_ALifeCreaturePhantom`), and path building runs on `Device.seqParallel`. Spawn version goes from 95 to 101.
- **Rendering** (Oles, Alexmx): level geometry moves into `level.geom` and `level.geomx`, with the OGF chunks
  `OGF_GCONTAINER`, `OGF_SWIDATA` and `OGF_FASTPATH` and VIPM progressive meshes built in `xrLC`. Visual classes move
  from `xr_3da` into the R1 and R2 DLLs. R2 gets a Z-prefill (`r2_zfill`), a fast shadow-map path and moving cloud
  shadows on the sun. R1 gets `r1_dlights_clip`, and `xrCDB` gets an SSE ray-vs-AABB test.
- **Engine core** (Oles, Version, Alexmx): `CSheduler` drops Win32 fibers for a time-sliced loop with an adaptive
  budget and deferred registration. `xrCore` gets a thread API that sets SSE flush-to-zero, the object list splits
  into active and sleeping objects, and objects and models are prefetched at game start from `prefetch.ltx`.
- **Sound and tools** (Alexmx): `xrSound` loads a sound occlusion map `level.som` built in the Level Editor, uses
  it in `get_occlusion_to` and scales AI hearing by a per-source `max_ai_distance`. `ETools` becomes a CDB facade for
  the editors, and editor file locks go into `access.ini`.
- **Multiplayer** (Mad Max, Satan, Oles): `-dedicated` loads the stub `xrD3D9-Null`. The buy menu is rebuilt on
  `CUIBag` with autobuy, kill messages show weapon and headshot icons, and hit sectors appear on the map. `M_CL_AUTH`
  compares data hashes ("Data verification failed. Cheater?"), and `M_PAUSE_GAME` pauses the whole game.
- **Game systems** (Andy, Slipch, Mad Max, Yuriy, Prof): the helicopter is rewritten and scripted through `bind_heli`
  and `heli_move`, and artefacts get an activation sequence. The knife gets a back-stab (`wound_2`), outfits protect
  per bone, `zones.ltx` splits into per-anomaly files, and weapons get strap positions on the back.

## Русский

Одиннадцать недель после билда 2218 — самый длинный сегмент в этой части архива. Stohe строит для сталкеров
менеджер состояний на Lua, модули Lua теперь загружаются при первом обращении, а все скриптовые колбэки идут через
единый `set_callback`. Бар, Тёмная долина и Свалка получают квесты, gulag'и и тысячи строк диалогов. Oles выносит
геометрию уровня в `level.geom`, а визуальные классы — в DLL рендеров, Dima строит граф навигации из секторов поверх
ИИ-сетки. В мультиплеере появились пустое устройство Direct3D для выделенного сервера, новое меню покупки, иконки
убийств и проверка данных против читеров. Звук получил карту окклюзии, появились вертолёт, фантомы и активация
артефактов.
**Сегмент:** build-2218 → 2005-04-15 15:13 UTC, **5963 check-in'а**: Stohe 528, Andy 497, Oles 494, Dima 455,
Mad Max 411, Alexmx 386, Sidorovych 339, Slipch 335, Jim 325, Zmey 283, Yuriy 268, Koan 251, Prof 238, Krondor 235,
Satan 211, Chugai 193, Version 135, Shyshkin 89, Rainbow 72, Lestat 64, Mustdie 59, Vovan 44, Anton 20, Glory 18,
Dk 12, Dandy 1.
**Движок:** DirectX 9, `xrCore.dll`, `xrRender_R1.dll`, `xrRender_R2.dll`, `xrSound.dll`, `xrCDB.dll`,
`xrParticles.dll`, `xrNetServer.dll`, `xrLUA.dll`, `xrXMLParser.dll`, `xrSE_Factory.dll`, `xrCPU_Pipe.dll`,
`ode.dll`, DLL Ogg Vorbis и OpenAL и `xrLauncher.dll` на .NET. В этом сегменте появился проект `Stalker_net` для
выделенного сервера `Stalker_net.exe`.
**Сверено с бинарниками:** настоящих бинарников билда 2205 нет. Архив `xrCore_build_2205_-_Apr_15_2005.7z` содержит
движок билда 2215: его `xrCore.dll` (слинкован 2005-04-25 в 14:34 UTC, `__DATE__` "Apr 25 2005"), `xrRender_R1`,
`xrRender_R2`, `xrLUA` и `xrSound` побайтно совпадают с архивом 2215, `xrGame.dll` отличается на 2 байта, а
`XR_3DA.exe` — другой, перепакованный файл с тем же временем линковки. Только `xrSE_Factory.dll` (слинкован
2005-04-15 в 12:08 UTC) и инструменты `dxt.dll` и `ETools.dll` датированы 15 апреля. Борландовские библиотеки
редакторов `xrCoreB`, `xrECoreB` и `xrSoundB` — от 12–13 апреля, а рядом лежат два более старых ядра:
`1_xrCore.dll` (03-23) и `_xrCore.dll` (03-20). Поэтому контрольная точка оставлена на последнем check-in'е
2005-04-15 — check-in Andy в 15:13 UTC — как верхняя граница, как для билда 2008.

### Что появилось в этом сегменте

- **Lua и логика NPC** (Stohe, Zmey, Dima, Chugai, Sidorovych): менеджер состояний (`state_mgr*.script`,
  `state_lib.script`, документ `state_manager.doc`) управляет позой, оружием, ментальным состоянием и анимациями
  сталкеров. `module()` убран: `_G` загружает `.script` при первом обращении. Колбэки стали
  `set_callback(callback.<type>, ...)`. Среди новых схем — `xr_attendant`, `xr_companion` (заменяет `xr_follower`),
  `xr_combat_monolith`, `xr_use`, `sr_sound` и `level_weathers`. Состояние логики теперь сохраняется вместе с игрой.
- **Сюжетный контент** (Koan, Krondor, Stohe, Sidorovych, Chugai): Бар получил квесты «Долга», арены, бармена и
  охотника в `dialogs_bar.xml`, переписанном десятки раз. В Тёмной долине появились лагерь бандитов, пленник,
  сопровождение и кодовые замки, у Свалки и Радара — gulag'и, у Военных складов — база «Свободы». Передача
  предметов и денег порождает новости, а квестовые метки карты переехали в отдельные XML-файлы уровней,
  подключаемые новым `#include` в `xrXMLParser`.
- **ИИ и монстры** (Dima, Jim, Alexmx): `CLevelNavigationGraph` строит выпуклые секторы поверх ИИ-сетки и хранит
  их в `level_sectors.ai`. GUID теперь связывает ИИ-сетку, игровой граф, cross table, спавн и сохранения
  («REBUILD SPAWN!»). Контролёр может подчинять других монстров, пси-антенна порождает фантомов
  (`CSE_ALifeCreaturePhantom`), а построение путей идёт в `Device.seqParallel`. Версия спавна выросла с 95 до 101.
- **Рендер** (Oles, Alexmx): геометрия уровня переехала в `level.geom` и `level.geomx` с OGF-чанками
  `OGF_GCONTAINER`, `OGF_SWIDATA` и `OGF_FASTPATH` и прогрессивными мешами VIPM, которые строит `xrLC`. Визуальные
  классы перенесены из `xr_3da` в DLL R1 и R2. В R2 появились Z-prefill (`r2_zfill`), быстрый путь для карты теней
  и движущиеся тени облаков от солнца. В R1 появился `r1_dlights_clip`, а в `xrCDB` — проверка луча с AABB на SSE.
- **Ядро движка** (Oles, Version, Alexmx): `CSheduler` отказался от волокон Win32 в пользу цикла с квантами времени,
  адаптивным бюджетом и отложенной регистрацией. В `xrCore` появился API потоков, включающий SSE flush-to-zero,
  список объектов разделён на активные и спящие, а объекты и модели заранее загружаются при старте игры по
  `prefetch.ltx`.
- **Звук и инструменты** (Alexmx): `xrSound` загружает карту звуковой окклюзии `level.som`, которую строит редактор
  уровней, использует её в `get_occlusion_to` и масштабирует слышимость для ИИ по `max_ai_distance` у каждого
  источника. `ETools` стал фасадом CDB для редакторов, а блокировки файлов редакторов записываются в `access.ini`.
- **Мультиплеер** (Mad Max, Satan, Oles): с ключом `-dedicated` загружается заглушка `xrD3D9-Null`. Меню покупки
  перестроено на `CUIBag` с автопокупкой, сообщения об убийствах показывают иконки оружия и попаданий в голову, а на
  карте появились секторы попаданий. `M_CL_AUTH` сравнивает хеши данных («Data verification failed. Cheater?»), а
  `M_PAUSE_GAME` ставит на паузу всю игру.
- **Игровые системы** (Andy, Slipch, Mad Max, Yuriy, Prof): вертолёт переписан и управляется скриптами через
  `bind_heli` и `heli_move`, у артефактов появилась последовательность активации. Нож получил удар в спину
  (`wound_2`), костюмы защищают отдельные кости, `zones.ltx` разделён на файлы по аномалиям, а оружие получило
  положение на ремне за спиной.

---

## Links / Ссылки

- [blender-xray](https://github.com/shibisty/blender-xray): X-Ray renderer museum in Blender / музей рендеров X-Ray в Blender
- [claude-commit-changer](https://github.com/shibisty/claude-commit-changer): the tool used to rewrite the commit messages / инструмент, которым переписаны сообщения коммитов
- [museum-notes](https://github.com/shibisty/xray-vss-archive/tree/museum-notes): method, build table, per-build texts / методика, таблица билдов, тексты билдов
- Source archive / исходный архив: [ixray-team/xray-vss-archive](https://github.com/ixray-team/xray-vss-archive)

[![Patreon](https://c5.patreon.com/external/logo/become_a_patron_button.png)](https://www.patreon.com/cw/shibisty)

If this project helps you, consider supporting its development on Patreon ❤️
