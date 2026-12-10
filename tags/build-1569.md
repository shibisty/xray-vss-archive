X-Ray 1.0 build 1569 (xrCore 2003-10-17)

[![Patreon](https://c5.patreon.com/external/logo/become_a_patron_button.png)](https://www.patreon.com/cw/shibisty)

Part of the X-Ray renderer museum / часть музея рендеров X-Ray:
[blender-xray](https://github.com/shibisty/blender-xray) — the original X-Ray renderers inside Blender
(оригинальные рендеры X-Ray внутри Blender). Commit messages and tags written with
[claude-commit-changer](https://github.com/shibisty/claude-commit-changer).

## English

Eleven days after build 1558: Lua scripts become threads of one shared virtual machine and can drive monsters,
cars and post-process effects, the inventory becomes a grid, `System.ltx` is split into monster and weapon
files, artefacts and an artefact merger appear, and xrLC writes its lights into a separate file.
**Segment:** build-1558 → 2003-10-17 11:06 UTC, **618 check-ins**: Dima 188, Dandy 88, Jim 80, Slipch 70,
Oles 70, Alexmx 58, Andrew 33, Koan 30, Rainbow 1.
**Engine:** DirectX 9, `xrCore.dll`, `xrRender_R1.dll`, `xrSound.dll`, `xrCDB.dll`, `ParticleDLL.dll`,
`xrCPU_Pipe.dll`, `xrLUA.dll` (now its own project in the solution), `xrXMLParser.dll`.
**Binaries checked:** `XR_3DA.exe` and the engine DLLs were linked on 2003-10-17 10:19–10:20 UTC (`xrCore.dll`
`__DATE__` "Oct 17 2003" = build 1569), `xrLUA.dll` at 12:02 and `xrGame.dll` at 12:04. Strings from 16 October
are present; Oles' 11:08 check-in (`PGO:` profiling strings in the engine) is not, and between the engine link
and 11:08 there are only game, Lua test and Dima's tool check-ins. The tag was moved from 16:44 to the last
check-in before 11:08 (11:06 UTC). The archive also keeps run logs of team members from October and November
2003 (Oles, Dach, Lex, Koan, Andrew, Ghoul), all of build 1569. The binaries of the archive labelled 1537 are
these same files, with the date in `xrCore.dll` overwritten.

### What appeared in this segment

- **Lua scripting** (Dima): scripts run as threads of a shared `CLuaVirtualMachine`; `CScriptMonster` gives
  monsters, stalkers and cars script actions (movement, sounds, doors, objects, effectors); post-process
  effectors, device, camera and `level.actor()` are exported; Lua output goes to its own `_lua.log` with debug
  hooks; the console tool `xrLuaCompiler` syntax-checks game scripts.
- **Game:** a grid inventory with per-item sizes, `monsters.ltx` and `weapons.ltx` split out of `System.ltx`,
  new artefacts (gravi, black drops, needles) and an artefact merger, a car body loot window, script zones,
  game time factor, monster jumps and sounds, network extrapolation of creatures.
- **Renderer and lighting:** xrLC writes `build.lights` (static rgb, hemisphere and sun lights) for detail
  lighting; detail slots shrink to 16 bytes; detail objects and static LODs use rgb/hemi/sun terms; more R1
  blenders on shaders (model LODs, trees, alpha-tested vertex lighting); shadow casters are pooled; particle
  collisions; weather keyed by time of day in a `[weathers]` list.
- **Physics:** ODE geometry wrappers (`CODEGeom`, `CBoxGeom`) and a slimmer `PHElement`.

## Русский

Через одиннадцать дней после билда 1558: Lua-скрипты становятся потоками одной общей виртуальной машины и могут
управлять монстрами, машинами и эффектами пост-обработки, инвентарь становится сеткой, `System.ltx` разделён на
файлы монстров и оружия, появляются артефакты и объединитель артефактов, а xrLC записывает источники света в
отдельный файл.
**Сегмент:** build-1558 → 2003-10-17 11:06 UTC, **618 check-in'ов**: Dima 188, Dandy 88, Jim 80, Slipch 70,
Oles 70, Alexmx 58, Andrew 33, Koan 30, Rainbow 1.
**Движок:** DirectX 9, `xrCore.dll`, `xrRender_R1.dll`, `xrSound.dll`, `xrCDB.dll`, `ParticleDLL.dll`,
`xrCPU_Pipe.dll`, `xrLUA.dll` (теперь отдельный проект в решении), `xrXMLParser.dll`.
**Сверено с бинарниками:** `XR_3DA.exe` и DLL движка слинкованы 2003-10-17 в 10:19–10:20 UTC (`__DATE__` в
`xrCore.dll` "Oct 17 2003" = билд 1569), `xrLUA.dll` — в 12:02, `xrGame.dll` — в 12:04. Строки от 16 октября на
месте; строк check-in'а Oles в 11:08 (профилировочные строки `PGO:` в движке) нет, а между линковкой движка и
11:08 — только check-in'ы игры, тестов Lua и утилит Dima. Тег перенесён с 16:44 на последний check-in перед 11:08
(11:06 UTC). В архиве также лежат логи запусков членов команды за октябрь–ноябрь 2003 (Oles, Dach, Lex, Koan,
Andrew, Ghoul) — все с билдом 1569. Бинарники архива с пометкой 1537 — это те же файлы с переписанной датой в
`xrCore.dll`.

### Что появилось в этом сегменте

- **Скриптинг на Lua** (Dima): скрипты выполняются как потоки общей `CLuaVirtualMachine`; `CScriptMonster` даёт
  монстрам, сталкерам и машинам скриптовые действия (движение, звуки, двери, объекты, эффекторы); экспортированы
  эффекторы пост-обработки, устройство, камера и `level.actor()`; вывод Lua идёт в отдельный `_lua.log` с
  отладочными хуками; консольная утилита `xrLuaCompiler` проверяет синтаксис игровых скриптов.
- **Игра:** инвентарь-сетка с размерами предметов, `monsters.ltx` и `weapons.ltx` вынесены из `System.ltx`, новые
  артефакты (грави, чёрные капли, иглы) и объединитель артефактов, окно обыска тел, скриптовые зоны, множитель
  игрового времени, прыжки и звуки монстров, сетевая экстраполяция существ.
- **Рендер и освещение:** xrLC пишет `build.lights` (статические источники rgb, полусферы и солнца) для освещения
  детальных объектов; слоты деталей ужаты до 16 байт; детали и статические LOD используют составляющие
  rgb/hemi/sun; ещё больше блендеров R1 на шейдерах (LOD моделей, деревья, вершинное освещение с alpha-test);
  пул отбрасывающих тень объектов; столкновения частиц; погода по времени суток в списке `[weathers]`.
- **Физика:** обёртки над геометрией ODE (`CODEGeom`, `CBoxGeom`) и облегчённый `PHElement`.

---

## Links / Ссылки

- [blender-xray](https://github.com/shibisty/blender-xray): X-Ray renderer museum in Blender / музей рендеров X-Ray в Blender
- [claude-commit-changer](https://github.com/shibisty/claude-commit-changer): the tool used to rewrite the commit messages / инструмент, которым переписаны сообщения коммитов
- [museum-notes](https://github.com/shibisty/xray-vss-archive/tree/museum-notes): method, build table, per-build texts / методика, таблица билдов, тексты билдов
- Source archive / исходный архив: [ixray-team/xray-vss-archive](https://github.com/ixray-team/xray-vss-archive)

[![Patreon](https://c5.patreon.com/external/logo/become_a_patron_button.png)](https://www.patreon.com/cw/shibisty)

If this project helps you, consider supporting its development on Patreon ❤️
