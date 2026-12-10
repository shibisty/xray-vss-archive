X-Ray 1.0 build 1475 (xrCore 2003-07-15)

[![Patreon](https://c5.patreon.com/external/logo/become_a_patron_button.png)](https://www.patreon.com/cw/shibisty)

Part of the X-Ray renderer museum / часть музея рендеров X-Ray:
[blender-xray](https://github.com/shibisty/blender-xray) — the original X-Ray renderers inside Blender
(оригинальные рендеры X-Ray внутри Blender). Commit messages and tags written with
[claude-commit-changer](https://github.com/shibisty/claude-commit-changer).

## English

The last build with a 14xx number, two months after build 1472: the game layer grows fastest — A-Life with
organisations, research, traders, artefacts and surges, the first mutant ("biting" monsters such as the flesh),
trading and a new window-based UI with inventory; the engine gets an octree spatial database, its own STL
allocator wrappers, and object, level and particle code is reorganised.
**Segment:** build-1472 → 2003-07-15 05:54 UTC, **1 879 check-ins**: Oles 465, Dima 442, Jim 374 (new), Slipch
216, Alexmx 165, Reutsky 89, Koan 67, Dandy 43 (new), Karma 16, Andrew 2.
**Engine:** DirectX 9, `xrCore.dll`, `xrRender_R1.dll` and `xrRender_R2.dll`, `xrSound.dll`, `xrCDB.dll`,
`ParticleDLL.dll`.
**Binaries checked:** `xrCore.dll`, `xrCDB.dll` and `xrSound.dll` linked 2003-07-15 07:16 UTC (`__DATE__`
"Jul 15 2003"), `XR_3DA.exe` 07:18, `xrGame.dll` 07:20, `xrRender_R1.dll` 07:21. They contain the strings of the
05:54 check-in but not those of 07:49 and 07:52, so the tag is moved from 13:54 (the original table) to 05:54. The
archive ships an **older `xrRender_R2.dll` linked on 11 July**, so R2 in this build predates the tag (R2 sources
changed on 14 July).

### Engine

- **Spatial database** `ISpatial_DB` (2003-06-05…): an octree of renderable, collidable and light objects with
  ray, box and frustum queries; renderers and collision query it, and the old ellipsoid sliding collision is
  removed.
- `xr_vector`/`xr_map`/… wrappers over an engine allocator throughout the code, the file system becomes a pointer
  owned by xrCore, 64-bit-clean event parameters, warning level 4, Visual Studio .NET 2003 projects.
- Level code split into `IGame_Level` and `IGame_Persistant`; collision geometry moves to its own `level.cform`;
  DX7-style FVF buffers are no longer loaded.
- R2: an edge-detecting anti-aliasing pass (`r2_aa`); R1 static lights become spatial objects; shader and geometry
  handles become reference-counted (`ref_shader`, `ref_geom`); portal traversal groundwork.
- New particle effect format (`CPEDef`) in the editors; a new `xrXMLParser` DLL project.

### Game (`xrGame`)

- **A-Life** (Dima): server objects renamed `CSE_ALife*`, organisations and research discoveries from
  `System.ltx`, traders with artefact orders, anomalous zones spawning weighted artefacts, surges scheduled a game
  week apart, spawn groups, spawn format versions up to 30.
- **Mutants** (Serge Zhem, then Jim): the `CAI_Biting` family (flesh) with its own animation, memory and state
  machine (rest, attack, eat, hide, detour), the chimera entity; crows and stalkers move on ODE character physics.
- **Items and trade:** the first artefact (`af_magnet`) with hover and detector response, a trader NPC, money and
  ranks, item prices and selling; knife, grenade launcher on assault rifles; car physics and ragdolls built from
  the skeleton (Slipch).
- **UI** (Dandy): a new window system (`CUIWindow`, buttons, check and radio buttons, scroll bars, drag-and-drop
  lists, message boxes) and the inventory window with a cell grid and belt.
- A draft of an AI script language (`scripting.cpp`, 2003-06-18); F7 / `reload` restarts the current level.

## Русский

Последний билд с номером 14xx, через два месяца после билда 1472: быстрее всего растёт игровой слой — A-Life с
организациями, исследованиями, торговцами, артефактами и выбросами, первые мутанты («кусающие» монстры вроде
плоти), торговля и новый оконный интерфейс с инвентарём; движок получает октодерево пространственной базы,
собственные обёртки STL с аллокатором, перестраивается код объектов, уровня и частиц.
**Сегмент:** build-1472 → 2003-07-15 05:54 UTC, **1 879 check-in'ов**: Oles 465, Dima 442, Jim 374 (новый
автор), Slipch 216, Alexmx 165, Reutsky 89, Koan 67, Dandy 43 (новый автор), Karma 16, Andrew 2.
**Движок:** DirectX 9, `xrCore.dll`, `xrRender_R1.dll` и `xrRender_R2.dll`, `xrSound.dll`, `xrCDB.dll`,
`ParticleDLL.dll`.
**Сверено с бинарниками:** `xrCore.dll`, `xrCDB.dll` и `xrSound.dll` слинкованы 2003-07-15 в 07:16 UTC
(`__DATE__` "Jul 15 2003"), `XR_3DA.exe` в 07:18, `xrGame.dll` в 07:20, `xrRender_R1.dll` в 07:21. В них есть
строки check-in'а 05:54, но нет строк из 07:49 и 07:52, поэтому тег перенесён с 13:54 (исходная таблица) на 05:54.
В архиве лежит **более старая `xrRender_R2.dll`, слинкованная 11 июля**, так что R2 в этом билде старше тега
(исходники R2 менялись 14 июля).

### Движок

- **Пространственная база** `ISpatial_DB` (с 2003-06-05): октодерево отрисовываемых, коллизионных объектов и
  источников света с запросами по лучу, боксу и фрустуму; к ней обращаются рендеры и коллизии, старая коллизия
  со скольжением эллипсоида удалена.
- Обёртки `xr_vector`/`xr_map` и др. над аллокатором движка по всему коду, файловая система становится
  указателем во владении xrCore, параметры событий пригодны для 64 бит, уровень предупреждений 4, проекты Visual
  Studio .NET 2003.
- Код уровня разделён на `IGame_Level` и `IGame_Persistant`; коллизионная геометрия переезжает в отдельный
  `level.cform`; буферы в стиле FVF DX7 больше не загружаются.
- R2: проход сглаживания по найденным краям (`r2_aa`); статические источники R1 становятся пространственными
  объектами; дескрипторы шейдеров и геометрии со счётчиком ссылок (`ref_shader`, `ref_geom`); заготовка обхода
  порталов.
- Новый формат эффектов частиц (`CPEDef`) в редакторах; новый DLL-проект `xrXMLParser`.

### Игра (`xrGame`)

- **A-Life** (Dima): серверные объекты переименованы в `CSE_ALife*`, организации и исследования из `System.ltx`,
  торговцы с заказами на артефакты, аномальные зоны порождают артефакты по весам, выбросы раз в игровую неделю,
  группы спауна, версии формата спауна до 30.
- **Мутанты** (Serge Zhem, затем Jim): семейство `CAI_Biting` (плоть) со своими анимациями, памятью и
  автоматом состояний (отдых, атака, еда, укрытие, обход), сущность химеры; вороны и сталкеры двигаются через
  физику персонажа ODE.
- **Предметы и торговля:** первый артефакт (`af_magnet`) с парением и реакцией детектора, NPC-торговец, деньги и
  ранги, цены предметов и продажа; нож, подствольный гранатомёт; физика машины и рэгдоллы, собираемые по скелету
  (Slipch).
- **Интерфейс** (Dandy): новая оконная система (`CUIWindow`, кнопки, флажки и переключатели, полосы прокрутки,
  списки с перетаскиванием, окна сообщений) и окно инвентаря с сеткой ячеек и поясом.
- Черновик скриптового языка AI (`scripting.cpp`, 2003-06-18); F7 / `reload` перезапускает текущий уровень.

---

## Links / Ссылки

- [blender-xray](https://github.com/shibisty/blender-xray): X-Ray renderer museum in Blender / музей рендеров X-Ray в Blender
- [claude-commit-changer](https://github.com/shibisty/claude-commit-changer): the tool used to rewrite the commit messages / инструмент, которым переписаны сообщения коммитов
- [museum-notes](https://github.com/shibisty/xray-vss-archive/tree/museum-notes): method, build table, per-build texts / методика, таблица билдов, тексты билдов
- Source archive / исходный архив: [ixray-team/xray-vss-archive](https://github.com/ixray-team/xray-vss-archive)

[![Patreon](https://c5.patreon.com/external/logo/become_a_patron_button.png)](https://www.patreon.com/cw/shibisty)

If this project helps you, consider supporting its development on Patreon ❤️
