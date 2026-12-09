X-Ray 1.0 build 1114 (xrCore 2002-05-19)

[![Patreon](https://c5.patreon.com/external/logo/become_a_patron_button.png)](https://www.patreon.com/cw/shibisty)

Part of the X-Ray renderer museum / часть музея рендеров X-Ray:
[blender-xray](https://github.com/shibisty/blender-xray) — the original X-Ray renderers inside Blender
(оригинальные рендеры X-Ray внутри Blender). Commit messages and tags written with
[claude-commit-changer](https://github.com/shibisty/claude-commit-changer).

## English

Three and a half months of work after build 1098: the renderer gets a new shader system, the level compiler
gets per-light lightmaps and a hemisphere library, the game gets its first real monsters, a new weapon set and
a new network spawn protocol, and the editor splits into separate tools.
**Segment:** build-1098 → 2002-05-19, **2 530 check-ins**: Oles 1 835, Alexmx 561, Dima 134 (first appears
2002-03-25).
**Engine:** DirectX 8, the renderer is part of `XR_3DA.exe`, the game is `xrGame.dll`.
**Binaries checked:** `XR_3DA.exe` and `xrCPU_Pipe.dll` linked 2002-05-19 20:00 UTC, `xrGame.dll` 21:07 UTC;
the archive's `engine.log` says *"XRay Engine" build 1114, Compilation date: May 19 2002* (GeForce4 Ti 4200).
The demo scripts in the archive start the levels `escape_koanyvrot`, `lest`, `lest_zakat`.

### Renderer (`xr_3da`)

- **Shader "blenders"** (from 2002-02-20, prototyped in `TestBed/ShaderCompile`): a shader is described by a
  `CBlender` class with typed, versioned properties and compiled through `CBlender_Recorder` into passes. The
  old `CXRShader` is split into `SH_Constant`, `SH_Matrix`, `SH_Texture`; `CShaderManager` is rebuilt around
  D3D8 state blocks with reference-counted, de-duplicated resources; shaders load from `shaders.xr`
  (`shENGINE`). Blenders written in this segment: screen set/gray/blend, `LIGHT`, `complex2`, `LmBmmD`
  (lightmap·base·detail), `LaEmB`, `LmEbB` (environment mapping), `BmmD`, each with code paths for 2-stage
  (GeForce 1/2/MX) and 3-stage (Radeon, GeForce 3/4, Kyro) hardware. Shader names become paths
  (`effects\wallmark`, `hud\default`).
- **Render sorting:** static geometry is sorted by state block → textures → matrices → constants with
  screen-space-area ordering; new `WaveForm` animation functions for texture matrices and constants.
- **Post-processing:** `CRenderTarget` renders the scene into a texture and draws it back with blur, gray and
  gray-to-colour fade (`rs_antialias_tv`); the zoomed and free-look cameras use it to turn the screen gray.
- `CHWCaps` reports vertex/pixel capabilities, device reset (`vid_reset`) recreates all resources, lens flares
  (`CLensFlare`), occluder spheres, wallmark de-duplication, D24 depth buffers preferred,
  `-gpu_sw`/`-gpu_nopure` switches.

### Level compiler (`xrLC`, `xrAI`, `xrDO_Light`)

- Lightmaps: compression of uniform lightmaps to one pixel and RMS-based downscaling, edge lighting,
  `CLightmap` atlases saved as DXT5, then **one lightmap layer per procedural light**; atlas size raised from
  512 to 1024.
- The build is split into phases `xrPhase_*` (ResolveMaterials, UVmap, Subdivide, MergeLM, MergeGeometry),
  with a long fight for memory (`mem_Compact`, heap tuning, `HeapAlloc` for RAPID).
- Separate compiler shaders (`Shader_xrLC`, `shaders_xrlc.xr`) and a new level format version (XRCL 11),
  FreeImage 2 texture loading, an image resampler from *Graphics Gems*.
- New DLL `xrHemisphere`: hemisphere light directions (26/42/91/162) shared by the compilers.

### Game (`xrGame`)

- **Monsters by Dima:** the hen (`CAI_Hen`, 2002-04-05), rat, soldier, zombie and crow, with state machines,
  selectors and A* search over AI nodes (also a standalone `Dima/xr_ai` prototype). AI space moves from the
  engine into the game.
- **Weapons:** `CWeaponMagazined` and `CWeaponAutoRifle` base classes, ammo and reload, new AK-74, LR-300,
  HPSA; Groza is renamed FN2000; growing fire dispersion, timed muzzle flashes, shot marks and shells.
- **Network spawn protocol:** `M_SPAWN` packets with flags, server entities with state/update streams,
  respawn-point selection, events (`CCustomEvent`) with sphere/box shapes; the level editor exports events to
  the level spawn file.
- Rain (`CEffect_Rain`) with collision against a dynamic height map, then ray tests; sound distance culling,
  ray-traced occlusion and Doppler; level ambient sounds; a first test of the external rigid-body physics
  library (`bkbase`/`bkphysix`, `CTestPhysics`).

### Tools (Alexmx)

- The single editor becomes several C++Builder 5 projects: **LevelEditor, ShaderEditor (2002-02-26),
  ParticleEditor (2002-04-11), ActorEditor (2002-04-29)** and `LevelOptions`, sharing `Editor/Engine` copies of
  the engine code; file locking for team work, property grids, texture thumbnails (THM), a 3ds Max object
  exporter.

## Русский

Три с половиной месяца работы после билда 1098: в рендере новая система шейдеров, в компиляторе уровней
лайтмапы по источникам света и библиотека полусферы, в игре первые настоящие монстры, новый набор оружия и
новый сетевой протокол спауна, а редактор разделился на отдельные инструменты.
**Сегмент:** build-1098 → 2002-05-19, **2 530 check-in'ов**: Oles 1 835, Alexmx 561, Dima 134 (впервые
появляется 2002-03-25).
**Движок:** DirectX 8, рендер внутри `XR_3DA.exe`, игра в `xrGame.dll`.
**Сверено с бинарниками:** `XR_3DA.exe` и `xrCPU_Pipe.dll` слинкованы 2002-05-19 в 20:00 UTC, `xrGame.dll` в
21:07 UTC; `engine.log` в архиве: *"XRay Engine" build 1114, Compilation date: May 19 2002* (GeForce4 Ti
4200). Скрипты демо в архиве запускают уровни `escape_koanyvrot`, `lest`, `lest_zakat`.

### Рендер (`xr_3da`)

- **Шейдерные «блендеры»** (с 2002-02-20, прототип в `TestBed/ShaderCompile`): шейдер описывается классом
  `CBlender` с типизированными версионными свойствами и компилируется через `CBlender_Recorder` в проходы.
  Старый `CXRShader` разделён на `SH_Constant`, `SH_Matrix`, `SH_Texture`; `CShaderManager` перестроен на
  state block'ах D3D8 с подсчётом ссылок и устранением дубликатов; шейдеры читаются из `shaders.xr`
  (`shENGINE`). Блендеры этого сегмента: screen set/gray/blend, `LIGHT`, `complex2`, `LmBmmD`
  (лайтмап·база·детейл), `LaEmB`, `LmEbB` (environment mapping), `BmmD`, каждый с вариантами для 2 стадий
  (GeForce 1/2/MX) и 3 стадий (Radeon, GeForce 3/4, Kyro). Имена шейдеров становятся путями
  (`effects\wallmark`, `hud\default`).
- **Сортировка:** статическая геометрия сортируется по state block → текстуры → матрицы → константы с учётом
  экранной площади; новые функции анимации `WaveForm` для текстурных матриц и констант.
- **Постобработка:** `CRenderTarget` рисует сцену в текстуру и выводит её с размытием, обесцвечиванием и
  переходом из серого в цвет (`rs_antialias_tv`); прицел и свободная камера делают экран серым.
- `CHWCaps` описывает возможности вершинного и пиксельного конвейера, сброс устройства (`vid_reset`)
  пересоздаёт все ресурсы, блики объектива (`CLensFlare`), сферы окклюдеров, устранение дублей wallmarks,
  предпочтение буферов глубины D24, ключи `-gpu_sw`/`-gpu_nopure`.

### Компилятор уровней (`xrLC`, `xrAI`, `xrDO_Light`)

- Лайтмапы: сжатие однородных лайтмапов до одного пикселя и уменьшение по RMS, освещение рёбер, атласы
  `CLightmap` в DXT5, затем **отдельный слой лайтмапа для каждого процедурного источника**; размер атласа
  увеличен с 512 до 1024.
- Сборка разбита на фазы `xrPhase_*` (ResolveMaterials, UVmap, Subdivide, MergeLM, MergeGeometry), долгая
  борьба за память (`mem_Compact`, настройка кучи, `HeapAlloc` для RAPID).
- Отдельные шейдеры компилятора (`Shader_xrLC`, `shaders_xrlc.xr`), новая версия формата уровня (XRCL 11),
  загрузка текстур через FreeImage 2, ресэмплер изображений из *Graphics Gems*.
- Новая DLL `xrHemisphere`: направления света полусферы (26/42/91/162), общие для компиляторов.

### Игра (`xrGame`)

- **Монстры от Dima:** курица (`CAI_Hen`, 2002-04-05), крыса, солдат, зомби и ворона, с конечными автоматами,
  селекторами и поиском A* по AI-нодам (и отдельный прототип `Dima/xr_ai`). AI-пространство переезжает из
  движка в игру.
- **Оружие:** базовые классы `CWeaponMagazined` и `CWeaponAutoRifle`, патроны и перезарядка, новые АК-74,
  LR-300, HPSA; Groza переименована в FN2000; нарастающий разброс, вспышки выстрела по времени, следы
  попаданий и гильзы.
- **Сетевой протокол спауна:** пакеты `M_SPAWN` с флагами, серверные сущности с потоками состояния и
  обновлений, выбор точки респауна, события (`CCustomEvent`) с формами из сфер и боксов; редактор уровней
  выгружает события в spawn-файл уровня.
- Дождь (`CEffect_Rain`) со столкновениями о динамическую карту высот, затем через лучи; отсечение звука по
  расстоянию, окклюзия звука лучами и эффект Доплера; фоновые звуки уровня; первая проба внешней библиотеки
  физики твёрдых тел (`bkbase`/`bkphysix`, `CTestPhysics`).

### Инструменты (Alexmx)

- Единый редактор превращается в несколько проектов C++Builder 5: **LevelEditor, ShaderEditor (2002-02-26),
  ParticleEditor (2002-04-11), ActorEditor (2002-04-29)** и `LevelOptions`, использующих копии кода движка
  в `Editor/Engine`; блокировка файлов для командной работы, сетки свойств, миниатюры текстур (THM),
  экспортёр объектов для 3ds Max.

---

## Links / Ссылки

- [blender-xray](https://github.com/shibisty/blender-xray): X-Ray renderer museum in Blender / музей рендеров X-Ray в Blender
- [claude-commit-changer](https://github.com/shibisty/claude-commit-changer): the tool used to rewrite the commit messages / инструмент, которым переписаны сообщения коммитов
- [museum-notes](https://github.com/shibisty/xray-vss-archive/tree/museum-notes): method, build table, per-build texts / методика, таблица билдов, тексты билдов
- Source archive / исходный архив: [ixray-team/xray-vss-archive](https://github.com/ixray-team/xray-vss-archive)

[![Patreon](https://c5.patreon.com/external/logo/become_a_patron_button.png)](https://www.patreon.com/cw/shibisty)

If this project helps you, consider supporting its development on Patreon ❤️
