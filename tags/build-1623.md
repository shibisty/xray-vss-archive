X-Ray 1.0 build 1623 (xrCore 2003-12-10)

[![Patreon](https://c5.patreon.com/external/logo/become_a_patron_button.png)](https://www.patreon.com/cw/shibisty)

Part of the X-Ray renderer museum / часть музея рендеров X-Ray:
[blender-xray](https://github.com/shibisty/blender-xray) — the original X-Ray renderers inside Blender
(оригинальные рендеры X-Ray внутри Blender). Commit messages and tags written with
[claude-commit-changer](https://github.com/shibisty/claude-commit-changer).

## English

A week after build 1616. Lua scripting grows the most: patrol paths, callbacks into Lua classes, script objects
and reusable classes for animation sets and patrols. Grenades and ammo are synced over the network. The game
material library gets a new format. Detail paths can be smooth, made of tangent circles.
**Segment:** build-1616 → 2003-12-10 14:17 UTC, **393 check-ins**: Dima 150, Jim 45, Slipch 33, Oles 33,
Mad Max 33, Dandy 28, Sidorovich 26, Alexmx 19, Rainbow 13, Koan 12, Andrew 1.
**Engine:** DirectX 9, `xrCore.dll`, `xrRender_R1.dll`, `xrSound.dll`, `xrCDB.dll`, `ParticleDLL.dll`,
`xrCPU_Pipe.dll`, `xrLUA.dll`, `xrXMLParser.dll`, with the Ogg Vorbis DLLs.
**Binaries checked:** the core DLLs (`xrCore`, `xrCDB`, `xrSound`, `ParticleDLL`, `xrLUA`, `xrXMLParser`) were
linked on 2003-12-10 at 14:22 UTC. `XR_3DA.exe`, `xrGame.dll`, `xrRender_R1.dll` and `xrCPU_Pipe.dll` were
linked at 15:13 UTC. `xrCore.dll` has the `__DATE__` "Dec 10 2003", which is build 1623. `xrGame.dll` contains
Jim's 13:34 debug output, and its removal at 15:14 is not applied. The original checkpoint (16:22 UTC) is after
both links, so the tag was moved to the last check-in before the core link (Mad Max, 14:17 UTC). The archive also
holds the editors' C++Builder DLLs (`xrCoreB` and others, 12-05) and older `xrGame1`/`xrGame_old` (12-09). There
is no R2 DLL.

### What appeared in this segment

- **Lua scripting** (Dima, Sidorovich): patrol paths are exported to Lua (`count`, `point`, `nearest`, way point
  flags). Scripts can set callbacks for movement, watch, animation, sound, particle and object actions, including
  methods of Lua class instances. A new `script_object` entity (`CLSID_SCRIPT_OBJECT`) exists. Animation actions
  can use a single hand. `classes.script` adds `AnimationSet`, `ActionSet`, `SinglePatrol` and `Guardian`.
  Military patrol scripts and scripted particles on stalkers are tested. The Stalker Script Manual was updated.
- **AI** (Dima, Jim): the detail path manager is split into criteria, dodge, smooth and straight paths. Smooth paths
  are built from tangent circles, and the biting monsters use them. The A* path managers return the path to the
  best node. Cross-table marking in xrAI became iterative, and the graph file is `game.graph`. Monsters get
  `selector_walk_around` and a bridge to the path manager.
- **Network** (Mad Max): the actor's network input also carries the camera mode and direction, and unacknowledged
  inputs are replayed. Grenades (`CSE_ALifeItemGrenade`) and ammo boxes send position updates. A
  `GE_GRENADE_EXPLODE` event makes explosions happen on every client. The server only accepts spawns from the
  local client.
- **Materials and particles:** the game material library moves to `gamemtl2.xr` with names, descriptions,
  flotation factor and sound occlusion; collide sounds, particles and marks are merged into one chunk. Weapon
  muzzle flames come from `weapons.ltx`. Particle names went from fixed arrays to `ref_str` and back to
  `string64` within the segment.
- **Physics** (Slipch): body effectors with flotation drag for contacts, fracture tuning.
- **Misc:** a `$app_root$` path in the file system, five Russian fonts in the HUD manager, push offsets for UI
  buttons. Sound names in `System.ltx` lost their `.wav` extension.

## Русский

Через неделю после билда 1616. Больше всего вырос скриптинг на Lua: патрульные пути, обратные вызовы в классы
Lua, скриптовые объекты и повторно используемые классы для наборов анимаций и патрулей. Гранаты и патроны
синхронизируются по сети. Библиотека игровых материалов получила новый формат. Детальные пути могут быть
плавными, из касательных окружностей.
**Сегмент:** build-1616 → 2003-12-10 14:17 UTC, **393 check-in'а**: Dima 150, Jim 45, Slipch 33, Oles 33,
Mad Max 33, Dandy 28, Sidorovich 26, Alexmx 19, Rainbow 13, Koan 12, Andrew 1.
**Движок:** DirectX 9, `xrCore.dll`, `xrRender_R1.dll`, `xrSound.dll`, `xrCDB.dll`, `ParticleDLL.dll`,
`xrCPU_Pipe.dll`, `xrLUA.dll`, `xrXMLParser.dll` и DLL Ogg Vorbis.
**Сверено с бинарниками:** базовые DLL (`xrCore`, `xrCDB`, `xrSound`, `ParticleDLL`, `xrLUA`, `xrXMLParser`)
слинкованы 2003-12-10 в 14:22 UTC. `XR_3DA.exe`, `xrGame.dll`, `xrRender_R1.dll` и `xrCPU_Pipe.dll` слинкованы в
15:13 UTC. `__DATE__` в `xrCore.dll` — "Dec 10 2003", то есть билд 1623. В `xrGame.dll` есть отладочный вывод
Jim от 13:34, а его удаление в 15:14 не попало. Исходная контрольная точка (16:22 UTC) позже обеих линковок,
поэтому тег перенесён на последний check-in перед линковкой ядра (Mad Max, 14:17 UTC). В архиве есть также
DLL редакторов на C++Builder (`xrCoreB` и другие, 05.12) и более старые `xrGame1`/`xrGame_old` (09.12). DLL R2
нет.

### Что появилось в этом сегменте

- **Скрипты на Lua** (Dima, Sidorovich): патрульные пути экспортированы в Lua (`count`, `point`, `nearest`, флаги
  точек пути). Скрипты могут ставить обратные вызовы на действия движения, взгляда, анимации, звука, частиц и
  объекта, в том числе методы экземпляров классов Lua. Появилась сущность `script_object` (`CLSID_SCRIPT_OBJECT`).
  Анимации могут выполняться одной рукой. В `classes.script` добавлены `AnimationSet`, `ActionSet`,
  `SinglePatrol` и `Guardian`. Проверены военные патрульные скрипты и скриптовые частицы на сталкерах. Обновлён
  Stalker Script Manual.
- **ИИ** (Dima, Jim): менеджер детального пути разделён на критерии, уклонение, плавный и прямой путь. Плавный
  путь строится из касательных окружностей, его используют кусающиеся монстры. Менеджеры путей A* возвращают
  путь до лучшего узла. Разметка cross-table в xrAI стала итеративной, файл графа — `game.graph`. Монстры
  получили `selector_walk_around` и связку с менеджером путей.
- **Сеть** (Mad Max): сетевой ввод игрока передаёт и режим камеры с направлением, неподтверждённый ввод
  проигрывается заново. Гранаты (`CSE_ALifeItemGrenade`) и коробки патронов отправляют обновления позиции.
  Событие `GE_GRENADE_EXPLODE` делает взрыв на всех клиентах. Сервер принимает создание объектов только от
  локального клиента.
- **Материалы и частицы:** библиотека игровых материалов переходит на `gamemtl2.xr` с именами, описаниями,
  коэффициентом плавучести и окклюзией звука; звуки, частицы и следы столкновений объединены в один блок. Пламя
  выстрела берётся из `weapons.ltx`. Имена частиц за этот сегмент перешли с фиксированных массивов на `ref_str` и
  обратно на `string64`.
- **Физика** (Slipch): эффекторы тел с сопротивлением плавучести для контактов, настройка разломов.
- **Разное:** путь `$app_root$` в файловой системе, пять русских шрифтов в HUD-менеджере, смещение кнопок UI при
  нажатии. Имена звуков в `System.ltx` больше не содержат расширения `.wav`.

---

## Links / Ссылки

- [blender-xray](https://github.com/shibisty/blender-xray): X-Ray renderer museum in Blender / музей рендеров X-Ray в Blender
- [claude-commit-changer](https://github.com/shibisty/claude-commit-changer): the tool used to rewrite the commit messages / инструмент, которым переписаны сообщения коммитов
- [museum-notes](https://github.com/shibisty/xray-vss-archive/tree/museum-notes): method, build table, per-build texts / методика, таблица билдов, тексты билдов
- Source archive / исходный архив: [ixray-team/xray-vss-archive](https://github.com/ixray-team/xray-vss-archive)

[![Patreon](https://c5.patreon.com/external/logo/become_a_patron_button.png)](https://www.patreon.com/cw/shibisty)

If this project helps you, consider supporting its development on Patreon ❤️
