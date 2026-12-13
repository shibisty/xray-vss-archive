X-Ray 1.0 build 2559 (xrCore 2006-05-04)

[![Patreon](https://c5.patreon.com/external/logo/become_a_patron_button.png)](https://www.patreon.com/cw/shibisty)

Part of the X-Ray renderer museum / часть музея рендеров X-Ray:
[blender-xray](https://github.com/shibisty/blender-xray) — the original X-Ray renderers inside Blender
(оригинальные рендеры X-Ray внутри Blender). Commit messages and tags written with
[claude-commit-changer](https://github.com/shibisty/claude-commit-changer).

## English

Seven weeks after build 2571. Its number, 2559, is lower than 2571 although it is later: the build number formula
counts days only from July, so from January to June the number is the day of the month plus (year − 1999)·365, and May
4 gives 4 + 7·365 = 2559 against 16 + 2555 = 2571 for March 16. The segment is a run-up to E3: Fangahra scripts the
Agroprom factory defence, the configs gain e3 Agroprom levels and "E3" markers, the string table switches to English
and weapon names, PDA and inventory strings move to string-table ids. Andy rebuilds the inventory, trade and car body
windows around grouped cell items, Satan and Mad Max extend the multiplayer voting and let clients reconnect, and Jim
gives the trader script-driven animations and the controller psy-aura sounds. Stason, a new name, adds a test level
and writes the `sr_cutscene.script` restrictor scheme.
**Segment:** build-2571 → 2006-05-04 14:07 UTC, **1437 check-ins**: Stohe 185, Fangahra 173, Andy 124, Haron 123,
Krondor 110, Dima 102, Slipch 95, Jim 87, Koan 70, Dimitry 64, Satan 63, Chugai 48, Storm 33, Version 30, Sidorovych
30, Prof 26, Alexmx 22, Mad Max 21, Mustdie 11, Yuriy 8, Oles 6, Stason 3, Vovan 2, Gkhola 1.
**Engine:** DirectX 9, `xrCore.dll`, `xrRender_R1.dll`, `xrRender_R2.dll`, `xrSound.dll`, `xrCDB.dll`,
`xrParticles.dll`, `xrNetServer.dll`, `xrLUA.dll`, `xrXMLParser.dll`, `xrSE_Factory.dll`, `xrCPU_Pipe.dll`, `ode.dll`,
`xrGameSpy.dll`, `theora.dll` (Ogg Theora video), the null device `D3D9-Null.dll`, the dedicated server
`Stalker_net.exe` and `xrStatisticConvert.exe`, with the Ogg Vorbis and OpenAL DLLs.
**Binaries checked:** a genuine 7z archive with the binaries in a folder `bin`. `xrSE_Factory` was linked on
2006-05-04 at 14:14 UTC, `xrCore`, `xrCDB`, `xrLUA`, `xrSound` and `xrParticles` at 14:44, `xrNetServer` at 14:45,
`xr_3da.exe`, `xrRender_R1` and `xrRender_R2` at 14:49 and `xrGame` at 14:55. Version's 13:13 change is present (the
strings it removed are gone from the binaries). The tag stays on Chugai's 14:07 check-in, the last one before the core
link.

### What appeared in this segment

- **Multiplayer voting and network** (Satan, Mad Max): Satan adds voting dialogs for changing the map (`CUIChangeMap`,
  with map previews), the weather (`CUIChangeWeather`, `changeweather` mapped to `sv_setenvtime`) and free text
  (`CUITextVote`), plus `CUIVote` with Yes/No/Not Voted columns, a `kVOTE` key and a "cant_vote" message box.
  `CTeamInfo` takes team names and colours from `team_logo.ltx`, which the server browser also uses. Mad Max lets
  clients reconnect to `xrServer` (matched by IP, `g_sv_Client_Reconnect_Time`) and interpolates remote actors, with a
  new `GE_ACTOR_JUMPING` event.
- **Inventory and UI** (Andy, Satan): the inventory is rewritten around `CUICellItem` drag-and-drop lists
  (`UICellCustomItems`, `inventory_new.xml`), and the trade and car body windows move to grouped cell items; slots
  become persistent (`slot_persistent_1..8`). Satan reworks `CUIComboBox`, `CUIListBox` and `CUIPropertiesBox`, makes
  scroll bars skinnable with a `pda` profile and exposes combo boxes to Lua. Andy writes a Lua game-over dialog
  (`ui_game_over.script`) and a credits sequence (`ui_credits.xml`), and many UI strings become string-table ids.
- **Smart terrains, tasks and respawn** (Chugai, Stohe): Chugai's `smart_terrain_presets.ltx` replaces
  `general_lager.ltx` and `general_lair.ltx` with per-level rank and strength classes, smart terrains are chosen by
  free gulag capacity, and stalkers and monsters save `was_in_smart_terrain` (script entity version 5). Stohe's
  `task_manager.script` saves active tasks, prints task availability in `stats()` and locks smart terrain population;
  `se_respawn.script` limits are retuned, and stalkers carry torches switched on at night by `sr_light.script`.
- **AI and monsters** (Dima, Jim): stalkers take fire queue sizes and intervals by distance, look back when moving
  backward, rewrite their "danger in direction" actions, and the actor's hit chance scales with bullet distance
  (`hit_probability_max_dist`); an inverted accessibility check in `CItemManager::useful` is fixed. Jim adds a fast
  gravi attack for the burer, splits `CTraderAnimation` out of the trader with script callbacks in
  `mob_trader.script`, and gives the controller `tube_at_once` and psy-aura sounds; `berserk_always` makes the
  bloodsucker permanently berserk.
- **Engine, physics and rendering** (Slipch, Oles, Alexmx, Version, Andy, Dima): Slipch makes the xrODE error
  functions real, checks torques for NaN, reworks collision damage and adds a collision-only `StepTouch()` and the
  `rtStalkerSmall` restrictor. R2 draws the sky at the start of the combine phase and gets `sky_s0`/`sky_s1` samplers,
  screenshots are named `ss_<user>_<time>_(<level>).jpg`, Version adds a slerp range check to `_quaternion.h`, Dima
  adds `-out <name>` to the xrAI level compiler, and Andy gives Lua `level.add_cam_effector2` for absolute camera
  animations.
- **Story, characters and E3** (Fangahra, Krondor, Koan, Haron, Sidorovych, Storm, Stason): Fangahra scripts the
  Agroprom factory defence with Krot and the waiting stalkers, Krondor and Koan rewrite the Escape and Garbage dialogs
  many times, Sidorovych the Military dialogs, Haron the Dark Valley and Pripyat logic, and Storm adds Monolith
  characters for Radar. Characters get money ranges (`GE_MONEY`), e3 Agroprom levels enter `game_levels.ltx` and
  `game_maps_single.ltx`, and Stason adds the test level `stason_test` and `sr_cutscene.script`, which teleports the
  actor and starts camera and postprocess effectors.
- **Localisation and balance** (Stohe, Dimitry, Prof): weapon `inv_name` values become string-table ids in all three
  config copies, Stohe and Dimitry fill `dialog_manager.ltx` with intro, cool-info and action-info phrases, and on
  April 29 Stohe switches the string table to English with new `text/eng` files. Prof reworks the weather schedule in
  `environment.ltx` with a pre-dawn section, grenades are rebalanced, and "E3" markers appear in configs and scripts
  (`actor_immunities_novice_before_e3`, "COMMENTED FOR E3").

## Русский

Семь недель после билда 2571. Его номер, 2559, меньше 2571, хотя билд более поздний: формула номера билда считает дни
только с июля, поэтому с января по июнь номер равен дню месяца плюс (год − 1999)·365, и 4 мая даёт 4 + 7·365 = 2559
против 16 + 2555 = 2571 для 16 марта. Сегмент — подготовка к E3: Fangahra пишет сценарий обороны завода на Агропроме,
в конфигах появляются e3-уровни Агропрома и пометки «E3», таблица строк переключается на английский, а названия
оружия, строки PDA и инвентаря переходят на id таблицы строк. Andy перестраивает окна инвентаря, торговли и обыска
трупа на группируемых ячейках, Satan и Mad Max расширяют голосования в мультиплеере и позволяют клиентам
переподключаться, а Jim даёт торговцу анимации под управлением скриптов и контролёру звуки пси-ауры. Stason, новое
имя, добавляет тестовый уровень и пишет схему рестриктора `sr_cutscene.script`.
**Сегмент:** build-2571 → 2006-05-04 14:07 UTC, **1437 check-in'ов**: Stohe 185, Fangahra 173, Andy 124, Haron 123,
Krondor 110, Dima 102, Slipch 95, Jim 87, Koan 70, Dimitry 64, Satan 63, Chugai 48, Storm 33, Version 30, Sidorovych
30, Prof 26, Alexmx 22, Mad Max 21, Mustdie 11, Yuriy 8, Oles 6, Stason 3, Vovan 2, Gkhola 1.
**Движок:** DirectX 9, `xrCore.dll`, `xrRender_R1.dll`, `xrRender_R2.dll`, `xrSound.dll`, `xrCDB.dll`,
`xrParticles.dll`, `xrNetServer.dll`, `xrLUA.dll`, `xrXMLParser.dll`, `xrSE_Factory.dll`, `xrCPU_Pipe.dll`, `ode.dll`,
`xrGameSpy.dll`, `theora.dll` (видео Ogg Theora), пустое устройство `D3D9-Null.dll`, выделенный сервер
`Stalker_net.exe` и `xrStatisticConvert.exe`, DLL Ogg Vorbis и OpenAL.
**Сверено с бинарниками:** настоящий архив 7z, бинарники лежат в папке `bin`. `xrSE_Factory` слинкован 2006-05-04 в
14:14 UTC, `xrCore`, `xrCDB`, `xrLUA`, `xrSound` и `xrParticles` — в 14:44, `xrNetServer` — в 14:45, `xr_3da.exe`,
`xrRender_R1` и `xrRender_R2` — в 14:49, `xrGame` — в 14:55. Изменение Version от 13:13 присутствует (удалённых им
строк в бинарниках нет). Тег остаётся на check-in'е Chugai в 14:07 — последнем перед линковкой ядра.

### Что появилось в этом сегменте

- **Голосования и сеть в мультиплеере** (Satan, Mad Max): Satan добавил диалоги голосования за смену карты
  (`CUIChangeMap`, с превью карт), погоды (`CUIChangeWeather`, `changeweather` связан с `sv_setenvtime`) и за
  произвольный текст (`CUITextVote`), а также `CUIVote` с колонками Yes/No/Not Voted, клавишу `kVOTE` и окно
  «cant_vote». `CTeamInfo` берёт названия и цвета команд из `team_logo.ltx`, которым пользуется и браузер серверов.
  Mad Max позволил клиентам переподключаться к `xrServer` (по IP, `g_sv_Client_Reconnect_Time`) и сделал интерполяцию
  удалённых актёров с новым событием `GE_ACTOR_JUMPING`.
- **Инвентарь и интерфейс** (Andy, Satan): инвентарь переписан на списки drag-and-drop из `CUICellItem`
  (`UICellCustomItems`, `inventory_new.xml`), окна торговли и обыска трупа перешли на группируемые ячейки; слоты стали
  постоянными (`slot_persistent_1..8`). Satan переделал `CUIComboBox`, `CUIListBox` и `CUIPropertiesBox`, сделал
  полосы прокрутки со скинами и профилем `pda` и открыл комбобоксы для Lua. Andy написал на Lua диалог конца игры
  (`ui_game_over.script`) и титры (`ui_credits.xml`), а многие строки интерфейса стали id таблицы строк.
- **Смарт-террейны, задания и респавн** (Chugai, Stohe): `smart_terrain_presets.ltx` от Chugai заменил
  `general_lager.ltx` и `general_lair.ltx` классами ранга и силы для каждого уровня, смарт-террейны выбираются по
  свободной ёмкости гулагов, а сталкеры и монстры сохраняют `was_in_smart_terrain` (версия скриптовых сущностей 5).
  `task_manager.script` от Stohe сохраняет активные задания, выводит их доступность в `stats()` и блокирует население
  смарт-террейнов; лимиты `se_respawn.script` перенастроены, а сталкеры носят фонари, которые `sr_light.script`
  включает ночью.
- **ИИ и монстры** (Dima, Jim): сталкеры выбирают длину и интервал очередей по дистанции, оглядываются при движении
  назад и получили переписанные действия «опасность в направлении», а шанс попасть в актёра зависит от дальности
  полёта пули (`hit_probability_max_dist`); исправлена инвертированная проверка доступности в `CItemManager::useful`.
  Jim добавил бюреру быструю грави-атаку, выделил `CTraderAnimation` из торговца со скриптовыми callback'ами в
  `mob_trader.script` и дал контролёру `tube_at_once` и звуки пси-ауры; `berserk_always` делает кровососа постоянно
  разъярённым.
- **Движок, физика и рендер** (Slipch, Oles, Alexmx, Version, Andy, Dima): Slipch сделал функции ошибок xrODE
  настоящими, добавил проверку моментов на NaN, переделал урон от столкновений и добавил шаг только для столкновений
  `StepTouch()` и рестриктор `rtStalkerSmall`. R2 рисует небо в начале фазы combine и получил сэмплеры
  `sky_s0`/`sky_s1`, скриншоты называются `ss_<user>_<time>_(<level>).jpg`, Version добавил проверку диапазона slerp в
  `_quaternion.h`, Dima — опцию `-out <name>` в компилятор уровней xrAI, а Andy — Lua-функцию
  `level.add_cam_effector2` для абсолютных анимаций камеры.
- **Сюжет, персонажи и E3** (Fangahra, Krondor, Koan, Haron, Sidorovych, Storm, Stason): Fangahra пишет сценарий
  обороны завода на Агропроме с Кротом и ждущими сталкерами, Krondor и Koan много раз переписывают диалоги Кордона и
  Свалки, Sidorovych — диалоги Military, Haron — логику Тёмной долины и Припяти, а Storm добавил персонажей Монолита
  для Радара. Персонажи получили диапазоны денег (`GE_MONEY`), e3-уровни Агропрома вошли в `game_levels.ltx` и
  `game_maps_single.ltx`, а Stason добавил тестовый уровень `stason_test` и `sr_cutscene.script`, который
  телепортирует актёра и запускает эффекторы камеры и постпроцесса.
- **Локализация и баланс** (Stohe, Dimitry, Prof): значения `inv_name` оружия стали id таблицы строк во всех трёх
  копиях конфигов, Stohe и Dimitry наполнили `dialog_manager.ltx` фразами intro, cool-info и action-info, а 29 апреля
  Stohe переключил таблицу строк на английский с новыми файлами `text/eng`. Prof переделал расписание погоды в
  `environment.ltx` с предрассветной секцией, гранаты перебалансированы, а в конфигах и скриптах появились пометки
  «E3» (`actor_immunities_novice_before_e3`, «COMMENTED FOR E3»).

---

## Links / Ссылки

- [blender-xray](https://github.com/shibisty/blender-xray): X-Ray renderer museum in Blender / музей рендеров X-Ray в Blender
- [claude-commit-changer](https://github.com/shibisty/claude-commit-changer): the tool used to rewrite the commit messages / инструмент, которым переписаны сообщения коммитов
- [museum-notes](https://github.com/shibisty/xray-vss-archive/tree/museum-notes): method, build table, per-build texts / методика, таблица билдов, тексты билдов
- Source archive / исходный архив: [ixray-team/xray-vss-archive](https://github.com/ixray-team/xray-vss-archive)

[![Patreon](https://c5.patreon.com/external/logo/become_a_patron_button.png)](https://www.patreon.com/cw/shibisty)

If this project helps you, consider supporting its development on Patreon ❤️
