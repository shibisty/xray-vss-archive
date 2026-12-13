X-Ray 1.0 build 2571 (xrCore 2006-03-16)

[![Patreon](https://c5.patreon.com/external/logo/become_a_patron_button.png)](https://www.patreon.com/cw/shibisty)

Part of the X-Ray renderer museum / часть музея рендеров X-Ray:
[blender-xray](https://github.com/shibisty/blender-xray) — the original X-Ray renderers inside Blender
(оригинальные рендеры X-Ray внутри Blender). Commit messages and tags written with
[claude-commit-changer](https://github.com/shibisty/claude-commit-changer).

## English

Almost five months after build 2307, the largest segment of the archive. More than half of its changes touch configs,
scripts and xml, while the engine and the renderers take only a small share. Dima moves A-Life humans and monsters
into brains that work with smart terrains, Chugai and Stohe rebuild the gulags, respawners and a random task manager
in Lua around them, and Satan, Andy and Alexmx give the game a new main menu, HUD, tutorials and intro videos.
Multiplayer gets paid respawns, item selling, voting and spectator modes, Slipch brings the first leg IK and timed
fuses, and Alexmx renames the skeleton classes and writes a memory statistics viewer. Dimitry, with only two
check-ins before, now reorganises and tunes the monster configs, writes the mutant, Zone and social encyclopedia
texts and rebalances weapon weights.
**Segment:** build-2307 → 2006-03-16 08:30 UTC, **7322 check-ins**: Stohe 840, Fangahra 642, Haron 618, Dima 594,
Krondor 503, Andy 468, Jim 380, Slipch 316, Sidorovych 282, Chugai 277, Alexmx 250, Gkhola 237, Koan 228, Dimitry 221,
Version 218, Satan 213, Mad Max 187, Prof 146, Oles 145, E1 145, Yuriy 132, Mustdie 115, Storm 109, Rainbow 25,
Vovan 21, Shyshkin 8, Dk 1, Anton 1.
**Engine:** DirectX 9, `xrCore.dll`, `xrRender_R1.dll`, `xrRender_R2.dll`, `xrSound.dll`, `xrCDB.dll`,
`xrParticles.dll`, `xrNetServer.dll`, `xrLUA.dll`, `xrXMLParser.dll`, `xrSE_Factory.dll`, `xrCPU_Pipe.dll`,
`ode.dll`, `xrGameSpy.dll`, `theora.dll` (Ogg Theora video), the null device `D3D9-Null.dll`, the dedicated server
`Stalker_net.exe` and `xrStatisticConvert.exe`, with the Ogg Vorbis and OpenAL DLLs.
**Binaries checked:** a genuine 7z archive with the binaries in a folder `2006_03_15/bin`; `xr_3da.exe` was repacked
in 2008 but keeps its original PE stamp. `xrCore`, `xrCDB`, `xrLUA`, `xrSound` and `xrParticles` were linked on
2006-03-16 at 10:37 UTC, `xr_3da.exe` and `xrNetServer` at 10:40, `xrRender_R1` and `xrRender_R2` at 10:41 and
`xrGame` at 10:55; `xrGameSpy.dll` is still the one from 2005-07-27. Version's assert string from 03-15 09:22 is
present, while Satan's 03-16 08:34 change to `UIMapList` is absent (the strings it removed are still in
`xrGame.dll`), so the sources were taken before 08:34. The tag was moved from Version's 16:42 check-in to Dima's
08:30 check-in, the last one before 08:34.

### What appeared in this segment

- **Multiplayer** (Mad Max, Satan, Gkhola): Artefact Hunt gets paid respawns (`GAME_EVENT_PLAYER_BUY_SPAWN`,
  `spawn_cost`), selling items and "Sell All", a `CUIProgressShape` reinforcement timer and shielded bases, and team
  deathmatch an automatic team swap (`sv_auto_team_swap`). Mad Max adds server-controlled spectator cameras, a
  `maxplayers=` option, connection-error dialogs (`OnInvalidHost`, `OnInvalidPassword`, `OnSessionFull`) and a live
  GameSpy server list; Satan adds Direct IP and password prompts, sortable server headers, `CUIWpnParams` weapon bars
  in the buy menu, `CUIFrags` tables, `CUIListBox` and a voting UI (`CUIVotingCategory`, `CUIKickPlayer`,
  `kVOTE_BEGIN`). The HUD moves to `ui_game_dm.xml`, `ui_game_tdm.xml` and `ui_game_ahunt.xml`, and bullets get a
  per-ammo `k_air_resistance`.
- **Menu, HUD and tutorials** (Satan, Andy, Alexmx, Oles): the main menu becomes XML with the `CUIMMShniaga` widget
  and stereo menu music in `CMMSound`, drawn with post-processing through the `OnRenderPPUI_*` hooks and R2's
  `render_menu()`. `CUIBtnHint` adds button tooltips. Andy's in-game tutorials (`CUIGameTutorial`,
  `game_tutorials.xml`, `start_tutorial`) are renamed `CUISequencer` by Alexmx and gain video items, used for the
  `intro_gsc`/`intro_thq` logos and the game intro (`-nointro` skips them). Andy moves the HUD to new `ui_hud.xml`
  textures with a stamina bar in the motion icon, and reworks inventory drag-and-drop into `CUIDragItem` and stacked
  `CUICellItem`s.
- **A-Life and smart terrains** (Dima, Chugai, Stohe, Fangahra): `CALifeHumanBrain` and `CALifeMonsterBrain`, with
  movement and path managers, replace the old A-Life human handler and send NPCs and monsters to smart terrains;
  spawn version goes from 109 to 117. Chugai rewrites `xr_gulag.script` around a `gulag` class bound to
  `smart_terrain_binder`, with ranks, presets and distance-based job filling, and adds `actor_proxy.script` for
  offline condition checks. Stohe adds `se_respawn.script` with weighted spawn lists capped by `sim_statistic.script`,
  and `character_desc_simulation.xml` fills the Zone with `sim_*` stalkers and bandits.
- **Tasks, statistics and trade** (Stohe, Mustdie, Andy, Dima): `task_manager.script` becomes a random quest
  generator with per-vendor dialogs (trader, barman, ecolog, Dolg, Freedom), eliminate-camp, kill-stalker and
  find-item tasks and money, item, rank and goodwill rewards, built on `CGameTask` exported to Lua. Andy's
  `CActorStatisticMgr` backs the actor statistics, `actor_stats` and the stalkers ranking. Dima writes a trade
  subsystem (`CTradeParameters`, `buy_supplies`, `sell_useless_items`) used by `trade_manager.script` and per-faction
  `trade_*.ltx` lists; quest items cannot be sold (`quest_item`), mutants drop body parts from `monster_items.ltx`,
  and `unique_items.ltx` adds modified weapons and outfits.
- **AI and monsters** (Dima, Jim, Chugai, Stohe, Dimitry): stalkers share enemies and dangers, use sudden attacks and
  crouch to look out, take speeds from `CStalkerVelocityHolder` and handle weapon conflicts when picking up items;
  Stohe writes the GOAP-based `state_mgr_goap.script`. Jim reworks the bloodsucker (vampire attack, predator and
  invisibility), the controller's psy hit and tube attack, the burer's telekinesis throws, the poltergeist's flame
  and the dog's melee jump, and the old rat AI is removed. Monsters get weak/normal/strong ranks with `spec_rank` and
  `community`, and Dimitry splits the `M_*.ltx` configs into Physics, Movement, Attack, Sounds and Vision sections
  and tunes their vision and hearing.
- **Engine core and tools** (Alexmx, Dima, Oles, Version, Andy): `CSkeletonAnimated` becomes `CKinematicsAnimated`,
  `xrCompress` writes a CRC32 per file and archives change from `.xp` to `.db`, and `CPU::QPC()` is exported from
  xrCore. Dima adds `CGameGraphBuilder` and `-m -rebuild` to xrAI and `CSpaceRestrictorWrapper` to check AI map
  separators. Memory debugging gets `dbg_mem_check`, `mem_statistic` dumps and Alexmx's `Editors/MemoryStat` viewer,
  the UDE dialog editor and a postprocess editor are imported, `xr_LuaAllocator` brings dlmalloc 2.7.2, and the old
  `xrParticles_old` library is deleted.
- **Rendering, sound and environment** (Oles, Alexmx, Andy): Andy's `CPostprocessAnimator` plays `.ppe` effects
  through `level.add_pp_effector`. Oles adds a wallmark render path (`bWmark`), `_precise_portals`, crow mode for
  objects (`rs_disable_objects_as_crows`), `r_pixel_calculator` with `build_ssa` and the `r___preset` command loading
  `rspec_*.ltx`; screenshots can be saved as TGA (`-ss_tga`). Alexmx gives weather descriptors a `fog_distance`,
  with new rain, Yantar, radar and surge weathers, and xrSound enumerates OpenAL devices (`OpenALDeviceList`).
- **Physics and weapons** (Slipch, Mad Max, Andy, Yuriy, Prof, Dimitry): Slipch adds the first leg IK
  (`CIKLimb`, `CIKLimbsController`), ODE slider joints, `sfNoPhysics` bones, timed fuses for barrels and cars
  (`CDelayedActionFuse`) and explosion wallmarks (`CWalmarkManager`). Hits are sent as an `SHit` struct and
  `hit_power` is rescaled by 100. Weapons save their state, wear by fire mode, sum their addon weights and get iron
  sights, sprint idles and ballistic grenade-launcher aiming; Yuriy tunes the Kamaz, Prof the Mi-24, and Dimitry
  rebalances weapon `inv_weight`.
- **Story and characters** (Haron, Fangahra, Krondor, Koan, Sidorovych, Mustdie, E1): Haron scripts the Dead City
  doctor, jail and killers base, the Sarcofag 2 finale and the dreams, Fangahra the Yantar scientist, ghost and
  sleep scene and the Bar barman, Krondor the Escape dialogs, and Sidorovych the Military gulags. Names are
  generated by rank (`GENERATE_NAME_private` and others) with Koan's surname tables, bios move to
  `stable_bio_name.xml`, voices to per-community folders, and E1 writes 20 stalker stories (`stories.xml`).

## Русский

Почти пять месяцев после билда 2307 — крупнейший сегмент архива. Больше половины изменений касаются конфигов,
скриптов и xml, а движку и рендерам достаётся лишь малая доля. Dima переводит людей и монстров A-Life на «мозги»,
работающие со смарт-террейнами, Chugai и Stohe перестраивают вокруг них на Lua гулаги, респавнеры и генератор
случайных заданий, а Satan, Andy и Alexmx дают игре новое главное меню, HUD, обучение и вступительные ролики.
Мультиплеер получил платное возрождение, продажу предметов, голосования и режимы наблюдателя, Slipch — первую IK для
ног и запалы с задержкой, а Alexmx переименовывает классы скелета и пишет просмотрщик статистики памяти. Dimitry, у
которого раньше было всего два check-in'а, теперь реорганизует и настраивает конфиги монстров, пишет тексты
энциклопедии о мутантах, Зоне и группировках и перебалансирует вес оружия.
**Сегмент:** build-2307 → 2006-03-16 08:30 UTC, **7322 check-in'а**: Stohe 840, Fangahra 642, Haron 618, Dima 594,
Krondor 503, Andy 468, Jim 380, Slipch 316, Sidorovych 282, Chugai 277, Alexmx 250, Gkhola 237, Koan 228, Dimitry 221,
Version 218, Satan 213, Mad Max 187, Prof 146, Oles 145, E1 145, Yuriy 132, Mustdie 115, Storm 109, Rainbow 25,
Vovan 21, Shyshkin 8, Dk 1, Anton 1.
**Движок:** DirectX 9, `xrCore.dll`, `xrRender_R1.dll`, `xrRender_R2.dll`, `xrSound.dll`, `xrCDB.dll`,
`xrParticles.dll`, `xrNetServer.dll`, `xrLUA.dll`, `xrXMLParser.dll`, `xrSE_Factory.dll`, `xrCPU_Pipe.dll`,
`ode.dll`, `xrGameSpy.dll`, `theora.dll` (видео Ogg Theora), пустое устройство `D3D9-Null.dll`, выделенный сервер
`Stalker_net.exe` и `xrStatisticConvert.exe`, DLL Ogg Vorbis и OpenAL.
**Сверено с бинарниками:** настоящий архив 7z, бинарники лежат в папке `2006_03_15/bin`; `xr_3da.exe` был
перепакован в 2008 году, но сохранил исходную метку времени PE. `xrCore`, `xrCDB`, `xrLUA`, `xrSound` и
`xrParticles` слинкованы 2006-03-16 в 10:37 UTC, `xr_3da.exe` и `xrNetServer` — в 10:40, `xrRender_R1` и
`xrRender_R2` — в 10:41, `xrGame` — в 10:55; `xrGameSpy.dll` всё ещё от 2005-07-27. Строка assert'а из check-in'а
Version от 03-15 09:22 присутствует, а изменения Satan в `UIMapList` от 03-16 08:34 нет (удалённые им строки всё ещё
в `xrGame.dll`), значит исходники взяты до 08:34. Тег перенесён с check-in'а Version в 16:42 на check-in Dima в 08:30
— последний до 08:34.

### Что появилось в этом сегменте

- **Мультиплеер** (Mad Max, Satan, Gkhola): в Artefact Hunt появились платное возрождение
  (`GAME_EVENT_PLAYER_BUY_SPAWN`, `spawn_cost`), продажа предметов и «Sell All», таймер подкрепления на
  `CUIProgressShape` и защищённые базы, а в командном deathmatch — автоматическая смена команд
  (`sv_auto_team_swap`). Mad Max добавил управляемые сервером камеры наблюдателя, опцию `maxplayers=`, диалоги
  ошибок подключения (`OnInvalidHost`, `OnInvalidPassword`, `OnSessionFull`) и живой список серверов GameSpy; Satan —
  подключение по Direct IP и запрос пароля, сортируемые заголовки списка серверов, полосы параметров оружия
  `CUIWpnParams` в меню покупки, таблицы `CUIFrags`, `CUIListBox` и интерфейс голосования (`CUIVotingCategory`,
  `CUIKickPlayer`, `kVOTE_BEGIN`). HUD переехал в `ui_game_dm.xml`, `ui_game_tdm.xml` и `ui_game_ahunt.xml`, а пули
  получили сопротивление воздуха для каждого типа патронов (`k_air_resistance`).
- **Меню, HUD и обучение** (Satan, Andy, Alexmx, Oles): главное меню строится из XML с виджетом `CUIMMShniaga` и
  стереомузыкой меню в `CMMSound` и рисуется с постобработкой через перехватчики `OnRenderPPUI_*` и `render_menu()`
  в R2. `CUIBtnHint` добавил подсказки к кнопкам. Обучение в игре от Andy (`CUIGameTutorial`, `game_tutorials.xml`,
  `start_tutorial`) Alexmx переименовал в `CUISequencer` и дал ему видеоэлементы, на которых построены логотипы
  `intro_gsc`/`intro_thq` и вступление к игре (`-nointro` их пропускает). Andy перевёл HUD на новые текстуры
  `ui_hud.xml` с полосой выносливости в значке движения и переделал перетаскивание в инвентаре на `CUIDragItem` и
  `CUICellItem` со стопками.
- **A-Life и смарт-террейны** (Dima, Chugai, Stohe, Fangahra): `CALifeHumanBrain` и `CALifeMonsterBrain` с
  менеджерами движения и путей заменили старый обработчик людей A-Life и отправляют NPC и монстров в
  смарт-террейны; версия спавна выросла со 109 до 117. Chugai переписал `xr_gulag.script` вокруг класса `gulag`,
  привязанного к `smart_terrain_binder`, со званиями, пресетами и заполнением работ по расстоянию и добавил
  `actor_proxy.script` для проверки условий в офлайне. Stohe добавил `se_respawn.script` со взвешенными списками
  спавна, ограниченными `sim_statistic.script`, а `character_desc_simulation.xml` населяет Зону сталкерами и
  бандитами `sim_*`.
- **Задания, статистика и торговля** (Stohe, Mustdie, Andy, Dima): `task_manager.script` стал генератором
  случайных квестов с диалогами для каждого заказчика (торговец, бармен, эколог, Долг, Свобода), заданиями на
  уничтожение лагеря, убийство сталкера и поиск предмета и наградами деньгами, предметами, званием и отношением; он
  построен на `CGameTask`, экспортированном в Lua. `CActorStatisticMgr` от Andy хранит статистику актёра,
  `actor_stats` и рейтинг сталкеров. Dima написал подсистему торговли (`CTradeParameters`, `buy_supplies`,
  `sell_useless_items`), которой пользуются `trade_manager.script` и списки `trade_*.ltx` по группировкам; квестовые
  предметы нельзя продать (`quest_item`), мутанты роняют части тела из `monster_items.ltx`, а `unique_items.ltx`
  добавил модифицированное оружие и костюмы.
- **ИИ и монстры** (Dima, Jim, Chugai, Stohe, Dimitry): сталкеры делятся врагами и опасностями, атакуют внезапно и
  выглядывают из приседа, берут скорости из `CStalkerVelocityHolder` и разрешают конфликты оружия при подборе
  предметов; Stohe пишет менеджер состояний на GOAP `state_mgr_goap.script`. Jim переделал кровососа (вампирская
  атака, режим хищника и невидимость), пси-удар и атаку «трубой» у контролёра, броски телекинезом у бюрера, пламя
  полтергейста и прыжок собаки в ближнем бою, а старый ИИ крыс удалён. Монстры получили звания weak/normal/strong со
  `spec_rank` и `community`, а Dimitry разбил конфиги `M_*.ltx` на разделы Physics, Movement, Attack, Sounds и
  Vision и настроил их зрение и слух.
- **Ядро движка и инструменты** (Alexmx, Dima, Oles, Version, Andy): `CSkeletonAnimated` стал
  `CKinematicsAnimated`, `xrCompress` записывает CRC32 каждого файла, архивы сменили расширение с `.xp` на `.db`, а
  `CPU::QPC()` экспортирован из xrCore. Dima добавил в xrAI `CGameGraphBuilder` и `-m -rebuild`, а также
  `CSpaceRestrictorWrapper` для проверки разделителей AI-карты. Отладка памяти получила `dbg_mem_check`, дампы
  `mem_statistic` и просмотрщик `Editors/MemoryStat` от Alexmx, импортированы редактор диалогов UDE и редактор
  постобработки, `xr_LuaAllocator` принёс dlmalloc 2.7.2, а старая библиотека `xrParticles_old` удалена.
- **Рендер, звук и окружение** (Oles, Alexmx, Andy): `CPostprocessAnimator` от Andy проигрывает эффекты `.ppe`
  через `level.add_pp_effector`. Oles добавил путь отрисовки следов (`bWmark`), `_precise_portals`, режим «ворон»
  для объектов (`rs_disable_objects_as_crows`), `r_pixel_calculator` с командой `build_ssa` и команду `r___preset`,
  загружающую `rspec_*.ltx`; скриншоты можно сохранять в TGA (`-ss_tga`). Alexmx дал описаниям погоды
  `fog_distance`, появились погоды дождя, Янтаря, Радара и выброса, а xrSound перечисляет устройства OpenAL
  (`OpenALDeviceList`).
- **Физика и оружие** (Slipch, Mad Max, Andy, Yuriy, Prof, Dimitry): Slipch добавил первую IK для ног (`CIKLimb`,
  `CIKLimbsController`), шарниры-ползунки ODE, кости `sfNoPhysics`, запалы с задержкой для бочек и машин
  (`CDelayedActionFuse`) и следы взрывов (`CWalmarkManager`). Попадания передаются структурой `SHit`, а `hit_power`
  уменьшен в 100 раз. Оружие сохраняет своё состояние, изнашивается в зависимости от режима огня, учитывает вес
  насадок и получило прицеливание через механический прицел, анимации покоя при беге и баллистическое наведение
  подствольника; Yuriy настраивает КамАЗ, Prof — Ми-24, а Dimitry перебалансирует `inv_weight` оружия.
- **Сюжет и персонажи** (Haron, Fangahra, Krondor, Koan, Sidorovych, Mustdie, E1): Haron пишет доктора, тюрьму и
  базу киллеров Мёртвого города, финал Саркофага 2 и сны, Fangahra — учёного, призрака и сцену сна на Янтаре и
  бармена в Баре, Krondor — диалоги Кордона, а Sidorovych — гулаги Военных складов. Имена
  генерируются по званию (`GENERATE_NAME_private` и другие) с таблицами фамилий от Koan, биографии переехали в
  `stable_bio_name.xml`, голоса — в папки по группировкам, а E1 написал 20 сталкерских историй (`stories.xml`).

---

## Links / Ссылки

- [blender-xray](https://github.com/shibisty/blender-xray): X-Ray renderer museum in Blender / музей рендеров X-Ray в Blender
- [claude-commit-changer](https://github.com/shibisty/claude-commit-changer): the tool used to rewrite the commit messages / инструмент, которым переписаны сообщения коммитов
- [museum-notes](https://github.com/shibisty/xray-vss-archive/tree/museum-notes): method, build table, per-build texts / методика, таблица билдов, тексты билдов
- Source archive / исходный архив: [ixray-team/xray-vss-archive](https://github.com/ixray-team/xray-vss-archive)

[![Patreon](https://c5.patreon.com/external/logo/become_a_patron_button.png)](https://www.patreon.com/cw/shibisty)

If this project helps you, consider supporting its development on Patreon ❤️
