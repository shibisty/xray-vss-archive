X-Ray 1.0 build 1230 (xrCore 2002-11-12)

[![Patreon](https://c5.patreon.com/external/logo/become_a_patron_button.png)](https://www.patreon.com/cw/shibisty)

Part of the X-Ray renderer museum / часть музея рендеров X-Ray:
[blender-xray](https://github.com/shibisty/blender-xray) — the original X-Ray renderers inside Blender
(оригинальные рендеры X-Ray внутри Blender). Commit messages and tags written with
[claude-commit-changer](https://github.com/shibisty/claude-commit-changer).

## English

Autumn 2002, two and a half months after build 1154: the networking turns into real multiplayer with game
modes, respawn, a buy menu and save/load through the server; the renderer gets shared vertex streams, LOD
impostors, detail texturing, supersampling and vertex-shader grass; the soldier and rat AI get data-driven
decision functions.
**Segment:** build-1154 → 2002-11-12, **1 800 check-ins**: Oles 1 089, Alexmx 315, Dima 307, Slipch 89.
358 of them are VSS service pairs creating and deleting empty `~sak*.tmp` files.
**Engine:** DirectX 8, the renderer is part of `XR_3DA.exe`; `xrCDB.dll` and `ODE.dll` next to `xrGame.dll`.
**Binaries checked:** `XR_3DA.exe` linked 2002-11-12 17:55 UTC (`__DATE__` "Nov 12 2002"), `xrCPU_Pipe.dll`
17:13, `xrGame.dll` 18:14, `xrCDB.dll` 2002-10-23; `engine.log` says *"XRay Engine" build 1230*. The last
check-in of the day (17:28) precedes the link times.

### Renderer (`xr_3da`)

- **Shared streams:** the per-effect vertex streams are replaced by one shared dynamic vertex buffer
  (`Device.Streams.Vertex`) and vertex-shader handles (`CVS`, also generated from FVF codes); a shared quad
  index buffer; draw-call statistics counted inside `CDraw`. Levels and OGF models share index buffers
  (`OGF_ICONTAINER`, `fsL_IBUFFERS`).
- **LOD impostors:** the level compiler builds 8-sided billboards for distant objects (`OGF_LODDEF`,
  `xrFlex2LOD.cpp`) and the renderer batches and cross-fades them (`FLOD`, `FStaticRender_LODs.cpp`); editors
  render LOD textures from the best view.
- **Detail texturing** of the level (`$user$detail`, detail texture name and scale in the texture params) and
  a distance switch between LOD 0 and LOD 1 shaders; cube maps and an environment-map blender (`LmEbB`).
- **Grass:** wind on the CPU and then in the vertex shader (`hw_VS_wave`, `rs_detail_w_*`), still and waving
  lists, a scrolling slot cache and a much larger radius.
- **Supersampling** (`psSupersample`, up to 2× target size), gamma/brightness/contrast commands, compressed
  lightmaps (`rs_compress_lmaps`), screen-size-independent detail thresholds, NvTriStrip vertex-cache ordering,
  `CGameFont` with per-character widths, levels without portals.

### Network and game (`xrGame`)

- **Multiplayer:** game types (single, deathmatch, CTF, assault) with frag and time limits sent to clients,
  server-side respawn with "phantom" entities, a player list with frags, a buy menu (pistols PM and FORT,
  AK-74, LR-300, FN-2000) read from `cs.ltx`, weapon drop and pick-up through ownership events, hit and death
  events broadcast by the server, float health and armour, id allocation and deferred destruction of objects.
- **Save and load** (F6/F9) through the server: every entity writes its spawn and update packets into the
  save file.
- **Engine-level "feel" interfaces** `Feel::Touch`, `Feel::Vision`, `Feel::Sound` shared by actor and monsters.
- **AI (Dima):** a hierarchical soldier fight state machine, searching suspicious nodes for a lost enemy,
  patrol paths owned by the level, data-driven evaluation functions (`CPatternFunction`: health, armour,
  morale, weapon effectiveness, attack and defend success) driving rat decisions, rat morale, hearing and
  retreat; the hen is removed.
- **Physics (Slipch):** ODE physics shells for weapons and dummy objects, cylinder wheels and custom colliders
  for the jeep, auto-disabling of resting bodies; the first `PhysicsShell` interface.
- Scheduler with Windows fibers and CPU-time budgets, the SeeR scripting VM removed, two-weight skinning in
  `xrCPU_Pipe`, a mailslot "remote control" for engine and editors.

### Tools

- xrLC: memory pools and heap tuning for big levels, threaded lighting with a task pool ("LevelBuilder v4.1"),
  light controllers and dynamic light layers, chunked build project from the editor, abort on degenerate faces.
- Game data moves from `game\data` to `gamedata\`; `xrCompress` aliases duplicate files.
- Editors: spawn points carry server entities, groups, light animations, LightWave export, detail object
  generation, a reworked property inspector.

## Русский

Осень 2002 года, через два с половиной месяца после билда 1154: сеть превращается в настоящий мультиплеер с
режимами игры, респауном, меню покупки и сохранением через сервер; рендер получает общие вершинные потоки,
LOD-импостеры, детальное текстурирование, суперсэмплинг и траву на вершинных шейдерах; AI солдата и крысы
получает функции оценки, заданные данными.
**Сегмент:** build-1154 → 2002-11-12, **1 800 check-in'ов**: Oles 1 089, Alexmx 315, Dima 307, Slipch 89.
358 из них — служебные пары VSS, создающие и удаляющие пустые файлы `~sak*.tmp`.
**Движок:** DirectX 8, рендер внутри `XR_3DA.exe`; `xrCDB.dll` и `ODE.dll` рядом с `xrGame.dll`.
**Сверено с бинарниками:** `XR_3DA.exe` слинкован 2002-11-12 в 17:55 UTC (`__DATE__` "Nov 12 2002"),
`xrCPU_Pipe.dll` в 17:13, `xrGame.dll` в 18:14, `xrCDB.dll` 2002-10-23; `engine.log`: *"XRay Engine" build
1230*. Последний check-in дня (17:28) раньше времени линковки.

### Рендер (`xr_3da`)

- **Общие потоки:** вершинные потоки отдельных эффектов заменены одним общим динамическим вершинным буфером
  (`Device.Streams.Vertex`) и дескрипторами вершинных шейдеров (`CVS`, в том числе из кодов FVF); общий
  индексный буфер для квадов; статистика вызовов отрисовки считается внутри `CDraw`. Уровни и модели OGF
  используют общие индексные буферы (`OGF_ICONTAINER`, `fsL_IBUFFERS`).
- **LOD-импостеры:** компилятор уровней строит 8-гранные билборды для дальних объектов (`OGF_LODDEF`,
  `xrFlex2LOD.cpp`), рендер рисует их пакетами с плавным переходом (`FLOD`, `FStaticRender_LODs.cpp`);
  редакторы рисуют LOD-текстуры с лучшего ракурса.
- **Детальное текстурирование** уровня (`$user$detail`, имя и масштаб детальной текстуры в параметрах
  текстуры) и переключение шейдеров LOD 0/LOD 1 по расстоянию; кубические карты и блендер environment map
  (`LmEbB`).
- **Трава:** ветер сначала на CPU, затем в вершинном шейдере (`hw_VS_wave`, `rs_detail_w_*`), списки
  неподвижных и качающихся объектов, скользящий кэш слотов и намного больший радиус.
- **Суперсэмплинг** (`psSupersample`, до 2× размера), команды гаммы, яркости и контраста, сжатые лайтмапы
  (`rs_compress_lmaps`), пороги отсечения, не зависящие от разрешения, упорядочивание NvTriStrip под кэш
  вершин, `CGameFont` с шириной каждого символа, уровни без порталов.

### Сеть и игра (`xrGame`)

- **Мультиплеер:** типы игры (одиночная, deathmatch, CTF, assault) с лимитами фрагов и времени, рассылаемыми
  клиентам, респаун на стороне сервера через сущности-«фантомы», список игроков с фрагами, меню покупки
  (пистолеты ПМ и ФОРТ, АК-74, LR-300, FN-2000) из `cs.ltx`, выбрасывание и подбор оружия через события
  владения, рассылка сервером событий попадания и смерти, здоровье и броня в float, выдача ID и отложенное
  удаление объектов.
- **Сохранение и загрузка** (F6/F9) через сервер: каждая сущность пишет в сохранение свои пакеты спауна и
  обновления.
- **Интерфейсы восприятия** уровня движка `Feel::Touch`, `Feel::Vision`, `Feel::Sound`, общие для актёра и
  монстров.
- **AI (Dima):** иерархический автомат боя солдата, поиск подозрительных нод при потере врага, патрульные пути
  у уровня, функции оценки из данных (`CPatternFunction`: здоровье, броня, мораль, эффективность оружия,
  вероятность успеха атаки и обороны), по которым принимает решения крыса, её мораль, слух и отступление;
  курица удалена.
- **Физика (Slipch):** физические оболочки ODE для оружия и dummy-объектов, цилиндрические колёса и свои
  коллайдеры для джипа, автоотключение покоящихся тел; первый интерфейс `PhysicsShell`.
- Планировщик на волокнах (fibers) Windows с бюджетом времени CPU, удалена скриптовая VM SeeR, скиннинг с
  двумя весами в `xrCPU_Pipe`, «удалённое управление» движком и редакторами через mailslot.

### Инструменты

- xrLC: пулы памяти и настройка кучи для больших уровней, многопоточное освещение с пулом задач
  («LevelBuilder v4.1»), контроллеры света и слои динамического света, проект сборки из редактора по чанкам,
  остановка на вырожденных гранях.
- Игровые данные переезжают из `game\data` в `gamedata\`; `xrCompress` хранит одинаковые файлы один раз.
- Редакторы: точки спауна хранят серверные сущности, группы, анимации света, экспорт в LightWave, генерация
  детальных объектов, переработанный инспектор свойств.

---

## Links / Ссылки

- [blender-xray](https://github.com/shibisty/blender-xray): X-Ray renderer museum in Blender / музей рендеров X-Ray в Blender
- [claude-commit-changer](https://github.com/shibisty/claude-commit-changer): the tool used to rewrite the commit messages / инструмент, которым переписаны сообщения коммитов
- [museum-notes](https://github.com/shibisty/xray-vss-archive/tree/museum-notes): method, build table, per-build texts / методика, таблица билдов, тексты билдов
- Source archive / исходный архив: [ixray-team/xray-vss-archive](https://github.com/ixray-team/xray-vss-archive)

[![Patreon](https://c5.patreon.com/external/logo/become_a_patron_button.png)](https://www.patreon.com/cw/shibisty)

If this project helps you, consider supporting its development on Patreon ❤️
