X-Ray 1.0 build 2588 (xrCore 2006-08-02)

[![Patreon](https://c5.patreon.com/external/logo/become_a_patron_button.png)](https://www.patreon.com/cw/shibisty)

Part of the X-Ray renderer museum / часть музея рендеров X-Ray:
[blender-xray](https://github.com/shibisty/blender-xray) — the original X-Ray renderers inside Blender
(оригинальные рендеры X-Ray внутри Blender). Commit messages and tags written with
[claude-commit-changer](https://github.com/shibisty/claude-commit-changer).

## English

Three months after build 2559. Most of the segment is content and tuning: the weathers leave `environment.ltx` for
per-level files and Yuriy and Prof retune them in hundreds of small check-ins, Koan, Jim and Slipch rebalance the
monster configs, and Stohe reworks weapon damage, trade prices and NPC death loot. Andy brings inventory boxes,
detector and torch slots, satiety and a reworked inventory, Dima teaches stalkers to throw grenades and finish off the
wounded, and Alexmx moves the editors' debug drawing into the engine and reshapes the sound interface. Mad Max turns
the dedicated server into a build configuration of its own and Satan writes a new multiplayer buy menu, while the
writers build the Bar arena, the Dark Valley lab X-18, the Yantar, radar and X-18 dreams and the Sarcophagus ending.
**Segment:** build-2559 → 2006-08-02 13:44 UTC, **2401 check-ins**: Stohe 457, Yuriy 320, Fangahra 203, Dima 190,
Haron 146, Andy 140, Koan 128, Jim 121, Krondor 107, Prof 105, Slipch 88, Alexmx 70, Mad Max 58, Chugai 43, Mustdie
35, Sidorovych 34, Version 32, Satan 32, Storm 29, Gkhola 23, Dimitry 21, Oles 15, Vovan 3, Stason 1.
**Engine:** DirectX 9, `xrCore.dll`, `xrRender_R1.dll`, `xrRender_R2.dll`, `xrSound.dll`, `xrCDB.dll`,
`xrParticles.dll`, `xrNetServer.dll`, `xrLUA.dll`, `xrXMLParser.dll`, `xrSE_Factory.dll`, `xrCPU_Pipe.dll`, `ode.dll`,
`xrGameSpy.dll`, `theora.dll` (Ogg Theora video), the null device `D3D9-Null.dll`, the dedicated server
`Stalker_net.exe` and `xrStatisticConvert.exe`, with the Ogg Vorbis and OpenAL DLLs.
**Binaries checked:** a genuine 7z archive with the binaries in a folder `bin`. `xrCore`, `xrCDB`, `xrLUA`, `xrSound`,
`xrParticles`, `xrNetServer` and `xr_3da.exe` were linked on 2006-08-02 at 13:53 UTC, `xrRender_R1` and `xrRender_R2`
at 13:56. The `xrGame.dll` in the archive is a relink of 2006-08-04 11:31 UTC, two days later (the date of build
2590), and contains Satan's 13:36 and Andy's 13:44 changes; `xrGameSpy.dll` is from 2005-12-26. The tag was moved from
Krondor's 14:27 check-in to Andy's 13:44 check-in, the last one before the core link.

### What appeared in this segment

- **Weather and ambience** (Yuriy, Prof, Alexmx): weather schedules move out of `environment.ltx` into
  `weather_default.ltx` and `weather_mp.ltx`, followed by `weather_sarkofag.ltx`, `weather_prypyat.ltx` and
  `weather_indoor.ltx` with `indoor` and `indoor_x18` weathers for underground levels. Yuriy iterates
  `weather_test.ltx` in bursts of 25 to 55 check-ins a day (sky cubemaps, fog, sun and hemisphere colours), ports the
  results into the `dw_*` sections of `weather_default.ltx` and later retunes Yantar with a new sky; Prof tunes rain
  and the ambient sound sets of `env_ambient.ltx`. Alexmx gives `CEnvAmbient` a `sound_dist` range and makes
  `CEnvDescriptor` create its sky and cloud textures on device creation.
- **Inventory, HUD and trade** (Andy, Satan, Stohe, Version): `CInventoryBox` (`inventory_box`, `CSE_InventoryBox`)
  adds loot boxes opened through a reworked `CUICarBodyWnd`, with a `take_item_from_box` Lua callback that makes a
  faction hostile when the actor loots its respawner box. Andy adds `DETECTOR_SLOT` and `TORCH_SLOT`, re-cuts the
  drag-and-drop areas of `inventory_new.xml`, counts loaded cartridges in weapon and ammo weight, gives the actor
  satiety (`UpdateSatiety`) and shows the distance to the tracked target on the minimap. Stohe makes the torch, knife
  and detectors weightless, marks detectors, torches and quest items NO TRADE, cuts trader buy factors and raises task
  rewards, and Version prices items with disabled trade parameters at 0.
- **Multiplayer and dedicated server** (Mad Max, Satan, Gkhola): Mad Max replaces the `-dedicated` switch with a
  compile-time `DEDICATED_SERVER` macro and `*_Dedicated` configurations of `XR_3DA` that build into `x:\dedicated\`,
  and adds `M_MOVE_PLAYERS` to relocate players, `g_swapteams`, bullet tracers (`tracers`, `tracer_color_ID`),
  incremental demo loading for `-tdemof` and handling of disconnected clients. Satan writes the new buy-menu windows
  `CUIBagWnd` and `CUIBuyWnd` with weapon groups and numbered items, reworked again on 08-02 across 34 files, and
  moves the multiplayer UI text into the `ui_st_mp.xml` string table; Gkhola rebalances `weapons_mp.ltx` and
  `ammo_mp.ltx`.
- **AI and monsters** (Dima, Jim, Koan, Slipch, Dimitry): stalkers get a wounded state set from `xr_wounded.script`,
  kill wounded enemies (`CStalkerActionKillWounded`, `stalker_kill_wounded_*`) and throw grenades on a
  minimum-velocity ballistic arc; Dima adds a terrain-aware game path manager, per-vertex accessibility of the game
  graph (`CGameGraph::accessible`) and the DEBUG `CDebugRenderer`. Jim splits the poltergeist into telekinesis and
  flame abilities (`telekinetic` and `flamer` sections), gives the controller a delayed psy aura hit and a tube-attack
  prepare sound, and extends monster squads to a team/squad/group table with locked corpses. Koan, Slipch and Dimitry
  tune vision, immunities and speeds in the `M_*.ltx` configs, always in three copies.
- **Engine core, sound and tools** (Alexmx, Oles, Andy): Alexmx moves `CDrawUtilities` (`D3DUtils.cpp`, `DrawUtils.h`)
  from the editors into xr_3da, drawing through `RCache` and `SPrimitiveBuffer`, and reshapes `Sound.h`: an
  `esound_type` (`st_Effect`, `st_Music`) separate from the AI sound type, `pause_emitters()`, `CSound_emitter` and
  `snd_stats`. `xrCompress` gets include and exclude folders, `exclude_exts`, a copy-only mode and `.pack_#N` output.
  Oles hunts a luabind leak with `DEBUG_MEMORY_LEAK` and moves the XML parser's strings to the engine allocator, Andy
  makes the Lua state allocate through `lua_alloc_xr` and `CInifile` accept `//` comments, and `CLocatorAPI` skips
  `.svn` folders, the first sign of Subversion next to SourceSafe. In the renderers Oles adds a detail-diffuse tree
  blender (`tree_s_dt`) and a DEBUG `-noaref` switch.
- **Physics and weapons** (Slipch, Stohe, Prof, Mad Max, Andy): Slipch gives physics a small-object collision class
  (`cbClassSmall`, `[collide_parts]`), a special ODE contact for the actor (`dJointCreateContactSpecial`), velocity
  clamping and level-bounds checks, and reworks `CPHSimpleCharacter::ApplyImpulse`. Stohe and Prof rebalance
  `hit_power` and rpm of most pistols and rifles in all three config copies, Stohe also cutting stalker head
  multipliers from 3.0 to 2.0; shotguns get their own server entity `CSE_ALifeItemWeaponShotGun` from Mad Max, and
  Andy rewrites `WeaponKnife`.
- **Story and quests** (Fangahra, Stohe, Haron, Krondor, Chugai, Storm): Fangahra builds the Bar arena (`bar_arena_*`
  fights, teleports and a camera cutscene), the Yantar sleep sequence with the `yan_gluk` effect and `yantar_dream`
  movie, and the `task_1`..`task_20` scripts that let testers jump to story points. Stohe writes `se_respawn.script`
  respawner boxes, the level-border `actor_detector`, the NPC death-loot system (`death_manager.script`), the lab X-18
  gulags, level groups for gulags and smart terrains, the radar and X-18 dreams and, with Storm, the Sarcophagus
  Monolith generators and decoding, ending in `game_credits` through movies in `ui_movies.xml`. Haron scripts the Dark
  Valley bandits and escort quests, Krondor rewrites the Escape dialogs several times, and Chugai adds info
  restrictions to `xr_gulag.script`.

## Русский

Три месяца после билда 2559. Большая часть сегмента — контент и настройка: погоды уходят из `environment.ltx` в
поуровневые файлы, и Yuriy с Prof перенастраивают их в сотнях мелких check-in'ов, Koan, Jim и Slipch перебалансируют
конфиги монстров, а Stohe переделывает урон оружия, торговые цены и посмертный лут NPC. Andy приносит ящики с лутом,
слоты для детектора и фонаря, сытость и переделанный инвентарь, Dima учит сталкеров бросать гранаты и добивать
раненых, а Alexmx переносит отладочное рисование редакторов в движок и перекраивает звуковой интерфейс. Mad Max
превращает выделенный сервер в отдельную конфигурацию сборки, Satan пишет новое меню покупки для мультиплеера, а
сценаристы строят арену Бара, лабораторию X-18 в Тёмной долине, сны на Янтаре, Радаре и в X-18 и финал в Саркофаге.
**Сегмент:** build-2559 → 2006-08-02 13:44 UTC, **2401 check-in**: Stohe 457, Yuriy 320, Fangahra 203, Dima 190, Haron
146, Andy 140, Koan 128, Jim 121, Krondor 107, Prof 105, Slipch 88, Alexmx 70, Mad Max 58, Chugai 43, Mustdie 35,
Sidorovych 34, Version 32, Satan 32, Storm 29, Gkhola 23, Dimitry 21, Oles 15, Vovan 3, Stason 1.
**Движок:** DirectX 9, `xrCore.dll`, `xrRender_R1.dll`, `xrRender_R2.dll`, `xrSound.dll`, `xrCDB.dll`,
`xrParticles.dll`, `xrNetServer.dll`, `xrLUA.dll`, `xrXMLParser.dll`, `xrSE_Factory.dll`, `xrCPU_Pipe.dll`, `ode.dll`,
`xrGameSpy.dll`, `theora.dll` (видео Ogg Theora), пустое устройство `D3D9-Null.dll`, выделенный сервер
`Stalker_net.exe` и `xrStatisticConvert.exe`, DLL Ogg Vorbis и OpenAL.
**Сверено с бинарниками:** настоящий архив 7z, бинарники лежат в папке `bin`. `xrCore`, `xrCDB`, `xrLUA`, `xrSound`,
`xrParticles`, `xrNetServer` и `xr_3da.exe` слинкованы 2006-08-02 в 13:53 UTC, `xrRender_R1` и `xrRender_R2` — в
13:56. `xrGame.dll` в архиве — перелинковка от 2006-08-04 11:31 UTC, на два дня позже (дата билда 2590), и в нём есть
изменения Satan в 13:36 и Andy в 13:44; `xrGameSpy.dll` — от 2005-12-26. Тег перенесён с check-in'а Krondor в 14:27 на
check-in Andy в 13:44 — последний до линковки ядра.

### Что появилось в этом сегменте

- **Погода и окружение** (Yuriy, Prof, Alexmx): расписания погоды переехали из `environment.ltx` в
  `weather_default.ltx` и `weather_mp.ltx`, а за ними последовали `weather_sarkofag.ltx`, `weather_prypyat.ltx` и
  `weather_indoor.ltx` с погодами `indoor` и `indoor_x18` для подземных уровней. Yuriy перебирает `weather_test.ltx`
  сериями по 25–55 check-in'ов в день (кубические карты неба, туман, цвета солнца и полусферы), переносит результаты в
  секции `dw_*` файла `weather_default.ltx`, а позже перенастраивает Янтарь с новым небом; Prof настраивает дождь и
  наборы фоновых звуков `env_ambient.ltx`. Alexmx дал `CEnvAmbient` диапазон `sound_dist`, а `CEnvDescriptor` теперь
  создаёт текстуры неба и облаков при создании устройства.
- **Инвентарь, HUD и торговля** (Andy, Satan, Stohe, Version): `CInventoryBox` (`inventory_box`, `CSE_InventoryBox`)
  добавил ящики с лутом, которые открываются через переделанный `CUICarBodyWnd`, и Lua-callback `take_item_from_box`,
  делающий группировку враждебной, когда актёр обирает её ящик респавнера. Andy добавил `DETECTOR_SLOT` и
  `TORCH_SLOT`, заново нарезал области перетаскивания в `inventory_new.xml`, учитывает заряженные патроны в весе
  оружия и боеприпасов, дал актёру сытость (`UpdateSatiety`) и показывает на миникарте расстояние до отслеживаемой
  цели. Stohe сделал фонарь, нож и детекторы невесомыми, пометил детекторы, фонари и квестовые предметы как NO TRADE,
  снизил коэффициенты закупки у торговцев и поднял награды за задания, а Version оценивает в 0 предметы с отключёнными
  параметрами торговли.
- **Мультиплеер и выделенный сервер** (Mad Max, Satan, Gkhola): Mad Max заменил ключ `-dedicated` макросом времени
  компиляции `DEDICATED_SERVER` и конфигурациями `*_Dedicated` проекта `XR_3DA`, собирающимися в `x:\dedicated\`, и
  добавил `M_MOVE_PLAYERS` для перемещения игроков, `g_swapteams`, трассеры пуль (`tracers`, `tracer_color_ID`),
  пошаговую загрузку демо для `-tdemof` и обработку отключившихся клиентов. Satan написал новые окна меню покупки
  `CUIBagWnd` и `CUIBuyWnd` с группами оружия и нумерацией предметов, ещё раз переделанные 08-02 в 34 файлах, и
  перенёс тексты интерфейса мультиплеера в таблицу строк `ui_st_mp.xml`; Gkhola перебалансирует `weapons_mp.ltx` и
  `ammo_mp.ltx`.
- **ИИ и монстры** (Dima, Jim, Koan, Slipch, Dimitry): сталкеры получили состояние раненого, выставляемое из
  `xr_wounded.script`, добивают раненых врагов (`CStalkerActionKillWounded`, `stalker_kill_wounded_*`) и бросают
  гранаты по баллистической дуге с минимальной скоростью; Dima добавил учитывающий местность менеджер путей по
  игровому графу, доступность вершин игрового графа (`CGameGraph::accessible`) и отладочный `CDebugRenderer`. Jim
  разделил полтергейста на способности телекинеза и пламени (секции `telekinetic` и `flamer`), дал контролёру
  отложенный удар пси-ауры и звук подготовки атаки «трубой» и расширил отряды монстров до таблицы команда/отряд/группа
  с занятыми трупами. Koan, Slipch и Dimitry настраивают зрение, иммунитеты и скорости в конфигах `M_*.ltx`, всегда в
  трёх копиях.
- **Ядро движка, звук и инструменты** (Alexmx, Oles, Andy): Alexmx перенёс `CDrawUtilities` (`D3DUtils.cpp`,
  `DrawUtils.h`) из редакторов в xr_3da с отрисовкой через `RCache` и `SPrimitiveBuffer` и перекроил `Sound.h`: тип
  `esound_type` (`st_Effect`, `st_Music`) отделён от звукового типа ИИ, появились `pause_emitters()`, `CSound_emitter`
  и `snd_stats`. `xrCompress` получил списки включаемых и исключаемых папок, `exclude_exts`, режим простого
  копирования и выход `.pack_#N`. Oles ищет утечку luabind с помощью `DEBUG_MEMORY_LEAK` и переводит строки
  XML-парсера на аллокатор движка, Andy заставил состояние Lua выделять память через `lua_alloc_xr`, а `CInifile` —
  понимать комментарии `//`, и `CLocatorAPI` пропускает папки `.svn` — первый признак Subversion рядом с SourceSafe. В
  рендерах Oles добавил блендер деревьев с детальной текстурой (`tree_s_dt`) и отладочный ключ `-noaref`.
- **Физика и оружие** (Slipch, Stohe, Prof, Mad Max, Andy): Slipch дал физике класс столкновений для мелких объектов
  (`cbClassSmall`, `[collide_parts]`), особый контакт ODE для актёра (`dJointCreateContactSpecial`), ограничение
  скоростей и проверки границ уровня и переделал `CPHSimpleCharacter::ApplyImpulse`. Stohe и Prof перебалансируют
  `hit_power` и скорострельность большинства пистолетов и винтовок во всех трёх копиях конфигов, причём Stohe снизил
  множитель попадания в голову сталкерам с 3.0 до 2.0; дробовики получили от Mad Max собственную серверную сущность
  `CSE_ALifeItemWeaponShotGun`, а Andy переписал `WeaponKnife`.
- **Сюжет и задания** (Fangahra, Stohe, Haron, Krondor, Chugai, Storm): Fangahra строит арену Бара (бои `bar_arena_*`,
  телепорты и сцена с камерой), сон на Янтаре с эффектом `yan_gluk` и роликом `yantar_dream` и скрипты
  `task_1`..`task_20`, позволяющие тестерам перейти к нужной точке сюжета. Stohe пишет ящики респавнера
  `se_respawn.script`, `actor_detector` на границе уровня, систему посмертного лута NPC (`death_manager.script`),
  гулаги лаборатории X-18, группы уровней для гулагов и смарт-террейнов, сны на Радаре и в X-18, а вместе со Storm —
  генераторы Монолита и расшифровку в Саркофаге, которые ведут к `game_credits` через ролики `ui_movies.xml`. Haron
  пишет бандитов и задания с сопровождением в Тёмной долине, Krondor несколько раз переписывает диалоги Кордона, а
  Chugai добавил в `xr_gulag.script` инфо-ограничения.

---

## Links / Ссылки

- [blender-xray](https://github.com/shibisty/blender-xray): X-Ray renderer museum in Blender / музей рендеров X-Ray в Blender
- [claude-commit-changer](https://github.com/shibisty/claude-commit-changer): the tool used to rewrite the commit messages / инструмент, которым переписаны сообщения коммитов
- [museum-notes](https://github.com/shibisty/xray-vss-archive/tree/museum-notes): method, build table, per-build texts / методика, таблица билдов, тексты билдов
- Source archive / исходный архив: [ixray-team/xray-vss-archive](https://github.com/ixray-team/xray-vss-archive)

[![Patreon](https://c5.patreon.com/external/logo/become_a_patron_button.png)](https://www.patreon.com/cw/shibisty)

If this project helps you, consider supporting its development on Patreon ❤️
