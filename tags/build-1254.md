X-Ray 1.0 build 1254 (xrCore 2002-12-06)

[![Patreon](https://c5.patreon.com/external/logo/become_a_patron_button.png)](https://www.patreon.com/cw/shibisty)

Part of the X-Ray renderer museum / часть музея рендеров X-Ray:
[blender-xray](https://github.com/shibisty/blender-xray) — the original X-Ray renderers inside Blender
(оригинальные рендеры X-Ray внутри Blender). Commit messages and tags written with
[claude-commit-changer](https://github.com/shibisty/claude-commit-changer).

## English

Three weeks after build 1233: multiplayer is rebuilt around server-side game classes and gets its first
Counter-Strike-like team mode with a buy menu, bases and artefacts. The rats learn recoil, return-home and corpse
eating, and the zombie is rebuilt from their code. The sound system goes behind an interface, fonts are driven by
ini files, and the whole tree moves from DWORD to u32.
**Segment:** build-1233 → 2002-12-06 17:56 UTC, **946 check-ins**: Oles 439, Dima 215, Alexmx 170, Reutsky 96,
Slipch 26.
**Engine:** DirectX 8 (`XR_3DA.exe` imports `d3d8.dll`), the renderer is part of the exe.
**Binaries checked:** no binaries of build 1254 are in the collection. The checkpoint is the last check-in of
2002-12-06 (Oles, 17:56 UTC), the end of the build date in UTC+3, taken as an upper bound.

### What appeared in this segment

- **Game-mode framework** (Oles): game state split into `game_sv_GameState`/`game_cl_GameState`, server classes
  `game_sv_Single`/`Deathmatch`/`CS` created from the connect options string (`level/options`, read with
  `get_option_i`/`get_option_s`); rounds, phases (pending/in progress, `GEG_PLAYER_READY`), teams, players and
  money replicated through `M_SV_CONFIG_GAME` and the update packet; the server, not the client, spawns players at
  respawn points read from `level.game` (`assign_RP`, `spawn_begin`/`spawn_end`) and clears the level on round
  start (`SLS_Clear`); pickups decided by the game (`OnTouch`/`OnDetouch`), entity transfer between owners
  (`Perform_transfer`, `Perform_reject`), slot-based weapon pickup (`slot` key in weapon sections); a single
  `start` console command (`-start` switch) replaces `server`/`client`; events queued in `CLevel`. Deathmatch gets
  frag and time limits, a lobby list (`CUIDMPlayerList`) and a round that starts 10 s after the pending phase.
- **Team game mode "CS"** (Reutsky, Oles, Alexmx): `game_sv_CS` with $1000 in the first round, round-win and kill
  rewards and a teamkill penalty; a buy menu from the `[cs_buy_menu]` section of `cs.ltx` (`CUIBuyMenu`) sending
  `GE_BUY`, checked against money and occupied slots; team bases (`CTargetCSBase`) with automatic team choice;
  artefacts (first `CMercuryBall`, then `CTargetCS`) spawned at shuffled points, carried and stored in a cask
  (`CTargetCSCask`), three win the round ("MISSION_complete"); items dropped on death, radar marks for targets,
  per-team frag list; game UIs `CUIGameCS`/`CUIGameDM` under `CUIGameCustom`.
- **AI** (Dima): rats get pursuit, recoil and return-home states, corpse eating (`aiRatEatCorpse`, food pool
  `m_fFood`), reworked morale broadcast to the squad on death, known enemies per squad, parameters moved to the
  server entity `xrSE_Rat` and ini keys; the zombie is rebuilt from the rat code (`xrSE_Zombie`) with resurrection,
  death-idle and stand-up animations and its own sound set; both share the new `vfAdjustSpeed` and
  `bfComputeNewPosition` movement code.
- **Engine:** the sound system behind `CSound_interface` (`xrSound`, `Sound->` replaces `pSounds`), the DWORD → u32
  type migration across the tree, `CGameFont` driven by font ini files (`[symbol_coords]`, `[char widths]`,
  `[font_size]`) with alignment, per-bone hit parameters (`damage` section, `element` in `GE_HIT` and `Hit`), a
  vertex-shader constant cache (`CVS_Constants`), the `xrImage_Resampler` filtered rescaler, per-user
  `engine_<user>.log`, a rebindable console key (Oles, Alexmx).
- **Renderer** (Oles, Alexmx): a film-grain noise pass and post-process parameters from the `postprocess_base`
  section, a shadow-map light prototype (`CLight_rSM`) with a shadow test in `device.cpp`, cube-map capture in the
  demo recorder, `rsRefresh60hz` and `rsPostprocess` device flags.
- **Physics and weapons** (Slipch, Reutsky): an ODE character controller (`CPHCharacter`, `PHMovementControl`,
  `CPHObject`), physics moved to the public ODE API, dropped items thrown as physics shells; `CWeaponShotgun`,
  named TOZ34 at the end of the segment, with automatic reload.
- **Tools:** xrLC picks the smallest of three bounding spheres (MiniBall, box, MagicFM; `OGF_Face_Sphere.cpp`),
  aborts on invalid faces and takes lightmap RMS thresholds from the build parameters; editors get a game-object
  (`.ogf`) property chooser (`PROP_GAMEOBJECT`) and the NVIDIA DXT library (Oles, Alexmx).

## Русский

Через три недели после билда 1233: мультиплеер перестроен вокруг серверных классов игры и получает первый
командный режим в духе Counter-Strike с меню покупки, базами и артефактами. Крысы учатся отскоку, возвращению
домой и поеданию трупов, а зомби пересобран из их кода. Звуковая система спрятана за интерфейс, шрифты
описываются ini-файлами, всё дерево исходников переходит с DWORD на u32.
**Сегмент:** build-1233 → 2002-12-06 17:56 UTC, **946 check-in'ов**: Oles 439, Dima 215, Alexmx 170, Reutsky 96,
Slipch 26.
**Движок:** DirectX 8 (`XR_3DA.exe` импортирует `d3d8.dll`), рендер внутри exe.
**Сверено с бинарниками:** бинарников билда 1254 в коллекции нет. Контрольная точка — последний check-in
2002-12-06 (Oles, 17:56 UTC), конец даты сборки по UTC+3, взятый как верхняя граница.

### Что появилось в этом сегменте

- **Каркас режимов игры** (Oles): состояние игры разделено на `game_sv_GameState`/`game_cl_GameState`, серверные
  классы `game_sv_Single`/`Deathmatch`/`CS` создаются по строке опций подключения (`level/options`, разбор через
  `get_option_i`/`get_option_s`); раунды, фазы (ожидание/игра, `GEG_PLAYER_READY`), команды, игроки и деньги
  реплицируются через `M_SV_CONFIG_GAME` и пакет обновления; игроков спаунит сервер, а не клиент, на точках
  респауна из `level.game` (`assign_RP`, `spawn_begin`/`spawn_end`), в начале раунда уровень очищается
  (`SLS_Clear`); подбор предметов решает игра (`OnTouch`/`OnDetouch`), передача сущностей между владельцами
  (`Perform_transfer`, `Perform_reject`), подбор оружия по слотам (ключ `slot` в секциях оружия); единая
  консольная команда `start` (ключ `-start`) вместо `server`/`client`; события ставятся в очередь `CLevel`.
  Deathmatch получает лимиты фрагов и времени, список-лобби (`CUIDMPlayerList`) и старт раунда через 10 с после
  фазы ожидания.
- **Командный режим «CS»** (Reutsky, Oles, Alexmx): `game_sv_CS` с $1000 в первом раунде, наградами за победу в
  раунде и убийства и штрафом за убийство своего; меню покупки из секции `[cs_buy_menu]` файла `cs.ltx`
  (`CUIBuyMenu`), отправляющее `GE_BUY`, с проверкой денег и занятых слотов; базы команд (`CTargetCSBase`) с
  автоматическим выбором команды; артефакты (сначала `CMercuryBall`, затем `CTargetCS`) появляются в
  перемешанных точках, их носят и складывают в бочку (`CTargetCSCask`), три дают победу в раунде («MISSION_complete»);
  выброс предметов при смерти, метки целей на радаре, список фрагов по командам; игровые интерфейсы
  `CUIGameCS`/`CUIGameDM` под `CUIGameCustom`.
- **AI** (Dima): у крыс появляются состояния преследования, отскока и возвращения домой, поедание трупов
  (`aiRatEatCorpse`, запас пищи `m_fFood`), переработанная мораль с передачей отряду при смерти, известные враги
  на уровне отряда, параметры перенесены в серверную сущность `xrSE_Rat` и ключи ini; зомби пересобран из кода
  крысы (`xrSE_Zombie`) с воскрешением, анимациями лежания и вставания и собственным набором звуков; оба
  используют новый код движения `vfAdjustSpeed` и `bfComputeNewPosition`.
- **Движок:** звуковая система за `CSound_interface` (`xrSound`, `Sound->` вместо `pSounds`), переход с DWORD на
  u32 по всему дереву, `CGameFont` на ini-файлах шрифтов (`[symbol_coords]`, `[char widths]`, `[font_size]`) с
  выравниванием, параметры попаданий по костям (секция `damage`, `element` в `GE_HIT` и `Hit`), кэш констант
  вершинных шейдеров (`CVS_Constants`), фильтрующий ресемплер `xrImage_Resampler`, лог `engine_<user>.log` для
  каждого пользователя, переназначаемая клавиша консоли (Oles, Alexmx).
- **Рендер** (Oles, Alexmx): проход шума «зерна плёнки» и параметры постобработки из секции `postprocess_base`,
  прототип источника с картой теней (`CLight_rSM`) с тестом теней в `device.cpp`, запись кубических карт в
  демо-рекордере, флаги устройства `rsRefresh60hz` и `rsPostprocess`.
- **Физика и оружие** (Slipch, Reutsky): контроллер персонажа на ODE (`CPHCharacter`, `PHMovementControl`,
  `CPHObject`), физика переведена на публичный API ODE, выброшенные предметы летят как физические оболочки;
  `CWeaponShotgun`, к концу сегмента названный TOZ34, с автоматической перезарядкой.
- **Инструменты:** xrLC выбирает наименьшую из трёх ограничивающих сфер (MiniBall, по боксу, MagicFM;
  `OGF_Face_Sphere.cpp`), прерывает компиляцию на неверных гранях и берёт пороги RMS лайтмапов из параметров
  сборки; редакторы получают выбор игрового объекта (`.ogf`) в свойствах (`PROP_GAMEOBJECT`) и библиотеку NVIDIA
  DXT (Oles, Alexmx).

---

## Links / Ссылки

- [blender-xray](https://github.com/shibisty/blender-xray): X-Ray renderer museum in Blender / музей рендеров X-Ray в Blender
- [claude-commit-changer](https://github.com/shibisty/claude-commit-changer): the tool used to rewrite the commit messages / инструмент, которым переписаны сообщения коммитов
- [museum-notes](https://github.com/shibisty/xray-vss-archive/tree/museum-notes): method, build table, per-build texts / методика, таблица билдов, тексты билдов
- Source archive / исходный архив: [ixray-team/xray-vss-archive](https://github.com/ixray-team/xray-vss-archive)

[![Patreon](https://c5.patreon.com/external/logo/become_a_patron_button.png)](https://www.patreon.com/cw/shibisty)

If this project helps you, consider supporting its development on Patreon ❤️
