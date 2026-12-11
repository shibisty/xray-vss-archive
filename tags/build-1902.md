X-Ray 1.0 build 1902 (xrCore 2004-09-15)

[![Patreon](https://c5.patreon.com/external/logo/become_a_patron_button.png)](https://www.patreon.com/cw/shibisty)

Part of the X-Ray renderer museum / часть музея рендеров X-Ray:
[blender-xray](https://github.com/shibisty/blender-xray) — the original X-Ray renderers inside Blender
(оригинальные рендеры X-Ray внутри Blender). Commit messages and tags written with
[claude-commit-changer](https://github.com/shibisty/claude-commit-changer).

## English

Nine days after build 1893. Lua gets much of the user interface and the helicopter. Dialog windows and UI widgets
are exported to scripts, and the helicopter flies patrol paths and raises point and hit events to Lua. Escape
gets a trader quest chain with artefacts and documents, wounded stalkers, scripted doors and swinging lamps, and
random news. Anomalies throw out artefacts and wind during a blowout. The sound system switches to OpenAL by
default, and environment music and random ambient sounds arrive.
**Segment:** build-1893 → 2004-09-15 15:26 UTC, **1274 check-ins**: Lestat 183, Dandy 141, Dima 137, Stohe 115,
Vortex 110, Andy 103, Oles 91, Jon 81, Prof 71, Jim 71, Mad Max 36, Chugai 29, Sidorovych 24, Koan 21, Slipch 18,
Alexmx 17, Zmey 16, Yuriy 10.
**Engine:** DirectX 9, `xrCore.dll`, `xrRender_R1.dll`, `xrRender_R2.dll`, `xrSound.dll`, `xrCDB.dll`,
`xrParticles.dll`, `xrNetServer.dll`, `xrLUA.dll`, `xrXMLParser.dll`, `xrSE_Factory.dll`, `xrCPU_Pipe.dll`,
`ode.dll`, with the Ogg Vorbis and OpenAL DLLs.
**Binaries checked:** there are two archives. The first is an overnight link: core DLLs on 2004-09-15 at
01:40 UTC, `XR_3DA.exe` at 01:42, `xrRender_R1` at 01:44, `ode` at 01:46 and `xrGame` at 01:49, with no R2. In
the second, the core DLLs (`xrCore`, `xrCDB`, `xrLUA`) were linked at 15:29 UTC, `ode` at 15:30 and
`xrSE_Factory` at 15:31. `XR_3DA.exe`, `xrSound`, both renderers and `xrGame` were relinked the next day,
2004-09-16, between 15:01 and 15:10. The original checkpoint, Vortex's 15:26 check-in, is three minutes before
the later core link, and nothing was committed until 09-16 09:02. As for build 1834, the tag follows the later,
more complete link and was kept.

### What appeared in this segment

- **Scripted UI** (Andy, Vortex): `CUIScriptWnd` lets Lua build dialog windows with callbacks bound to controls.
  Windows, statics, buttons, edit boxes, radio groups, tab controls and progress bars are exported to Lua, and
  game enums and DirectInput key codes go to scripts through a new enum exporter. The PDA gets flashing task and
  mail icons, contacts and a radar that shows off-map marks as arrows on the border.
- **Helicopter** (Andy): the helicopter flies patrol paths, reports reached points and hits to Lua, carries a
  light driven by a light animation, and smokes, spins and explodes when it dies. Escape's raid helicopter is
  rewritten as a Lua manager class.
- **Escape story and NPC scripts** (Stohe, Koan, Dandy, Jon, Chugai, Sidorovych, Zmey): the trader hands out
  artefact and document quests, tracked by a polling quest script. Wounded stalkers ask for medkits, guards
  synchronise on waypoints, and zone scripts react to factions. Physics objects get Lua door and swinging-lamp
  binders, random news appears, and level scripts move to a coroutine `main()` loop. Zmey writes the first
  Russian Lua manual for designers.
- **Anomalies and monsters** (Dandy, Jim, Lestat, Prof): anomalies spawn artefacts and raise wind during a
  blowout, and the gravity anomaly gets new throw-in impulses. Every monster gets its own attack camera effect.
  The fracture monster gets a state manager, the zombie fakes death, and monster squads coordinate attacks.
  Lestat tunes monster configs in hundreds of one-line check-ins.
- **Sound** (Oles): OpenAL becomes the default back end (`-dsound` selects DirectSound), sounds get volume and
  priority, and stereo environment music and random ambient sounds play around the camera.
- **Engine and AI** (Dima, Oles, Slipch, Mad Max): spawn version 76 stores a specific character per trader.
  Space restrictions handle in and out shapes together, and the planner's operators become intrusive pointers.
  Particles can collide with dynamic objects, ODE uses warm starting, and game time is sent to clients.
  Debug-only console commands move under `DEBUG`.

## Русский

Девять дней после билда 1893. Lua получает большую часть интерфейса и вертолёт. Диалоговые окна и элементы
интерфейса экспортированы в скрипты, а вертолёт летает по патрульным путям и передаёт в Lua события достижения
точки и попадания. На Кордоне появились цепочка заданий торговца с артефактами и документами, раненые сталкеры,
скриптовые двери и качающиеся лампы, случайные новости. Аномалии при выбросе выбрасывают артефакты и поднимают
ветер. Звук по умолчанию переключён на OpenAL, появились музыка окружения и случайные фоновые звуки.
**Сегмент:** build-1893 → 2004-09-15 15:26 UTC, **1274 check-in'а**: Lestat 183, Dandy 141, Dima 137, Stohe 115,
Vortex 110, Andy 103, Oles 91, Jon 81, Prof 71, Jim 71, Mad Max 36, Chugai 29, Sidorovych 24, Koan 21, Slipch 18,
Alexmx 17, Zmey 16, Yuriy 10.
**Движок:** DirectX 9, `xrCore.dll`, `xrRender_R1.dll`, `xrRender_R2.dll`, `xrSound.dll`, `xrCDB.dll`,
`xrParticles.dll`, `xrNetServer.dll`, `xrLUA.dll`, `xrXMLParser.dll`, `xrSE_Factory.dll`, `xrCPU_Pipe.dll`,
`ode.dll` и DLL Ogg Vorbis и OpenAL.
**Сверено с бинарниками:** архивов два. Первый — ночная сборка: DLL ядра 2004-09-15 в 01:40 UTC, `XR_3DA.exe` —
в 01:42, `xrRender_R1` — в 01:44, `ode` — в 01:46, `xrGame` — в 01:49, без R2. Во втором DLL ядра (`xrCore`,
`xrCDB`, `xrLUA`) слинкованы в 15:29 UTC, `ode` — в 15:30, `xrSE_Factory` — в 15:31. `XR_3DA.exe`, `xrSound`, оба
рендера и `xrGame` перелинкованы на следующий день, 2004-09-16, с 15:01 до 15:10. Исходная контрольная точка,
check-in Vortex в 15:26, на три минуты раньше более поздней линковки ядра, а следующие правки появились только
16.09 в 09:02. Как и для билда 1834, тег следует за более поздней и полной линковкой и оставлен на месте.

### Что появилось в этом сегменте

- **Интерфейс на скриптах** (Andy, Vortex): `CUIScriptWnd` позволяет собирать диалоговые окна на Lua с
  обработчиками, привязанными к элементам. Окна, статики, кнопки, поля ввода, группы переключателей, вкладки и
  полосы прогресса экспортированы в Lua, а игровые перечисления и коды клавиш DirectInput передаются в скрипты
  через новый экспортёр перечислений. В PDA появились мигающие значки заданий и почты, контакты и радар, который
  показывает метки за краем карты стрелками на границе.
- **Вертолёт** (Andy): вертолёт летает по патрульным путям, сообщает в Lua о достигнутых точках и попаданиях,
  несёт источник света с анимацией и при гибели дымит, вращается и взрывается. Вертолёт рейда на Кордоне
  переписан как класс-менеджер на Lua.
- **Сюжет Кордона и скрипты NPC** (Stohe, Koan, Dandy, Jon, Chugai, Sidorovych, Zmey): торговец выдаёт задания на
  артефакты и документы, их выполнение отслеживает опрашивающий скрипт. Раненые сталкеры просят аптечки, охрана
  синхронизируется на точках пути, а скрипты зон реагируют на группировки. Физическим объектам добавлены
  Lua-биндеры дверей и качающихся ламп, появились случайные новости, а скрипты уровней перешли на цикл `main()` в
  корутине. Zmey пишет первое руководство по Lua на русском для дизайнеров.
- **Аномалии и монстры** (Dandy, Jim, Lestat, Prof): аномалии при выбросе порождают артефакты и поднимают ветер,
  у гравитационной аномалии новые импульсы затягивания. У каждого монстра свой эффект камеры при атаке. У
  монстра fracture появился менеджер состояний, зомби притворяется мёртвым, а отряды монстров координируют
  атаки. Lestat настраивает конфиги монстров в сотнях однострочных check-in'ов.
- **Звук** (Oles): OpenAL стал движком по умолчанию (`-dsound` выбирает DirectSound), у звуков появились
  громкость и приоритет, а вокруг камеры играют стереомузыка окружения и случайные фоновые звуки.
- **Движок и ИИ** (Dima, Oles, Slipch, Mad Max): версия спавна 76 хранит конкретного персонажа для торговца.
  Ограничения пространства обрабатывают внутренние и внешние фигуры вместе, а операторы планировщика стали
  intrusive-указателями. Частицы могут сталкиваться с динамическими объектами, ODE использует warm starting, а
  игровое время передаётся клиентам. Консольные команды только для отладки убраны под `DEBUG`.

---

## Links / Ссылки

- [blender-xray](https://github.com/shibisty/blender-xray): X-Ray renderer museum in Blender / музей рендеров X-Ray в Blender
- [claude-commit-changer](https://github.com/shibisty/claude-commit-changer): the tool used to rewrite the commit messages / инструмент, которым переписаны сообщения коммитов
- [museum-notes](https://github.com/shibisty/xray-vss-archive/tree/museum-notes): method, build table, per-build texts / методика, таблица билдов, тексты билдов
- Source archive / исходный архив: [ixray-team/xray-vss-archive](https://github.com/ixray-team/xray-vss-archive)

[![Patreon](https://c5.patreon.com/external/logo/become_a_patron_button.png)](https://www.patreon.com/cw/shibisty)

If this project helps you, consider supporting its development on Patreon ❤️
