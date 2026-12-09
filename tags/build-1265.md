X-Ray 1.0 build 1265 (xrCore 2002-12-17)

[![Patreon](https://c5.patreon.com/external/logo/become_a_patron_button.png)](https://www.patreon.com/cw/shibisty)

Part of the X-Ray renderer museum / часть музея рендеров X-Ray:
[blender-xray](https://github.com/shibisty/blender-xray) — the original X-Ray renderers inside Blender
(оригинальные рендеры X-Ray внутри Blender). Commit messages and tags written with
[claude-commit-changer](https://github.com/shibisty/claude-commit-changer).

## English

The last DirectX 8 build in the collection, a month after build 1233: multiplayer turns into a
Counter-Strike-like team mode with rounds, money and artefacts, the AI gets an off-line level graph, and the
sound system is put behind an interface.
**Segment:** build-1233 → 2002-12-17 07:51 UTC, **1 273 check-ins**: Oles 558, Dima 311, Alexmx 229,
Reutsky 143, Slipch 32.
**Engine:** DirectX 8 (`XR_3DA.exe` imports `d3d8.dll`), the renderer is part of the exe.
**Binaries checked:** `XR_3DA.exe` and `xrCPU_Pipe.dll` linked 2002-12-17 08:04 UTC (`__DATE__` "Dec 17
2002"), `xrGame.dll` 08:06. The exe still contains the two strings removed by the 07:58 check-in, so it was
compiled from the sources as of 07:51, when Visual Studio .NET left a VSS probe file; the checkpoint of the
original table (18:05) was moved there. This build also shows that the commit dates are UTC (see `binaries.md`).

### What appeared in this segment

- **Team game mode "CS"** (server `game_sv_CS`, client `CUIGameCS`): rounds with a pending phase and ready
  flags, $1000 start money and a buy menu from `cs.ltx` (`GE_BUY`, ammo purchases), start weapons per team,
  bases, a cask and artefacts to capture (three wins the round), radar marks, per-team frag lists, spectators
  with four cameras for dead and new players, weapons kept between rounds. Deathmatch gets a lobby list and an
  automatic round start.
- **Game-mode framework:** `game_sv_Single`/`Deathmatch`/`CS` created by the server from an options string
  (`level/options`), replicated game state (rounds, teams, players, money), server-side player spawning at
  respawn points, slot-based weapon pickup, entity transfer between owners, a single `start` console command.
- **AI:** an off-line **level graph** compiled by xrAI from the AI nodes and level points (`level.graph`,
  multithreaded, connectivity check) and drawn in the game; a templated A* search; rats with recoil,
  return-home, corpse eating and morale broadcast, parameters moved to server entities and ini; a zombie
  rebuilt from the rat code with resurrection; a first **dog** AI; an "Evaluation Function Constructor" tool
  for the AI evaluation functions.
- **Engine:** the sound system behind `CSound_interface` (`xrSound`), per-bone hit parameters, ODE character
  physics (`CPHCharacter`, Slipch), a film-grain post effect and post-process parameters from ini, a
  shadow-map light prototype (`CLight_rSM`), `CGameFont` driven by font ini files with alignment, cube-map
  capture in the demo recorder, a TOZ-34 shotgun, "Mixed" build configurations, the DWORD → u32 type migration.

## Русский

Последний билд на DirectX 8 в коллекции, через месяц после билда 1233: мультиплеер превращается в командный
режим в духе Counter-Strike с раундами, деньгами и артефактами, AI получает предварительно собранный граф
уровня, звуковая система спрятана за интерфейсом.
**Сегмент:** build-1233 → 2002-12-17 07:51 UTC, **1 273 check-in'а**: Oles 558, Dima 311, Alexmx 229,
Reutsky 143, Slipch 32.
**Движок:** DirectX 8 (`XR_3DA.exe` импортирует `d3d8.dll`), рендер внутри exe.
**Сверено с бинарниками:** `XR_3DA.exe` и `xrCPU_Pipe.dll` слинкованы 2002-12-17 в 08:04 UTC (`__DATE__`
"Dec 17 2002"), `xrGame.dll` в 08:06. В exe остались обе строки, удалённые check-in'ом 07:58, значит, он
собран из исходников на 07:51, когда Visual Studio .NET оставила служебный файл VSS; контрольная точка исходной
таблицы (18:05) перенесена туда. Этот же билд показывает, что даты коммитов — UTC (см. `binaries.md`).

### Что появилось в этом сегменте

- **Командный режим «CS»** (сервер `game_sv_CS`, клиент `CUIGameCS`): раунды с фазой ожидания и флагами
  готовности, стартовые $1000 и меню покупки из `cs.ltx` (`GE_BUY`, покупка патронов), стартовое оружие по
  командам, базы, бочка и артефакты для захвата (три — победа в раунде), метки на радаре, списки фрагов по
  командам, наблюдатели с четырьмя камерами для убитых и новых игроков, сохранение оружия между раундами.
  Deathmatch получает список-лобби и автоматический старт раунда.
- **Каркас режимов игры:** `game_sv_Single`/`Deathmatch`/`CS` создаются сервером по строке опций
  (`level/options`), реплицируемое состояние игры (раунды, команды, игроки, деньги), спаун игроков сервером на
  точках респауна, подбор оружия по слотам, передача сущностей между владельцами, единая консольная команда
  `start`.
- **AI:** **граф уровня**, собираемый xrAI заранее из AI-нод и точек уровня (`level.graph`, многопоточно, с
  проверкой связности) и рисуемый в игре; шаблонный поиск A*; крысы с отскоком, возвращением домой,
  поеданием трупов и передачей морали, параметры перенесены в серверные сущности и ini; зомби, пересобранный
  из кода крысы, с воскрешением; первый AI **собаки**; инструмент «Evaluation Function Constructor» для функций
  оценки AI.
- **Движок:** звуковая система за `CSound_interface` (`xrSound`), параметры попаданий по костям, физика
  персонажа на ODE (`CPHCharacter`, Slipch), пост-эффект зерна плёнки и параметры постобработки из ini,
  прототип источника с картой теней (`CLight_rSM`), `CGameFont` на ini-файлах шрифтов с выравниванием, запись
  кубических карт в демо-рекордере, дробовик ТОЗ-34, конфигурации сборки «Mixed», переход с DWORD на u32.

---

## Links / Ссылки

- [blender-xray](https://github.com/shibisty/blender-xray): X-Ray renderer museum in Blender / музей рендеров X-Ray в Blender
- [claude-commit-changer](https://github.com/shibisty/claude-commit-changer): the tool used to rewrite the commit messages / инструмент, которым переписаны сообщения коммитов
- [museum-notes](https://github.com/shibisty/xray-vss-archive/tree/museum-notes): method, build table, per-build texts / методика, таблица билдов, тексты билдов
- Source archive / исходный архив: [ixray-team/xray-vss-archive](https://github.com/ixray-team/xray-vss-archive)

[![Patreon](https://c5.patreon.com/external/logo/become_a_patron_button.png)](https://www.patreon.com/cw/shibisty)

If this project helps you, consider supporting its development on Patreon ❤️
