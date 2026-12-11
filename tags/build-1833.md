X-Ray 1.0 build 1833 (xrCore 2004-05-08)

[![Patreon](https://c5.patreon.com/external/logo/become_a_patron_button.png)](https://www.patreon.com/cw/shibisty)

Part of the X-Ray renderer museum / часть музея рендеров X-Ray:
[blender-xray](https://github.com/shibisty/blender-xray) — the original X-Ray renderers inside Blender
(оригинальные рендеры X-Ray внутри Blender). Commit messages and tags written with
[claude-commit-changer](https://github.com/shibisty/claude-commit-changer).

## English

Ten and a half weeks after build 1849, the longest segment of 2004: the run-up to E3 2004. Stalker AI moves to
GOAP (goal oriented action planning) and the planner is opened to Lua. The R2 deferred renderer gets occlusion
queries, bloom, tone mapping, distortion and an elevation-map pass. Multiplayer grows from deathmatch to team
deathmatch and Artefact Hunt, with a buy menu, skins and a separate `xrNetServer` DLL. The particle system is
rewritten, and the helicopter, mounted gun and RPG rocket appear.
**Segment:** build-1849 → 2004-05-08 18:40 UTC, **5150 check-ins**: Dima 995, Oles 682, Dandy 609, Jim 483,
Mad Max 440, Slipch 439, Alexmx 413, Yuriy 224, Vortex 197, Prof 142, Rainbow 121, Sidorovych 111, Koan 111,
Andy 97, Lestat 78, Dk 6, Zmey 1, Manowar 1.
**Engine:** DirectX 9, `xrCore.dll`, `xrRender_R1.dll`, `xrRender_R2.dll`, `xrSound.dll`, `xrCDB.dll`,
`xrParticles.dll`, `xrNetServer.dll`, `xrLUA.dll`, `xrXMLParser.dll`, with the Ogg Vorbis DLLs.
**Binaries checked:** the core DLLs (`xrCore`, `xrCDB`, `xrLUA`, `xrParticles`, `xrSound`) were linked on
2004-05-08 at 18:41 UTC, `XR_3DA.exe` at 18:42, `xrRender_R1` at 18:56 and `xrGame` at 19:24. The archive has no
`xrRender_R2.dll`. The original checkpoint (20:54 UTC) is after the link, so the tag was moved to the last
check-in before it: Koan's 18:40 change. Mad Max's 18:00 `grenade_remove_time` is in the binaries. Dima's 19:11
`sound_threshold` is not, even in the 19:24 `xrGame`, so the sources were taken at the core link.

### What appeared in this segment

- **GOAP and AI** (Dima): a planner with conditions, operators, A* and Dijkstra over a template graph engine,
  tested on random problems. Stalker weapon handling, then the whole stalker, move onto it, with motivations,
  cover search over a quadtree and new combat actions. Planners, actions and property evaluators are exported
  to Lua, and Lua object binders attach scripts to objects.
- **Lua** (Dima, Sidorovych): scripts get namespaces, `module()` dependencies, a call-stack tracker for errors
  and a script callback class. Scripted patrols, a trader and stalker tests are written in Lua, and the
  Stalker Script Manual grows.
- **R2 deferred renderer** (Oles): occlusion queries cull lights, lights get scissor rectangles and a
  shadow-map atlas, and indirect light is tried with photons. Bloom, HDR luminance with tone mapping,
  distortion, emissive surfaces and an elevation-map ("emap") pass are added. A material lookup texture gives
  Oren-Nayar, Blinn, Phong and metal responses.
- **R1 and shared rendering:** portal traversal uses scissor boxes, R1 gets a distortion pass, LOD billboards
  get sun lighting, and anisotropic filtering gets a console variable.
- **Particles** (Alexmx): a new particle library with an interface API, turbulence from Perlin noise and child
  effects in groups. It replaces the old library under the name `xrParticles`.
- **Multiplayer** (Mad Max, Vortex, Alexmx): team deathmatch and Artefact Hunt game types, a buy menu with
  addons, skin and team selection, team base zones and HUD messages. Networking moves into the new
  `xrNetServer` DLL, local traffic skips DirectPlay, and a `-dedicated` server mode skips rendering.
- **Weapons and objects** (Dandy, Slipch, Andy, Yuriy, Prof): a bullet manager with ballistics and tracers,
  `weapons.ltx` split into one file per weapon, zoom with HUD offsets and a HUD adjust mode, the mounted gun,
  the RPG rocket and a helicopter that patrols, hunts and fires rockets. Breakable objects, explosives and
  physics-based ragdoll tuning arrive.
- **Monsters** (Jim, Lestat, Koan): burer, controller and pseudo-giant classes. Telekinesis for the chimera and
  burer, gravi and tele attacks, the giant's earthquake steps and the pseudodog psi attack are added, along
  with many balance passes.
- **Game and tools:** actor sleep, a SecuROM copy-protection check (turned on for release builds), EAX sound
  environments, NPC profiles, PDA dialogs and the `xrEProps` editor library. Engine projects switch PDB
  paths. The last check-ins before the link are tagged "for E3".

## Русский

Десять с половиной недель после билда 1849 — самый длинный сегмент 2004 года, подготовка к E3 2004. ИИ
сталкеров переходит на GOAP (планирование действий по целям), а планировщик открыт для Lua. Отложенный рендер
R2 получает occlusion-запросы, bloom, тонмаппинг, искажения и проход карт высот. Мультиплеер вырастает из
deathmatch в командный deathmatch и Artefact Hunt, с меню покупки, скинами и отдельной DLL `xrNetServer`.
Система частиц переписана, появляются вертолёт, станковый пулемёт и ракета РПГ.
**Сегмент:** build-1849 → 2004-05-08 18:40 UTC, **5150 check-in'ов**: Dima 995, Oles 682, Dandy 609, Jim 483,
Mad Max 440, Slipch 439, Alexmx 413, Yuriy 224, Vortex 197, Prof 142, Rainbow 121, Sidorovych 111, Koan 111,
Andy 97, Lestat 78, Dk 6, Zmey 1, Manowar 1.
**Движок:** DirectX 9, `xrCore.dll`, `xrRender_R1.dll`, `xrRender_R2.dll`, `xrSound.dll`, `xrCDB.dll`,
`xrParticles.dll`, `xrNetServer.dll`, `xrLUA.dll`, `xrXMLParser.dll` и DLL Ogg Vorbis.
**Сверено с бинарниками:** DLL ядра (`xrCore`, `xrCDB`, `xrLUA`, `xrParticles`, `xrSound`) слинкованы
2004-05-08 в 18:41 UTC, `XR_3DA.exe` — в 18:42, `xrRender_R1` — в 18:56, `xrGame` — в 19:24. `xrRender_R2.dll`
в архиве нет. Исходная контрольная точка (20:54 UTC) позже сборки, поэтому тег перенесён на последний check-in
перед ней — правку Koan в 18:40. `grenade_remove_time` от Mad Max (18:00) в бинарниках есть, а
`sound_threshold` от Dima (19:11) нет даже в `xrGame` от 19:24: исходники взяты на момент линковки ядра.

### Что появилось в этом сегменте

- **GOAP и ИИ** (Dima): планировщик с условиями, операторами, A* и Дейкстрой на шаблонном движке графов,
  проверенный на случайных задачах. На него переходит сначала работа сталкера с оружием, потом весь сталкер:
  мотивации, поиск укрытий по quadtree, новые боевые действия. Планировщики, действия и вычислители свойств
  экспортированы в Lua, а биндеры объектов привязывают к объектам скрипты.
- **Lua** (Dima, Sidorovych): у скриптов появились пространства имён, зависимости `module()`, трассировка стека
  вызовов для ошибок и класс скриптовых колбэков. На Lua написаны патрули, торговец и тесты сталкеров, растёт
  Stalker Script Manual.
- **Отложенный рендер R2** (Oles): occlusion-запросы отсекают источники света, у света появились
  scissor-прямоугольники и атлас карт теней, опробован непрямой свет через фотоны. Добавлены bloom, HDR-яркость
  с тонмаппингом, искажения, светящиеся поверхности и проход карт высот («emap»). Текстура материалов даёт
  отклик Орена-Наяра, Блинна, Фонга и металла.
- **R1 и общий рендер:** обход порталов использует scissor-прямоугольники, R1 получил проход искажений,
  LOD-билборды освещаются солнцем, у анизотропной фильтрации появилась консольная переменная.
- **Частицы** (Alexmx): новая библиотека частиц с интерфейсным API, турбулентностью на шуме Перлина и дочерними
  эффектами в группах. Она заменила старую библиотеку под именем `xrParticles`.
- **Мультиплеер** (Mad Max, Vortex, Alexmx): режимы командный deathmatch и Artefact Hunt, меню покупки с
  аддонами, выбор скина и команды, зоны баз команд и сообщения на HUD. Сеть вынесена в новую DLL
  `xrNetServer`, локальный трафик идёт в обход DirectPlay, режим сервера `-dedicated` не рисует кадр.
- **Оружие и объекты** (Dandy, Slipch, Andy, Yuriy, Prof): менеджер пуль с баллистикой и трассерами,
  `weapons.ltx` разбит на файлы по одному на оружие, прицеливание со смещением HUD и режим подгонки HUD,
  станковый пулемёт, ракета РПГ и вертолёт, который патрулирует, охотится и пускает ракеты. Появились
  разрушаемые объекты, взрывчатка и настройка физики рэгдоллов.
- **Монстры** (Jim, Lestat, Koan): классы бюрера, контролёра и псевдогиганта. Добавлены телекинез у химеры и
  бюрера, гравитационные и телекинетические атаки, землетрясение от шагов гиганта и пси-атака псевдособаки,
  а также много проходов баланса.
- **Игра и инструменты:** сон актёра, проверка защиты от копирования SecuROM (включена в релизных сборках),
  звуковые окружения EAX, профили NPC, диалоги PDA и библиотека редактора `xrEProps`. Проекты движка меняют
  пути PDB. Последние правки перед сборкой помечены «for E3».

---

## Links / Ссылки

- [blender-xray](https://github.com/shibisty/blender-xray): X-Ray renderer museum in Blender / музей рендеров X-Ray в Blender
- [claude-commit-changer](https://github.com/shibisty/claude-commit-changer): the tool used to rewrite the commit messages / инструмент, которым переписаны сообщения коммитов
- [museum-notes](https://github.com/shibisty/xray-vss-archive/tree/museum-notes): method, build table, per-build texts / методика, таблица билдов, тексты билдов
- Source archive / исходный архив: [ixray-team/xray-vss-archive](https://github.com/ixray-team/xray-vss-archive)

[![Patreon](https://c5.patreon.com/external/logo/become_a_patron_button.png)](https://www.patreon.com/cw/shibisty)

If this project helps you, consider supporting its development on Patreon ❤️
