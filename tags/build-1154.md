X-Ray 1.0 build 1154 (xrCore 2002-08-28)

[![Patreon](https://c5.patreon.com/external/logo/become_a_patron_button.png)](https://www.patreon.com/cw/shibisty)

Part of the X-Ray renderer museum / часть музея рендеров X-Ray:
[blender-xray](https://github.com/shibisty/blender-xray) — the original X-Ray renderers inside Blender
(оригинальные рендеры X-Ray внутри Blender). Commit messages and tags written with
[claude-commit-changer](https://github.com/shibisty/claude-commit-changer).

## English

Summer 2002, three months after build 1096: collision moves to OPCODE, the renderer gets a real occlusion
system, per-object shadows and lighting, pixel shaders and an abstract render interface, and the game gets ODE
physics and its first drivable car.
**Segment:** build-1096 → 2002-08-28, **2 106 check-ins**: Oles 1 177, Dima 485, Alexmx 346, Slipch 98 (new,
physics, from 2002-08-14). 334 of the check-ins are VSS service pairs creating and deleting empty
`~sak*.tmp` files.
**Engine:** DirectX 8, the renderer is still part of `XR_3DA.exe`; new DLLs `xrCDB.dll` (collision) and
`ODE.dll` (physics) next to `xrGame.dll` and `xrCPU_Pipe.dll`.
**Binaries checked:** `XR_3DA.exe` and `xrCPU_Pipe.dll` linked 2002-08-28 15:11 UTC, `xrGame.dll` 21:52,
`xrCDB.dll` 08-23, `ODE.dll` 08-25; `engine.log` says *"XRay Engine" build 1154, Compilation date: Aug 28
2002*. The archive's scripts start `level1_game`, `level2_game` and `level1_car` with `-actor m_car`.

### Collision: xrCDB on OPCODE

- 2002-06-03..05: the RAPID OBB-tree library is replaced by a new **`xrCDB.dll`** built on Pierre Terdiman's
  **OPCODE** (AABB trees): `CDB::MODEL`, `CDB::COLLIDER` with ray, box and frustum queries and a result buffer;
  `xrXRC` wraps it with per-query timers. The engine, game, editors and later (June–August) xrLC, xrDO_Light and
  xrAI are ported; OPCODE 1.2 sources are vendored on 2002-08-02.

### Renderer (`xr_3da`)

- **Hierarchical occlusion map (HOM):** the software rasteriser from the test bed becomes `CHOM`: occluder
  triangles from `level.hom` are rasterised into an integer depth pyramid every frame and static visuals,
  detail slots and portals are tested against it; the old occluder system is removed.
- **Per-object shadows and lighting:** `CLightShadows`, renamed `CLightProjector` on 2002-08-08, renders shadow
  casters into slots of a 512×512 render target with blur passes (`rs_sh_blur`) and projects them onto
  receivers through the new `CBlender_Model`; `CLightTrack` keeps a per-object list of visible static lights
  (ray tests) and feeds up to 8 D3D lights and a smoothed ambient into each dynamic object.
- **Shaders:** the blender API becomes `CBlender_Compile`; shaders split into `ShaderElement`s for LOD 0, LOD 1
  and a lighting-only mode; render targets (`CRT`), vertex shaders (`CVS`) and, from 2002-08-07, **pixel
  shaders** (`CPS`, `data\shaders\*.ps`) become managed resources.
- **`CRender_interface`** (2002-07-08): the renderer is now used only through an abstract interface and a
  `Render` pointer, the groundwork for interchangeable renderers.
- Separate HUD pass with its own FOV, aspect ratio in the camera chain, pooled wallmarks, CPU skinning and memory
  copy/fill routines dispatched through `xrCPU_Pipe` (MMX/SSE/3DNow!), templated matrix and vector math.

### Game (`xrGame`)

- **ODE physics** (Slipch, 2002-08-14): `CPHWorld` stepped every frame, an ODE triangle-list collider against
  the level's CDB model, a ray geom, and `CPHJeep` with hinge-2 wheels; **`CCar`** (Niva) becomes drivable on
  2002-08-24/25 with steering, engine sound pitched by speed and its own camera.
- **Networking:** server/client split (`xrServer`, `xrClient`), server entities with spawn/update/state streams,
  ownership migration between clients, an event queue (`GE_OWNERSHIP_TAKE`, `GE_TRANSFER_AMMO`).
- **AI (Dima):** a large soldier state machine with patrol paths from the level, body states (stand, crouch,
  lie), aiming and miss model, a sound-hearing model (monsters are `soundListener`s), radio chatter; zombie, rat
  and crow reworked on the same layout.
- Weapons: pistols (`CWeaponCustomPistol`, PM, FORT) and binoculars with zoom; an anomaly "zone effect" (gray
  screen, FOV pulse, heartbeat and Geiger sounds); `CDummyObject` with animated models, particles and sounds;
  2D and 3D sounds merged into one `CSound`; a first game-material interface in xrLC.

### Tools

- Visual Studio .NET 7.0 project files appear next to VC6 ones (2002-08-05), plus Intel compiler options.
- New `Editors/` tree (Alexmx) with the Actor, Particle, Shader and Level editors and `LevelOptions`, OGF
  skeleton export, an image library, way points (patrol paths, jump points), a light-animation library.
- xrLC: edge tessellation phase, long-edge detection, translucent vertex lighting, `-oles` high-priority switch.

## Русский

Лето 2002 года, три месяца после билда 1096: коллизии переходят на OPCODE, рендер получает настоящую систему
отсечения невидимого, тени и освещение для отдельных объектов, пиксельные шейдеры и абстрактный интерфейс, а
игра получает физику ODE и первую машину, которой можно управлять.
**Сегмент:** build-1096 → 2002-08-28, **2 106 check-in'ов**: Oles 1 177, Dima 485, Alexmx 346, Slipch 98
(новый автор, физика, с 2002-08-14). 334 check-in'а — служебные пары VSS, создающие и удаляющие пустые
файлы `~sak*.tmp`.
**Движок:** DirectX 8, рендер всё ещё внутри `XR_3DA.exe`; новые DLL `xrCDB.dll` (коллизии) и `ODE.dll`
(физика) рядом с `xrGame.dll` и `xrCPU_Pipe.dll`.
**Сверено с бинарниками:** `XR_3DA.exe` и `xrCPU_Pipe.dll` слинкованы 2002-08-28 в 15:11 UTC, `xrGame.dll` в
21:52, `xrCDB.dll` 08-23, `ODE.dll` 08-25; `engine.log`: *"XRay Engine" build 1154, Compilation date: Aug 28
2002*. Скрипты в архиве запускают `level1_game`, `level2_game` и `level1_car` с `-actor m_car`.

### Коллизии: xrCDB на OPCODE

- 2002-06-03..05: библиотека RAPID (OBB-деревья) заменена новой **`xrCDB.dll`** на основе **OPCODE** Пьера
  Тердимана (AABB-деревья): `CDB::MODEL`, `CDB::COLLIDER` с запросами по лучу, боксу и фрустуму и буфером
  результатов; обёртка `xrXRC` с таймерами запросов. На неё переведены движок, игра, редакторы, а затем (июнь–
  август) xrLC, xrDO_Light и xrAI; 2002-08-02 в проект включены исходники OPCODE 1.2.

### Рендер (`xr_3da`)

- **Иерархическая карта окклюзии (HOM):** программный растеризатор из тестового стенда становится `CHOM`:
  треугольники-окклюдеры из `level.hom` каждый кадр растеризуются в целочисленную пирамиду глубины, по ней
  проверяются статические визуалы, слоты травы и порталы; старая система окклюдеров удалена.
- **Тени и освещение объектов:** `CLightShadows`, с 2002-08-08 `CLightProjector`, рисует отбрасывающие тень
  объекты в слоты render target 512×512 с проходами размытия (`rs_sh_blur`) и проецирует их на получателей
  через новый `CBlender_Model`; `CLightTrack` хранит для каждого объекта список видимых статических источников
  (проверка лучами) и передаёт динамическому объекту до 8 источников D3D и сглаженный ambient.
- **Шейдеры:** API блендеров становится `CBlender_Compile`; шейдер делится на `ShaderElement` для LOD 0, LOD 1
  и режима только освещения; render target'ы (`CRT`), вершинные шейдеры (`CVS`) и с 2002-08-07 **пиксельные
  шейдеры** (`CPS`, `data\shaders\*.ps`) становятся управляемыми ресурсами.
- **`CRender_interface`** (2002-07-08): рендер используется только через абстрактный интерфейс и указатель
  `Render` — основа будущих сменных рендеров.
- Отдельный проход HUD со своим FOV, соотношение сторон в цепочке камер, пул wallmarks, скиннинг и копирование
  памяти на CPU через диспетчер `xrCPU_Pipe` (MMX/SSE/3DNow!), шаблонная математика матриц и векторов.

### Игра (`xrGame`)

- **Физика ODE** (Slipch, 2002-08-14): `CPHWorld` с шагом каждый кадр, коллайдер ODE для списка треугольников
  уровня из CDB, луч как геометрия ODE и `CPHJeep` с колёсами на шарнирах hinge-2; **`CCar`** (Нива) становится
  управляемой 2002-08-24/25: руль, звук двигателя, зависящий от скорости, своя камера.
- **Сеть:** разделение на сервер и клиент (`xrServer`, `xrClient`), серверные сущности с потоками спауна,
  обновлений и состояния, передача владения объектом между клиентами, очередь событий (`GE_OWNERSHIP_TAKE`,
  `GE_TRANSFER_AMMO`).
- **AI (Dima):** большой конечный автомат солдата с патрульными путями из уровня, положениями тела (стоя,
  присев, лёжа), прицеливанием и моделью промахов, моделью слуха (монстры стали `soundListener`), переговорами
  по рации; зомби, крыса и ворона переделаны по той же схеме.
- Оружие: пистолеты (`CWeaponCustomPistol`, ПМ, ФОРТ) и бинокль с зумом; «эффект зоны» аномалии (серый экран,
  пульсация FOV, звуки сердцебиения и счётчика Гейгера); `CDummyObject` с анимированными моделями, частицами и
  звуками; 2D- и 3D-звук объединены в один `CSound`; первый интерфейс игровых материалов в xrLC.

### Инструменты

- Рядом с проектами VC6 появляются проекты Visual Studio .NET 7.0 (2002-08-05) и опции компилятора Intel.
- Новое дерево `Editors/` (Alexmx) с редакторами Actor, Particle, Shader, Level и `LevelOptions`, экспорт
  скелетных OGF, библиотека изображений, вейпоинты (патрульные пути, точки прыжков), библиотека анимаций света.
- xrLC: фаза тесселяции длинных рёбер, поиск длинных рёбер, освещение полупрозрачных вершин, ключ высокого
  приоритета `-oles`.

---

## Links / Ссылки

- [blender-xray](https://github.com/shibisty/blender-xray): X-Ray renderer museum in Blender / музей рендеров X-Ray в Blender
- [claude-commit-changer](https://github.com/shibisty/claude-commit-changer): the tool used to rewrite the commit messages / инструмент, которым переписаны сообщения коммитов
- [museum-notes](https://github.com/shibisty/xray-vss-archive/tree/museum-notes): method, build table, per-build texts / методика, таблица билдов, тексты билдов
- Source archive / исходный архив: [ixray-team/xray-vss-archive](https://github.com/ixray-team/xray-vss-archive)

[![Patreon](https://c5.patreon.com/external/logo/become_a_patron_button.png)](https://www.patreon.com/cw/shibisty)

If this project helps you, consider supporting its development on Patreon ❤️
