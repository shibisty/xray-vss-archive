X-Ray 1.0 build 2945 (xrCore 2007-01-25)

[![Patreon](https://c5.patreon.com/external/logo/become_a_patron_button.png)](https://www.patreon.com/cw/shibisty)

Part of the X-Ray renderer museum / часть музея рендеров X-Ray:
[blender-xray](https://github.com/shibisty/blender-xray) — the original X-Ray renderers inside Blender
(оригинальные рендеры X-Ray внутри Blender). Commit messages and tags written with
[claude-commit-changer](https://github.com/shibisty/claude-commit-changer).

## English

Five months after build 2607, the run-up to the release. The engine gets a crash dialog with stack traces and
minidumps, the Doug Lea allocator for Lua and the renderers and an application data folder, and R2 becomes a renderer
chosen in the options menu after a hardware test, with quality presets and 16:9 layouts for the whole UI. Andy writes
a new multiplayer buy menu and the PDA active task, Mad Max splits large server updates and moves the Stalker_net
launcher onto xrCore, and Dima, Jim, Anton and Gray_wolf give stalkers and monsters critical wounds and a wounded
ragdoll state. New names move into the configs: Aidhz writes the task rewards, trade lists and a last weapon pass,
Horn retunes the weapons, fills the stashes and writes string tables, Tgm fills unique items, stashes and test NPC
profiles, and Senex edits NPC loadouts and portraits. Stohe rewrites the task manager and adds stashes, Fangahra loot
boxes, conditions and dialogs, and the string-table language flips between Russian and English again and again.
**Segment:** build-2607 → 2007-01-25 16:25 UTC, **3417 check-ins**: Andy 555, Stohe 522, Dima 444, Fangahra 440, Aidhz
187, Version 175, Mad Max 162, Slipch 142, Horn 135, Tgm 128, Yuriy 112, Gray_wolf 87, Oles 70, Storm 54, Dk 45, Jim
41, Satan 28, Koan 26, Alexmx 22, Anton 19, Senex 13, Krondor 5, Mustdie 2, Gkhola 2, Prof 1.
**Engine:** DirectX 9, `xrCore.dll`, `xrRender_R1.dll`, `xrRender_R2.dll`, `xrSound.dll`, `xrCDB.dll`,
`xrParticles.dll`, `xrNetServer.dll`, `xrLUA.dll`, `xrXMLParser.dll`, `xrSE_Factory.dll`, `xrCPU_Pipe.dll`, `ode.dll`,
`DXT.dll`, `ETools.dll`, `xrGameSpy.dll`, `theora.dll` (Ogg Theora video), the null device `D3D9-Null.dll`, the
dedicated server `Stalker_net.exe` and `xrStatisticConvert.exe`, with the Ogg Vorbis and OpenAL DLLs.
**Binaries checked:** the archive is an Inno Setup installer; its LZMA stream (`zlb\x1a` chunk) was decompressed and
the PE files carved out of it. `xrCore.dll` carries the compile date "Jan 25 2007", which gives the number 2945, but
`xrCore`, `xrLUA`, `xrSound` and `xrNetServer` carry PE stamps of 2007-08-06 … 2007-09-05, after the end of the
archive in June 2007, so they were relinked or patched later. The rest dates the build: `DXT` was linked on 2007-01-25
at 17:34 UTC, `xrCPU_Pipe` at 17:35 and the two renderers at 17:35–17:37, while `xrGame` (2007-01-26 14:08) and two
`XR_3DA.exe` (01-26 13:24 and 13:38) come from the next day. The tag was moved from Stohe's 18:00 check-in to Dk's
16:25 check-in, the last one before 17:34; it is less certain than the other checkpoints.

### What appeared in this segment

- **Crash reports, memory and core** (Dima, Version, Alexmx, Oles): `xrDebug::backend` builds a "Fatal Error" report,
  copies it to the clipboard and shows Abort/Retry/Ignore with an "ignore always" choice instead of a bare
  `DebugBreak`; Dima adds a stack trace (`BuildStackTrace()`, `LogStackTrace()`), a minidump into `logs\*.mdmp` in
  non-DEBUG builds, the `-no_call_stack_assert` switch, `std::set_terminate` and named critical sections with an
  optional lock profiler (`PROFILE_CRITICAL_SECTIONS`, `MUTEX_PROFILE_ID`). Version adds `intrusive_ptr` to xrCore and
  a 1 ms timer (`timeBeginPeriod(1)`), the `$app_data_root$` alias (`ApplicationDataPath`) appears for configs, logs
  and server files, and Dima and Oles bring Doug Lea's dlmalloc 2.8.3 to the Lua VM and the renderers' dsgraph, with
  an allocator parameter for `xr_vector` and a `stat_memory` command. Alexmx removes the editors' file locking from
  xrCore on 09-25 and brings it back on 12-14, and Oles switches the projects to SSE code generation.
- **Renderers and video options** (Andy, Oles, Version): R2 becomes selectable from the options menu after Andy's
  `xrRender_test_hw()` (PS 2.x, 256 instruction slots, three render targets) with a "You can't run R2 on your system"
  message box, and at the end of December the `r2` flag gives way to a renderer drop-down with
  `renderer_r2`/`renderer_r2a` tokens and a `-r2a` switch. Andy adds the `rspec_minimum` … `rspec_extreme` quality
  presets and a single `r__tf_aniso`; R2 gets `r2_sun_ignore_portals`, `r2_sun_static`, `r2_dhemi_*` and
  `r2_slight_fade`, and Oles adds `r__wallmark_shift_*`, a light LOD (`light::get_LOD`) and a reset of shadow-map
  occlusion queries on device reset (BUG-ID 10646). 16:9 resolutions and a video-mode list from the D3D adapter
  arrive, the bloom target goes from A16B16G16R16F to A8R8G8B8, and the editors and DXT learn `ttNormalMap` and
  `ttTerrain` texture types for the new four-layer terrain blender `CBlender_BmmD`.
- **Interface and HUD** (Andy): `*_16.xml` layouts chosen by `get_xml_name` cover the inventory, PDA, ranking,
  multiplayer HUD and menus, artefact parameters get their own panel (`af_params.xml`), `CUIXml` becomes `CXml` in
  xrXMLParser and the UI callbacks move from boost to FastDelegate. Andy gives the PDA an active task and objective
  (`g_active_task_id`) that the map pointer follows, the HUD weapon info `GetBriefInfo`, full outfit icons
  (`full_icon_name`) and a third-person look-at camera `CCameraLook2` behind `-psp` with Shift auto-aim; the options
  dialog gets Default buttons and Cancel undo, game over becomes a `game_over` tutorial and the main menu a Credits
  button.
- **Multiplayer** (Andy, Mad Max): artefact hunt gets an artefact slot (`kb_artefact`), Andy a vote window
  (`UIVoteStatusWnd`) and Mad Max a reworked vote with `sv_vote_participants`, `M_UPDATE_OBJECTS` to split large
  update packets, `hide_in_explosion` for explosives and a Stalker_net launcher that reads `map_list.ltx` through
  xrCore. Andy writes the new buy menu (`CUIMpTradeWnd`, `UIMpItemsStoreWnd`) with tabs, key accelerators, F1–F4
  presets, quick addon buttons and the addon state packed into the item index, and per-rank price lists follow. The
  GameSpy SDK sources are imported, the CD key moves from the registry to `gsCDKey`, authentication switches to
  `newauth`/`reauth`, a patch check appears and a `DEMO_BUILD` gets its own GameSpy id; duplicate player names get
  `_1`..`_99` suffixes and outfits a per-bone `bone_pass_bullet`.
- **AI and critical wounds** (Dima, Jim, Anton, Version): stalkers collect critical wounds per body part
  (`critical_wound_*` in `m_stalker.ltx`, later `critical_wound_weights` per character), and a new planner operator
  finishes off a critically wounded enemy (`action_kill_if_enemy_critically_wounded`); Anton spends nearly all his
  check-ins tuning the thresholds and bone lists in `m_stalker.ltx`. Jim adds `control_critical_wound` for monsters,
  first on the dog, and in December the bloodsucker, boar, flesh and controller get critical-hit animations. Dima
  reworks the stalker animation manager around callbacks, enemy selection with summed penalties and inertia times, and
  with Version the mental state for the "October presentation"; stalkers get a `crouch_type`, voice reactions to
  wounded or killed enemies and `CStalkerActionKillEnemyIfPlayerOnThePath`.
- **Physics and ragdolls** (Slipch, Gray_wolf): Slipch gives ragdolls a stepped `FlyTo`, keeps wounded stalkers'
  shells out of character collisions (`DoCharacterShellCollide`), moves bodies in `TryPosition` by ODE steps instead
  of teleporting and interpolates breakable shells in `UpdateCL`; the physics step is halved to 0.01. Gray_wolf, new
  here, works in `CCharacterPhysicsSupport` and the actor and stalker configs: a wounded low-pose test (first a
  root-bone box and ray, then one ray from the pelvis, `ph_character_have_wounded_state`) that skips the fatal
  impulse, and per-contact friction of dying bodies (`OnCharacterContactInDeath`).
- **Tasks, stashes and loot** (Stohe, Aidhz, Horn, Tgm, Fangahra): Stohe rewrites `task_manager.script` (registered
  targets, task status values, saved random tasks, `unregister_target()` on 01-25), tasks get a `prio` and a time
  limit (`m_TimeToComplete`), and Aidhz writes most of `task_manager.ltx`: condlists, rewards and a `time` key for
  every task (86400 s, later 259200 and 604800). Stohe's `treasure_manager.script` (12-06) grows with Horn, Aidhz and
  Tgm into hundreds of stashes on every level with community, rank and probability conditions and map spots removed
  once the box is empty (`is_inv_box_empty`); Fangahra's `xr_box.script` fills physics boxes from `ph_box_generic.ltx`
  by community, level and difficulty. Aidhz rewrites the NO TRADE lists of the traders and on 01-25 makes 29 modified
  items tradable, Tgm fills `unique_items.ltx` and on 01-24 adds about 110 `sim_test_NNN` profiles for the level
  `selo_face`, and NPC portraits move to named `ui_npc_u_*` textures (Fangahra, Tgm, Senex), with Senex also changing
  NPC ammo.
- **Weapons and balance** (Stohe, Horn, Yuriy, Aidhz): Stohe sets outfit protections and artefact cost tiers
  1000/2500/5000 in October, lowers `hit_power` on 10-23 and again on 12-20 (SVD 1.6 → 0.85, Gauss 1.70 → 1.10, F1
  `blast_r` 12 → 8) and rebalances radiation on 01-11; Yuriy raises the shotguns' `hit_impulse` 180 → 240 and retunes
  the grenades. Horn tunes silencer icon offsets and on 12-05 reworks about 25 `w_*.ltx` files (Vintorez 1.35 → 1.00,
  G36 1.20 → 0.67, `condition_shot_dec` cut to about a third), and on 01-24 Aidhz turns `hit_power` into four values,
  apparently one per difficulty, with `fire_distance` mostly 50. Each weapon edit still lands in four config copies.
- **Story, text, weather and sound** (Fangahra, Stohe, Storm, Horn, Yuriy, Dk): Fangahra builds the October
  presentation tutorials, adds `has_alife_info` and the `npc_community`, `npc_rank` and `npc_profile` conditions,
  rewrites the Military dialogs and gives every ending and dream its own Theora video in `ui_movies.xml`; Stohe writes
  the tutorial encyclopedia, the Escape tutorial chain `esc_tutorial.ltx` and the English stash texts, and Storm
  rewrites `character_desc_kishka.xml` in 29 check-ins. Horn writes much of the string tables (`ui_st_other.xml`, map
  descriptions, key bindings, task texts). Yuriy adds `weather_radar.ltx`, the `mapscreen` weather and
  `weather_stancia.ltx` and tunes the PDA map rects in `game_maps_single.ltx`, and Dk reworks ambient, actor and
  monster sounds, the Monolith voices and the level music volumes.

## Русский

Через пять месяцев после билда 2607 — подготовка к релизу. Движок получил окно аварийного отчёта со стеком вызовов и
минидампами, аллокатор Дага Ли для Lua и рендеров и папку данных приложения, а R2 стал рендером, выбираемым в меню
настроек после проверки железа, с пресетами качества и раскладками 16:9 для всего интерфейса. Andy пишет новое меню
покупки для мультиплеера и активное задание в КПК, Mad Max разбивает большие обновления сервера и переводит лаунчер
Stalker_net на xrCore, а Dima, Jim, Anton и Gray_wolf дают сталкерам и монстрам критические ранения и состояние
раненого для рэгдолла. В конфиги приходят новые имена: Aidhz пишет награды за задания, торговые списки и последний
проход по оружию, Horn перенастраивает оружие, наполняет тайники и пишет таблицы строк, Tgm наполняет уникальные
предметы, тайники и тестовые профили NPC, а Senex правит снаряжение и портреты NPC. Stohe переписывает менеджер
заданий и добавляет тайники, Fangahra — ящики с лутом, условия и диалоги, а язык таблицы строк снова и снова
переключается между русским и английским.
**Сегмент:** build-2607 → 2007-01-25 16:25 UTC, **3417 check-in'ов**: Andy 555, Stohe 522, Dima 444, Fangahra 440,
Aidhz 187, Version 175, Mad Max 162, Slipch 142, Horn 135, Tgm 128, Yuriy 112, Gray_wolf 87, Oles 70, Storm 54, Dk 45,
Jim 41, Satan 28, Koan 26, Alexmx 22, Anton 19, Senex 13, Krondor 5, Mustdie 2, Gkhola 2, Prof 1.
**Движок:** DirectX 9, `xrCore.dll`, `xrRender_R1.dll`, `xrRender_R2.dll`, `xrSound.dll`, `xrCDB.dll`,
`xrParticles.dll`, `xrNetServer.dll`, `xrLUA.dll`, `xrXMLParser.dll`, `xrSE_Factory.dll`, `xrCPU_Pipe.dll`, `ode.dll`,
`DXT.dll`, `ETools.dll`, `xrGameSpy.dll`, `theora.dll` (видео Ogg Theora), пустое устройство `D3D9-Null.dll`,
выделенный сервер `Stalker_net.exe` и `xrStatisticConvert.exe`, DLL Ogg Vorbis и OpenAL.
**Сверено с бинарниками:** архив — установщик Inno Setup; его поток LZMA (блок `zlb\x1a`) распакован, и из него
вырезаны PE-файлы. `xrCore.dll` несёт дату компиляции «Jan 25 2007», из которой получается номер 2945, но у `xrCore`,
`xrLUA`, `xrSound` и `xrNetServer` метки времени PE от 2007-08-06 … 2007-09-05 — позже конца архива в июне 2007 года,
так что их перелинковали или пропатчили позже. Остальное датирует билд: `DXT` слинкован 2007-01-25 в 17:34 UTC,
`xrCPU_Pipe` — в 17:35, оба рендера — в 17:35–17:37, а `xrGame` (2007-01-26 14:08) и два `XR_3DA.exe` (01-26 в 13:24 и
13:38) — уже следующего дня. Тег перенесён с check-in'а Stohe в 18:00 на check-in Dk в 16:25 — последний до 17:34; он
менее надёжен, чем остальные контрольные точки.

### Что появилось в этом сегменте

- **Аварийные отчёты, память и ядро** (Dima, Version, Alexmx, Oles): `xrDebug::backend` собирает отчёт «Fatal Error»,
  копирует его в буфер обмена и показывает Abort/Retry/Ignore с вариантом «игнорировать всегда» вместо голого
  `DebugBreak`; Dima добавил стек вызовов (`BuildStackTrace()`, `LogStackTrace()`), минидамп в `logs\*.mdmp` в сборках
  без DEBUG, ключ `-no_call_stack_assert`, `std::set_terminate` и именованные критические секции с необязательным
  профайлером блокировок (`PROFILE_CRITICAL_SECTIONS`, `MUTEX_PROFILE_ID`). Version добавил в xrCore `intrusive_ptr` и
  таймер с разрешением 1 мс (`timeBeginPeriod(1)`), для конфигов, логов и серверных файлов появился псевдоним
  `$app_data_root$` (`ApplicationDataPath`), а Dima и Oles принесли dlmalloc 2.8.3 Дага Ли в виртуальную машину Lua и
  в dsgraph рендеров, вместе с параметром аллокатора у `xr_vector` и командой `stat_memory`. Alexmx 09-25 убрал из
  xrCore блокировку файлов редакторов и 12-14 вернул её, а Oles перевёл проекты на генерацию кода SSE.
- **Рендеры и настройки видео** (Andy, Oles, Version): R2 можно выбрать в меню настроек после проверки
  `xrRender_test_hw()` от Andy (PS 2.x, 256 слотов инструкций, три цели рендера) с окном «You can't run R2 on your
  system», а в конце декабря флаг `r2` уступает выпадающему списку рендеров с токенами `renderer_r2`/`renderer_r2a` и
  ключом `-r2a`. Andy добавил пресеты качества `rspec_minimum` … `rspec_extreme` и единый `r__tf_aniso`; R2 получил
  `r2_sun_ignore_portals`, `r2_sun_static`, `r2_dhemi_*` и `r2_slight_fade`, а Oles добавил `r__wallmark_shift_*`, LOD
  источников света (`light::get_LOD`) и сброс запросов перекрытия теневых карт при сбросе устройства (BUG-ID 10646).
  Появились разрешения 16:9 и список видеорежимов от адаптера D3D, цель bloom перешла с A16B16G16R16F на A8R8G8B8, а
  редакторы и DXT узнали типы текстур `ttNormalMap` и `ttTerrain` для нового четырёхслойного блендера террейна
  `CBlender_BmmD`.
- **Интерфейс и HUD** (Andy): раскладки `*_16.xml`, выбираемые через `get_xml_name`, охватывают инвентарь, КПК,
  рейтинг, HUD мультиплеера и меню, параметры артефактов получили собственную панель (`af_params.xml`), `CUIXml` в
  xrXMLParser стал `CXml`, а callback'и интерфейса перешли с boost на FastDelegate. Andy дал КПК активное задание и
  цель (`g_active_task_id`), за которыми следует указатель на карте, информацию об оружии в HUD `GetBriefInfo`, полные
  иконки костюмов (`full_icon_name`) и камеру от третьего лица `CCameraLook2` за ключом `-psp` с автоприцеливанием по
  Shift; диалог настроек получил кнопки Default и откат по Cancel, конец игры стал обучающей последовательностью
  `game_over`, а главное меню — кнопкой Credits.
- **Мультиплеер** (Andy, Mad Max): в Artefact Hunt появился слот артефакта (`kb_artefact`), Andy сделал окно
  голосования (`UIVoteStatusWnd`), а Mad Max — переделанное голосование с `sv_vote_participants`, сообщение
  `M_UPDATE_OBJECTS` для разбиения больших пакетов обновлений, `hide_in_explosion` для взрывчатки и лаунчер
  Stalker_net, читающий `map_list.ltx` через xrCore. Andy пишет новое меню покупки (`CUIMpTradeWnd`,
  `UIMpItemsStoreWnd`) с вкладками, клавишами-ускорителями, пресетами F1–F4, быстрыми кнопками насадок и состоянием
  насадок, упакованным в индекс предмета, а за ним следуют цены по рангам. Импортированы исходники GameSpy SDK,
  CD-ключ переехал из реестра в `gsCDKey`, аутентификация перешла на `newauth`/`reauth`, появилась проверка патчей, а
  `DEMO_BUILD` получил собственный id GameSpy; повторяющиеся имена игроков получают суффиксы `_1`..`_99`, а костюмы —
  `bone_pass_bullet` для каждой кости.
- **ИИ и критические ранения** (Dima, Jim, Anton, Version): сталкеры накапливают критические ранения по частям тела
  (`critical_wound_*` в `m_stalker.ltx`, позже `critical_wound_weights` для каждого персонажа), а новый оператор
  планировщика добивает критически раненого врага (`action_kill_if_enemy_critically_wounded`); Anton тратит почти все
  свои check-in'ы на пороги и списки костей в `m_stalker.ltx`. Jim добавил монстрам `control_critical_wound`, сначала
  собаке, а в декабре кровосос, кабан, плоть и контролёр получили анимации критического попадания. Dima переделал
  менеджер анимаций сталкера на callback'и, выбор врага с суммируемыми штрафами и временем инерции, а вместе с Version
  — ментальное состояние для «октябрьской презентации»; сталкеры получили `crouch_type`, голосовые реакции на раненых
  или убитых врагов и `CStalkerActionKillEnemyIfPlayerOnThePath`.
- **Физика и рэгдоллы** (Slipch, Gray_wolf): Slipch дал рэгдоллам пошаговый `FlyTo`, исключил оболочки раненых
  сталкеров из столкновений с персонажами (`DoCharacterShellCollide`), заставил `TryPosition` двигать тело шагами ODE
  вместо телепортации и интерполирует разрушаемые оболочки в `UpdateCL`; шаг физики уменьшен вдвое, до 0.01.
  Gray_wolf, новичок, работает в `CCharacterPhysicsSupport` и конфигах актёра и сталкеров: проверка низкой позы
  раненого (сначала рамка корневой кости и луч, потом один луч от таза, `ph_character_have_wounded_state`), которая
  отменяет смертельный импульс, и трение умирающих тел для каждого контакта (`OnCharacterContactInDeath`).
- **Задания, тайники и лут** (Stohe, Aidhz, Horn, Tgm, Fangahra): Stohe переписывает `task_manager.script`
  (регистрация целей, статусы заданий, сохранение случайных заданий, `unregister_target()` 01-25), задания получили
  `prio` и ограничение времени (`m_TimeToComplete`), а Aidhz пишет большую часть `task_manager.ltx`: condlist'ы,
  награды и ключ `time` для каждого задания (86400 с, позже 259200 и 604800). `treasure_manager.script` от Stohe
  (12-06) вместе с Horn, Aidhz и Tgm разрастается до сотен тайников на всех уровнях с условиями по группировке, званию
  и вероятности, а метка на карте снимается, когда ящик опустел (`is_inv_box_empty`); `xr_box.script` от Fangahra
  наполняет физические ящики из `ph_box_generic.ltx` по группировке, уровню и сложности. Aidhz переписывает списки NO
  TRADE торговцев и 01-25 разрешает продавать 29 модифицированных предметов, Tgm наполняет `unique_items.ltx` и 01-24
  добавляет около 110 профилей `sim_test_NNN` для уровня `selo_face`, а портреты NPC переходят на именованные текстуры
  `ui_npc_u_*` (Fangahra, Tgm, Senex), причём Senex ещё и меняет патроны NPC.
- **Оружие и баланс** (Stohe, Horn, Yuriy, Aidhz): Stohe в октябре задаёт защиту костюмов и ценовые уровни артефактов
  1000/2500/5000, снижает `hit_power` 10-23 и ещё раз 12-20 (СВД 1.6 → 0.85, Гаусс 1.70 → 1.10, `blast_r` у Ф-1 12 →
  8) и 01-11 перебалансирует радиацию; Yuriy поднимает `hit_impulse` дробовиков 180 → 240 и перенастраивает гранаты.
  Horn настраивает смещения иконок глушителей, а 12-05 переделывает около 25 файлов `w_*.ltx` (Винторез 1.35 → 1.00,
  G36 1.20 → 0.67, `condition_shot_dec` урезан примерно втрое), а 01-24 Aidhz превращает `hit_power` в четыре
  значения, по-видимому по одному на уровень сложности, и ставит `fire_distance` в основном 50. Каждая правка оружия
  по-прежнему попадает в четыре копии конфигов.
- **Сюжет, тексты, погода и звук** (Fangahra, Stohe, Storm, Horn, Yuriy, Dk): Fangahra строит обучение для октябрьской
  презентации, добавляет `has_alife_info` и условия `npc_community`, `npc_rank` и `npc_profile`, переписывает диалоги
  Военных складов и даёт каждой концовке и каждому сну собственный ролик Theora в `ui_movies.xml`; Stohe пишет
  обучающую энциклопедию, цепочку подсказок Кордона `esc_tutorial.ltx` и английские тексты тайников, а Storm
  переписывает `character_desc_kishka.xml` в 29 check-in'ах. Horn пишет большую часть таблиц строк (`ui_st_other.xml`,
  описания карт, привязки клавиш, тексты заданий). Yuriy добавил `weather_radar.ltx`, погоду `mapscreen` и
  `weather_stancia.ltx` и настраивает прямоугольники карт КПК в `game_maps_single.ltx`, а Dk переделывает фоновые
  звуки, звуки актёра и монстров, голоса Монолита и громкость музыки уровней.

---

## Links / Ссылки

- [blender-xray](https://github.com/shibisty/blender-xray): X-Ray renderer museum in Blender / музей рендеров X-Ray в Blender
- [claude-commit-changer](https://github.com/shibisty/claude-commit-changer): the tool used to rewrite the commit messages / инструмент, которым переписаны сообщения коммитов
- [museum-notes](https://github.com/shibisty/xray-vss-archive/tree/museum-notes): method, build table, per-build texts / методика, таблица билдов, тексты билдов
- Source archive / исходный архив: [ixray-team/xray-vss-archive](https://github.com/ixray-team/xray-vss-archive)

[![Patreon](https://c5.patreon.com/external/logo/become_a_patron_button.png)](https://www.patreon.com/cw/shibisty)

If this project helps you, consider supporting its development on Patreon ❤️
