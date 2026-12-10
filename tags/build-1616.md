X-Ray 1.0 build 1616 (xrCore 2003-12-03)

[![Patreon](https://c5.patreon.com/external/logo/become_a_patron_button.png)](https://www.patreon.com/cw/shibisty)

Part of the X-Ray renderer museum / часть музея рендеров X-Ray:
[blender-xray](https://github.com/shibisty/blender-xray) — the original X-Ray renderers inside Blender
(оригинальные рендеры X-Ray внутри Blender). Commit messages and tags written with
[claude-commit-changer](https://github.com/shibisty/claude-commit-changer).

## English

Six days after build 1610. The collision database switches to indexed triangles, and Oles starts a 64-bit (AMD64)
port of the core. R2 drops its own scene graph for the shared one, and shaders lose their `r1_`/`r2_` prefixes.
Dima splits the AI movement manager into template path managers and adds patrol paths. Weapons get scopes with
zoom.
**Segment:** build-1610 → 2003-12-03 20:27 UTC, **599 check-ins**: Dima 234, Oles 171, Dandy 54, Slipch 43,
Mad Max 35, Alexmx 28, Jim 21, Sidorovich 9, Rainbow 4.
**Engine:** DirectX 9, `xrCore.dll`, `xrRender_R1.dll`, `xrSound.dll`, `xrCDB.dll`, `ParticleDLL.dll`,
`xrCPU_Pipe.dll`, `xrLUA.dll`, `xrXMLParser.dll`, with the Ogg Vorbis DLLs (`ogg`, `vorbis`, `vorbisfile`).
**Binaries checked:** the core DLLs (`xrCore`, `xrCDB`, `xrSound`, `ParticleDLL`, `xrXMLParser`) were linked on
2003-12-03 at 21:17–21:18 UTC. `xrCore.dll` has the `__DATE__` "Dec 3 2003", which is build 1616. The original
checkpoint (20:27 UTC) is the last check-in before that link; nothing more was checked in until the next morning,
so the tag stays where it was. `XR_3DA.exe`, `xrRender_R1.dll` and `xrCPU_Pipe.dll` were relinked on 12-04 at
09:08, `xrLUA.dll` at 13:28 and `xrGame.dll` at 15:12. There is no R2 DLL in the archive.

### What appeared in this segment

- **Collision and 64-bit:** `CDB::TRI` stores `u32` vertex indices instead of pointers. Colliders, physics, sound
  occlusion, wallmarks, lights and the compilers read vertices from the model's array. The Opcode tree nodes in
  xrCDB use `uintptr_t`. Oles adds `_M_AMD64` branches to the core (math, CPUID, debug break), and some projects
  stop forcing the x86 linker target. The FPU precision helpers get real bodies through `_control87`.
- **Renderer:** R2 uses the shared `r_dsgraph` code, loads level shaders, and picks its HLSL folder by GPU family
  (`xr2_nv3x` / `xr2_r3xx`; R1 uses `xr1`). Shader names lose their `r1_`/`r2_` prefixes. The sun becomes
  environment-driven, and `CLightTrack` traces sun visibility. xrLC saves R2 geometry in a packed 32-byte vertex.
- **AI** (Dima): the movement manager is split into enemy, game, level, patrol and physics parts. New template
  path managers and location selectors, a `CGraphEngine` A* wrapper, and a `CPatrolPathManager` that the stalker
  and Lua scripts use. `CLevelGraph` gets a nearest-vertex fallback and a grid of valid cells. `getAI()` became
  `ai()`.
- **Weapons and inventory** (Dandy): addon bones are shown on the weapon model, and each weapon has its own HUD
  animation keys (with grenade-launcher variants). Scopes get zoom (`scope_zoom_factor`) and an overlay texture.
  The inventory window remembers the active slot.
- **Network** (Mad Max): the server detects local clients through DirectPlay and merges pending client packets.
  A new `M_CL_INPUT` message sends the actor's input.
- **Monsters and scripts:** a squad-task state for monsters. The first Lua class (`Guardian`) appears in the
  military scripts. Five Russian UI fonts were added.
- **Clean-up:** Dima made several style sweeps over xrGame (pre-increment, constant-first comparisons, forward
  slashes, unused-parameter warnings). Shared sources are still copied into the editors and xrAI by hand.

## Русский

Через шесть дней после билда 1610. База коллизий переходит на треугольники с индексами вершин, а Oles начинает
перенос ядра на 64 бита (AMD64). R2 отказывается от собственного графа сцены в пользу общего, а имена шейдеров
теряют префиксы `r1_`/`r2_`. Dima разбивает менеджер движения ИИ на шаблонные менеджеры путей и добавляет
патрульные пути. У оружия появляются прицелы с увеличением.
**Сегмент:** build-1610 → 2003-12-03 20:27 UTC, **599 check-in'ов**: Dima 234, Oles 171, Dandy 54, Slipch 43,
Mad Max 35, Alexmx 28, Jim 21, Sidorovich 9, Rainbow 4.
**Движок:** DirectX 9, `xrCore.dll`, `xrRender_R1.dll`, `xrSound.dll`, `xrCDB.dll`, `ParticleDLL.dll`,
`xrCPU_Pipe.dll`, `xrLUA.dll`, `xrXMLParser.dll` и DLL Ogg Vorbis (`ogg`, `vorbis`, `vorbisfile`).
**Сверено с бинарниками:** базовые DLL (`xrCore`, `xrCDB`, `xrSound`, `ParticleDLL`, `xrXMLParser`) слинкованы
2003-12-03 в 21:17–21:18 UTC. `__DATE__` в `xrCore.dll` — "Dec 3 2003", то есть билд 1616. Исходная контрольная
точка (20:27 UTC) — последний check-in перед этой линковкой; до утра следующего дня ничего больше не
коммитилось, поэтому тег остаётся на месте. `XR_3DA.exe`, `xrRender_R1.dll` и `xrCPU_Pipe.dll` пересобраны 04.12
в 09:08, `xrLUA.dll` — в 13:28, `xrGame.dll` — в 15:12. DLL R2 в архиве нет.

### Что появилось в этом сегменте

- **Коллизии и 64 бита:** `CDB::TRI` хранит индексы вершин `u32` вместо указателей. Коллайдеры, физика,
  окклюзия звука, следы попаданий, свет и компиляторы читают вершины из массива модели. Узлы дерева Opcode в
  xrCDB используют `uintptr_t`. Oles добавляет в ядро ветки `_M_AMD64` (математика, CPUID, остановка отладчика),
  часть проектов больше не задаёт целевую платформу x86 для линкера. Функции точности FPU получили настоящую
  реализацию через `_control87`.
- **Рендер:** R2 использует общий код `r_dsgraph`, загружает шейдеры уровня и выбирает папку HLSL по семейству
  GPU (`xr2_nv3x` / `xr2_r3xx`; у R1 — `xr1`). Имена шейдеров теряют префиксы `r1_`/`r2_`. Солнце теперь задаётся
  окружением, а `CLightTrack` проверяет его видимость лучом. xrLC сохраняет геометрию R2 в упакованной 32-байтной
  вершине.
- **ИИ** (Dima): менеджер движения разделён на части для врага, игрового графа, уровня, патруля и физики.
  Новые шаблонные менеджеры путей и выбора позиций, обёртка A* `CGraphEngine` и `CPatrolPathManager`, которым
  пользуются сталкер и скрипты Lua. `CLevelGraph` ищет ближайшую вершину, если точной нет, и получил сетку
  непустых ячеек. `getAI()` переименован в `ai()`.
- **Оружие и инвентарь** (Dandy): кости аддонов показываются на модели оружия, у каждого оружия свои ключи
  анимаций HUD (с вариантами для подствольника). Прицелы получили увеличение (`scope_zoom_factor`) и текстуру
  оверлея. Окно инвентаря запоминает активный слот.
- **Сеть** (Mad Max): сервер определяет локальных клиентов через DirectPlay и объединяет ожидающие пакеты
  клиентов. Новое сообщение `M_CL_INPUT` передаёт ввод игрока.
- **Монстры и скрипты:** состояние «задача отряда» для монстров. В военных скриптах появился первый класс на
  Lua (`Guardian`). Добавлены пять русских шрифтов интерфейса.
- **Чистка:** Dima несколько раз прошёлся по стилю кода xrGame (префиксный инкремент, константа слева в
  сравнениях, прямые слэши, предупреждения о неиспользуемых параметрах). Общие исходники по-прежнему копируются
  в редакторы и xrAI вручную.

---

## Links / Ссылки

- [blender-xray](https://github.com/shibisty/blender-xray): X-Ray renderer museum in Blender / музей рендеров X-Ray в Blender
- [claude-commit-changer](https://github.com/shibisty/claude-commit-changer): the tool used to rewrite the commit messages / инструмент, которым переписаны сообщения коммитов
- [museum-notes](https://github.com/shibisty/xray-vss-archive/tree/museum-notes): method, build table, per-build texts / методика, таблица билдов, тексты билдов
- Source archive / исходный архив: [ixray-team/xray-vss-archive](https://github.com/ixray-team/xray-vss-archive)

[![Patreon](https://c5.patreon.com/external/logo/become_a_patron_button.png)](https://www.patreon.com/cw/shibisty)

If this project helps you, consider supporting its development on Patreon ❤️
