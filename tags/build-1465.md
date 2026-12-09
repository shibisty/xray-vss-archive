X-Ray 1.0 build 1465 (xrCore 2003-03-05)

[![Patreon](https://c5.patreon.com/external/logo/become_a_patron_button.png)](https://www.patreon.com/cw/shibisty)

Part of the X-Ray renderer museum / часть музея рендеров X-Ray:
[blender-xray](https://github.com/shibisty/blender-xray) — the original X-Ray renderers inside Blender
(оригинальные рендеры X-Ray внутри Blender). Commit messages and tags written with
[claude-commit-changer](https://github.com/shibisty/claude-commit-changer).

## English

**The first DirectX 9 build** and the first with a separate **xrCore.dll**. Winter 2002/03: the engine core is
cut out into its own library, the renderer is ported to Direct3D 9, a deferred-shading test bed appears next to
it, and the game gets A-Life, anomalies, the stalker AI, game materials and a ragdoll.
**Segment:** build-1265 → 2003-03-05, **2 974 check-ins**: Oles 1 334, Dima 738, Alexmx 482, Slipch 241,
Reutsky 179.
**Engine:** DirectX 9 (`XR_3DA.exe` imports `d3d9.dll`; the D3D8 headers were replaced in `xr_3da/stdafx.h` on
2003-02-21 by Oles), the renderer is still part of the exe; new `xrCore.dll`.
**Binaries checked:** `xrCore.dll` linked 2003-03-05 11:34 UTC (its `__DATE__` "Mar 5 2003" gives the build
number), `XR_3DA.exe` and `xrCPU_Pipe.dll` 16:52, `xrGame.dll` 16:54; the checkpoint (15:48, the last check-in of
the day) precedes them. Two archives of this build exist; their binaries are identical.

### Engine core: xrCore.dll

- Created on 2003-01-17 as a Visual Studio .NET DLL and turned into the shared base of the engine, the
  compilers and the editors within a month: math and container templates, `Flags8/16/32`, colour helpers, the
  memory manager (`xr_new`/`xr_delete`, `Memory.mem_copy/mem_fill`, aligned allocator, usage statistics),
  FPU control, critical sections, crash handling with minidumps (`logs\<app>_<user>_<time>.mdmp`), user and
  computer name. On 2003-02-17 eighty-three base files are deleted from `xr_3da`; xrLC, xrAI, xrDO_Light and
  the C++Builder editors link the new library.

### Renderer: Direct3D 9

- The engine and the tools move from D3D8 to D3D9 (2003-02-21…27): vertex declarations
  (`D3DVERTEXELEMENT9`, new level chunk `fsL_VBUFFERS_DX9`), managed vertex and index buffers, the vertex-cache
  query, `dxerr9`, shader constant tables read from compiled HLSL (`r_constants`, `CBlender_Compile` passes
  with vertex and pixel shader names), per-level texture memory limits.
- New visuals and blenders: trees (`FTreeVisual`, `B_TREE` with a wind vertex shader), still detail objects,
  a two-texture base·detail blender; anomaly post-processing ("duality" double vision, noise, blur).
- **`TestBed/xray2render`** (from 2002-12-18, Oles): a Direct3D 9 prototype of **deferred shading** — a "FAT"
  G-buffer of position, normal and colour in 16-bit float targets, directional light with an R32F shadow map,
  bump mapping with tangent frames from NVIDIA NVMeshMender, normalization cube maps, specular-power lookup,
  bloom with a separable Gaussian filter. These experiments precede the deferred R2 renderer of later builds.

### Game (`xrGame`)

- **A-Life** (Dima, from 2002-12-25): an off-line simulation of NPCs, traders, groups, items and anomalous
  zones over the level graph, with game time, tasks, spawn groups and `game.sav`; xrAI merges level graphs
  into one `game.graph`, builds `game.spawn` and graph-to-node cross tables (`level.gct`).
- **Anomalies and detector:** `CCustomZone` with sphere/box shapes, the first anomalies **Mosquito Bald** and
  **Mincer**, a simple detector with a buzzer.
- **Stalker AI** (`CAI_Stalker`, 2003-02-26) with body states, movement and look types.
- **Game materials** (`gamemtl.xr`, material pairs for sounds, marks and physics; stored in the CFORM).
- **Physics** (Slipch): an actor ragdoll built bone by bone with joints and limits, hit impulses applied to
  bones, wall climbing, quaternion interpolation.
- Weapons SVD and SVU, a common pistol class, secondary fire; the team mode gets money settings and team-score
  phases.

### Tools

- xrLC: multi-use models (instanced geometry with its own lighting, collision and OGF export), level format
  13 → 14, build error file for the editor, logs in `logs\`.
- Particle system based on David McAllister's particle API (`ParticleDLL`) and particle groups in the editor;
  `ETools.dll` with D3DX wrappers for the editors; editors share a command layer and a property helper.

## Русский

**Первый билд на DirectX 9** и первый с отдельной **xrCore.dll**. Зима 2002/03: ядро движка выделено в
собственную библиотеку, рендер переведён на Direct3D 9, рядом появляется тестовый стенд отложенного освещения,
а игра получает A-Life, аномалии, AI сталкера, игровые материалы и рэгдолл.
**Сегмент:** build-1265 → 2003-03-05, **2 974 check-in'а**: Oles 1 334, Dima 738, Alexmx 482, Slipch 241,
Reutsky 179.
**Движок:** DirectX 9 (`XR_3DA.exe` импортирует `d3d9.dll`; заголовки D3D8 заменены в `xr_3da/stdafx.h`
2003-02-21, Oles), рендер всё ещё внутри exe; новая `xrCore.dll`.
**Сверено с бинарниками:** `xrCore.dll` слинкована 2003-03-05 в 11:34 UTC (её `__DATE__` "Mar 5 2003" и даёт
номер билда), `XR_3DA.exe` и `xrCPU_Pipe.dll` в 16:52, `xrGame.dll` в 16:54; контрольная точка (15:48, последний
check-in дня) раньше. Существует два архива этого билда, бинарники в них одинаковые.

### Ядро движка: xrCore.dll

- Создана 2003-01-17 как DLL-проект Visual Studio .NET и за месяц стала общей основой движка, компиляторов и
  редакторов: математика и шаблоны контейнеров, `Flags8/16/32`, работа с цветом, менеджер памяти
  (`xr_new`/`xr_delete`, `Memory.mem_copy/mem_fill`, выровненный аллокатор, статистика), управление FPU,
  критические секции, обработка падений с минидампами (`logs\<app>_<user>_<time>.mdmp`), имена пользователя и
  компьютера. 2003-02-17 из `xr_3da` удалены восемьдесят три базовых файла; xrLC, xrAI, xrDO_Light и редакторы
  на C++Builder подключают новую библиотеку.

### Рендер: Direct3D 9

- Движок и инструменты переходят с D3D8 на D3D9 (2003-02-21…27): декларации вершин (`D3DVERTEXELEMENT9`,
  новый чанк уровня `fsL_VBUFFERS_DX9`), буферы вершин и индексов в managed-пуле, запрос размера кэша вершин,
  `dxerr9`, таблицы констант из скомпилированных HLSL-шейдеров (`r_constants`, проходы `CBlender_Compile` с
  именами вершинного и пиксельного шейдеров), лимиты памяти текстур на уровень.
- Новые визуалы и блендеры: деревья (`FTreeVisual`, `B_TREE` с вершинным шейдером ветра), неподвижные
  детальные объекты, двухтекстурный блендер база·детейл; постобработка аномалий («двоение», шум, размытие).
- **`TestBed/xray2render`** (с 2002-12-18, Oles): прототип **отложенного освещения (deferred shading)** на
  Direct3D 9 — G-буфер «FAT» из позиции, нормали и цвета в 16-битных float-целях, направленный свет с картой
  теней R32F, бамп-маппинг с касательным базисом из NVIDIA NVMeshMender, кубические карты нормализации, таблица
  степени блика, bloom с раздельным гауссовым фильтром. Эти опыты предшествуют отложенному рендеру R2 более
  поздних билдов.

### Игра (`xrGame`)

- **A-Life** (Dima, с 2002-12-25): офлайн-симуляция NPC, торговцев, групп, предметов и аномальных зон по графу
  уровня с игровым временем, заданиями, группами спауна и `game.sav`; xrAI сливает графы уровней в один
  `game.graph`, собирает `game.spawn` и таблицы соответствия вершин графа и AI-нод (`level.gct`).
- **Аномалии и детектор:** `CCustomZone` с формами из сфер и боксов, первые аномалии **«Плешь»** (Mosquito
  Bald) и **«Мясорубка»** (Mincer), простой детектор с пищалкой.
- **AI сталкера** (`CAI_Stalker`, 2003-02-26) с положениями тела, типами движения и взгляда.
- **Игровые материалы** (`gamemtl.xr`, пары материалов для звуков, следов и физики; хранятся в CFORM).
- **Физика** (Slipch): рэгдолл актёра, собранный по костям с суставами и ограничениями, импульсы попаданий по
  костям, лазание по стенам, интерполяция кватернионами.
- Оружие СВД и СВУ, общий класс пистолетов, вторичный огонь; командный режим получает настройки денег и фазы
  победы команд.

### Инструменты

- xrLC: модели многократного использования (инстансы геометрии со своим освещением, коллизией и экспортом
  OGF), формат уровня 13 → 14, файл ошибок сборки для редактора, логи в `logs\`.
- Система частиц на основе particle API Дэвида Макаллистера (`ParticleDLL`) и группы частиц в редакторе;
  `ETools.dll` с обёртками D3DX для редакторов; редакторы используют общий слой команд и помощник свойств.

---

## Links / Ссылки

- [blender-xray](https://github.com/shibisty/blender-xray): X-Ray renderer museum in Blender / музей рендеров X-Ray в Blender
- [claude-commit-changer](https://github.com/shibisty/claude-commit-changer): the tool used to rewrite the commit messages / инструмент, которым переписаны сообщения коммитов
- [museum-notes](https://github.com/shibisty/xray-vss-archive/tree/museum-notes): method, build table, per-build texts / методика, таблица билдов, тексты билдов
- Source archive / исходный архив: [ixray-team/xray-vss-archive](https://github.com/ixray-team/xray-vss-archive)

[![Patreon](https://c5.patreon.com/external/logo/become_a_patron_button.png)](https://www.patreon.com/cw/shibisty)

If this project helps you, consider supporting its development on Patreon ❤️
