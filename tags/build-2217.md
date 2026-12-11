X-Ray 1.0 build 2217 (xrCore 2005-07-27)

[![Patreon](https://c5.patreon.com/external/logo/become_a_patron_button.png)](https://www.patreon.com/cw/shibisty)

Part of the X-Ray renderer museum / часть музея рендеров X-Ray:
[blender-xray](https://github.com/shibisty/blender-xray) — the original X-Ray renderers inside Blender
(оригинальные рендеры X-Ray внутри Blender). Commit messages and tags written with
[claude-commit-changer](https://github.com/shibisty/claude-commit-changer).

## English

Three months after build 2215. Multiplayer grows a GameSpy server browser, a menu built in Lua, weapon usage
statistics and a text console for the dedicated server. Stalkers get a danger manager and a debug HUD, monsters a
shared control framework for jumps and run attacks, and the PDA a task manager and an events screen. Alexmx brings
Ogg Theora video textures and reworks the sound handles and the file locator, while Oles writes a Lua profiler.
Vehicles return with a mounted machine gun, a car weapon and the ZAZ and BTR configs. New names appear: Haron
scripts Dark Valley and physics objects, Gkhola balances multiplayer prices and weapons, and E1 tunes ragdolls.
**Segment:** build-2215 → 2005-07-27 07:58 UTC, **4756 check-ins**: Andy 510, Stohe 470, Haron 382, Slipch 335,
Sidorovych 298, Mad Max 280, Krondor 277, Alexmx 245, Jim 229, Yuriy 224, Oles 205, Dima 196, Rainbow 164, Satan 146,
Version 142, Chugai 142, Prof 117, Shyshkin 101, Koan 93, Lestat 50, Gkhola 44, E1 37, Glory 35, Mustdie 12, Zmey 7,
Dk 7, Anton 4, Vovan 2, Dimitry 2.
**Engine:** DirectX 9, `xrCore.dll`, `xrRender_R1.dll`, `xrRender_R2.dll`, `xrSound.dll`, `xrCDB.dll`,
`xrParticles.dll`, `xrNetServer.dll`, `xrLUA.dll`, `xrXMLParser.dll`, `xrSE_Factory.dll`, `xrCPU_Pipe.dll`,
`ode.dll`, `xrGameSpy.dll`, `theora.dll` (Ogg Theora video), the null device `D3D9-Null.dll`, the dedicated server
`Stalker_net.exe` and `xrStatisticConvert.exe`, with the Ogg Vorbis and OpenAL DLLs.
**Binaries checked:** a genuine 7z archive whose file dates match the PE link times (UTC+2). `xrSE_Factory` was
linked on 2005-07-27 at 07:31 UTC, `xrCore.dll` at 08:35 (with `xrCDB`, `xrLUA`, `xrSound` and `xrGameSpy`),
`Stalker_net.exe` and `xrAI` at 08:36, `XR_3DA.exe`, `xrRender_R2` and `xrCPU_Pipe` at 08:37, `xrRender_R1` at
08:39, `xrGame` at 08:52 and `xrLC` at 08:56. Slipch's 07:59 check-in to `Car.cpp` (the `power_neutral_factor`
setting, read in release code) is not in `xrGame.dll`, so the sources were taken before 07:59. The tag was moved
from Andy's 17:43 check-in to Gkhola's 07:58 config check-in, the last one before that; the check-ins between 07:59
and the core link touch only configs and scripts.

### What appeared in this segment

- **Multiplayer** (Mad Max, Satan, Gkhola): weapon usage statistics (`WeaponUsageStatistic`) are collected per team
  and saved as binary `.wus` files (`sv_statistic_collect`, `sv_statistic_save_auto`), read by the new
  `xrStatisticConvert`. The `xrGameSpy` project feeds `CServerList` (game name "stalkersc") with player lists,
  password and dedicated icons. The menu is built from XML in Lua through `CScriptXmlInit`, with `CUIMapList` and
  `maprot_list.ltx`, a CD-key box `CUICDkey` and a dedicated-server launch. Items get the `mp_` prefix in
  `weapons_mp.ltx`, and `M_PLAYER_FIRE` ends spawn invincibility on the first shot.
- **Engine core** (Mad Max, Alexmx, Oles, Version): `-dedicated` opens a windowed text console (`Text_Console.cpp`)
  over a fuller `xrD3D9-Null`. ltx sections inherit from one or more parents (`[section]:a,b`), FastDelegate 1.5
  replaces the old header, and objects are prefetched from `Config/prefetch/`. The file locator gets `PatternMatch`
  masks and a separate `fsfactory.ltx` for `xrSE_Factory`. `pure_relcase` drops released objects from feel lists,
  and `mt_ai_vision` moves monster visibility onto `Device.seqParallel`. Spawn version goes from 101 to 104.
- **Rendering and video** (Oles, Alexmx): R1 and R2 cross-fade two LOD billboard facets, count draw calls by
  category in `R_statistics`, and replace `-newtc` with `-skinw`. `CKinematics::Visibility_Update` skips skinned
  parts with no visible bones, and `CDB::TRI` gains `suppress_shadows` and `suppress_wm` bits. `xrTheora_Stream`
  plays `.ogm` video as textures. Weather gets wind gusts, thunderbolt collections and ambient sound sets.
- **Sound** (Alexmx): `CLevelSoundManager` plays level static sounds and per-level music (`music_tracks`). Sounds get
  `is_2D()`, a deferred fading stop and `play_no_feedback`, and `ref_sound` holds a refcounted `ref_sound_data_ptr`,
  migrated across about 35 `xrGame` files. Bullets whine as they fly past (`whine_sounds`).
- **AI** (Dima, Stohe, Jim): stalkers react to dangers (`CDangerObject`, `danger_object` and `best_danger()` in Lua,
  `xr_danger.script`) and gain a debug HUD in `ai_stalker_debug.cpp`, with Alt+click to take control of an NPC.
  Dima adds a precise level path manager. Monster jumps move into `CControlJump` and `CControlManagerCustom`, with
  rotation jumps, the bloodsucker's run attack, `monster_type` indoor/outdoor and weak/normal/strong variants.
- **Lua tools and NPC states** (Oles, Dima, Stohe): `profiler.script` is built on `debug.sethook` with a C++
  `profile_timer`, Lua gets `time_global()` and a `story_ids` enum from `game.ltx`. The state manager adds
  `state_mgr_animation_list.script`, campfire stories, and attachable bread, vodka, guitar and harmonica, and
  `sr_light` switches NPC torches by zone.
- **Vehicles, weapons and physics** (Andy, Slipch, Yuriy, Chugai, Haron): the stationary `CWeaponStatMgun` and the
  car-mounted `CarWeapon` arrive, and `CCar` gets gear switching and per-wheel collision parameters for the new
  `veh_zaz_u_01.ltx` and `veh_btr_u_01.ltx`, tuned in hundreds of check-ins. `heli_combat.script` drives helicopter
  attacks. Weapons get `fire_modes`, explosive bullets, silencer factors and `sprint_allowed`.
- **PDA and story** (Andy, Satan, Haron, Krondor, Sidorovych, Stohe): `CGameTaskManager` saves tasks with objective
  states, the PDA gets an events screen (`CUIEventsWnd`, `CUITaskItem`) with map zoom tools, and task markers move
  into `tasks_*.xml`. The actor gets a followers panel and commands. Dark Valley gets the escort quest and
  `ph_gate.script`, the Bar an arena and `gulag_escape.script`, and Pripyat and the "aes" level their first dialogs.

## Русский

Три месяца после билда 2215. Мультиплеер получил браузер серверов GameSpy, меню на Lua, статистику использования
оружия и текстовую консоль для выделенного сервера. У сталкеров появились менеджер опасностей и отладочный HUD, у
монстров — общий каркас управления для прыжков и атак с разбега, у КПК — менеджер заданий и экран событий. Alexmx
добавил видеотекстуры Ogg Theora и переделал звуковые дескрипторы и файловый локатор, а Oles написал профайлер Lua.
Вернулась техника: стационарный пулемёт, оружие на машине и конфиги ЗАЗ и БТР. Появились новые имена: Haron пишет
скрипты Тёмной долины и физических объектов, Gkhola балансирует цены и оружие мультиплеера, а E1 настраивает ragdoll.
**Сегмент:** build-2215 → 2005-07-27 07:58 UTC, **4756 check-in'ов**: Andy 510, Stohe 470, Haron 382, Slipch 335,
Sidorovych 298, Mad Max 280, Krondor 277, Alexmx 245, Jim 229, Yuriy 224, Oles 205, Dima 196, Rainbow 164, Satan 146,
Version 142, Chugai 142, Prof 117, Shyshkin 101, Koan 93, Lestat 50, Gkhola 44, E1 37, Glory 35, Mustdie 12, Zmey 7,
Dk 7, Anton 4, Vovan 2, Dimitry 2.
**Движок:** DirectX 9, `xrCore.dll`, `xrRender_R1.dll`, `xrRender_R2.dll`, `xrSound.dll`, `xrCDB.dll`,
`xrParticles.dll`, `xrNetServer.dll`, `xrLUA.dll`, `xrXMLParser.dll`, `xrSE_Factory.dll`, `xrCPU_Pipe.dll`,
`ode.dll`, `xrGameSpy.dll`, `theora.dll` (видео Ogg Theora), пустое устройство `D3D9-Null.dll`, выделенный сервер
`Stalker_net.exe` и `xrStatisticConvert.exe`, DLL Ogg Vorbis и OpenAL.
**Сверено с бинарниками:** настоящий архив 7z, даты файлов совпадают со временем линковки в PE (UTC+2).
`xrSE_Factory` слинкован 2005-07-27 в 07:31 UTC, `xrCore.dll` — в 08:35 (вместе с `xrCDB`, `xrLUA`, `xrSound` и
`xrGameSpy`), `Stalker_net.exe` и `xrAI` — в 08:36, `XR_3DA.exe`, `xrRender_R2` и `xrCPU_Pipe` — в 08:37,
`xrRender_R1` — в 08:39, `xrGame` — в 08:52, `xrLC` — в 08:56. Check-in'а Slipch в `Car.cpp` от 07:59 (параметр
`power_neutral_factor`, читаемый в релизном коде) в `xrGame.dll` нет, значит исходники взяты до 07:59. Тег перенесён
с check-in'а Andy в 17:43 на check-in Gkhola с конфигами в 07:58 — последний до этого момента; check-in'ы между 07:59
и линковкой ядра затрагивают только конфиги и скрипты.

### Что появилось в этом сегменте

- **Мультиплеер** (Mad Max, Satan, Gkhola): статистика использования оружия (`WeaponUsageStatistic`) собирается по
  командам и сохраняется в двоичные файлы `.wus` (`sv_statistic_collect`, `sv_statistic_save_auto`), которые
  читает новый `xrStatisticConvert`. Проект `xrGameSpy` наполняет `CServerList` (имя игры "stalkersc") списками
  игроков и значками пароля и выделенного сервера. Меню строится из XML в Lua через `CScriptXmlInit`, с
  `CUIMapList` и `maprot_list.ltx`, полем CD-ключа `CUICDkey` и запуском выделенного сервера. Предметы получили
  префикс `mp_` в `weapons_mp.ltx`, а `M_PLAYER_FIRE` снимает неуязвимость после появления при первом выстреле.
- **Ядро движка** (Mad Max, Alexmx, Oles, Version): с `-dedicated` открывается оконная текстовая консоль
  (`Text_Console.cpp`) поверх доработанного `xrD3D9-Null`. Секции ltx наследуются от одного или нескольких
  родителей (`[section]:a,b`), FastDelegate 1.5 заменил старый заголовок, объекты заранее загружаются по
  `Config/prefetch/`. Файловый локатор получил маски `PatternMatch` и отдельный `fsfactory.ltx` для
  `xrSE_Factory`. `pure_relcase` убирает освобождённые объекты из списков feel, а `mt_ai_vision` переносит
  видимость монстров в `Device.seqParallel`. Версия спавна выросла со 101 до 104.
- **Рендер и видео** (Oles, Alexmx): R1 и R2 плавно смешивают две грани LOD-билбордов, считают вызовы отрисовки
  по категориям в `R_statistics` и заменяют `-newtc` на `-skinw`. `CKinematics::Visibility_Update` пропускает
  части скинированных моделей без видимых костей, а `CDB::TRI` получил биты `suppress_shadows` и `suppress_wm`.
  `xrTheora_Stream` проигрывает видео `.ogm` как текстуры. Погода получила порывы ветра, наборы молний и наборы
  фоновых звуков.
- **Звук** (Alexmx): `CLevelSoundManager` проигрывает статические звуки уровня и музыку уровня (`music_tracks`). У
  звуков появились `is_2D()`, отложенная остановка с затуханием и `play_no_feedback`, а `ref_sound` хранит
  `ref_sound_data_ptr` со счётчиком ссылок, на который переведены около 35 файлов `xrGame`. Пролетающие пули
  свистят (`whine_sounds`).
- **ИИ** (Dima, Stohe, Jim): сталкеры реагируют на опасности (`CDangerObject`, `danger_object` и `best_danger()` в
  Lua, `xr_danger.script`) и получили отладочный HUD в `ai_stalker_debug.cpp` с перехватом управления NPC по
  Alt+щелчку. Dima добавил точный менеджер путей по уровню. Прыжки монстров переехали в `CControlJump` и
  `CControlManagerCustom`, появились прыжки с разворотом, атака кровососа с разбега, `monster_type` для помещений
  и улицы и варианты weak/normal/strong.
- **Инструменты Lua и состояния NPC** (Oles, Dima, Stohe): `profiler.script` построен на `debug.sethook` с
  таймером `profile_timer` на C++, в Lua появились `time_global()` и перечисление `story_ids` из `game.ltx`.
  Менеджер состояний получил `state_mgr_animation_list.script`, истории у костра и навесные хлеб, водку, гитару и
  губную гармошку, а `sr_light` включает фонари NPC по зонам.
- **Техника, оружие и физика** (Andy, Slipch, Yuriy, Chugai, Haron): появились стационарный `CWeaponStatMgun` и
  оружие на машине `CarWeapon`, `CCar` получил переключение передач и параметры столкновений для каждого колеса
  для новых `veh_zaz_u_01.ltx` и `veh_btr_u_01.ltx`, настроенных в сотнях check-in'ов. `heli_combat.script`
  управляет атаками вертолёта. Оружие получило `fire_modes`, разрывные пули, коэффициенты глушителя и
  `sprint_allowed`.
- **КПК и сюжет** (Andy, Satan, Haron, Krondor, Sidorovych, Stohe): `CGameTaskManager` сохраняет задания с
  состояниями целей, в КПК появился экран событий (`CUIEventsWnd`, `CUITaskItem`) с инструментами масштаба карты,
  а метки заданий переехали в `tasks_*.xml`. У актёра появились панель напарников и команды им. Тёмная долина
  получила квест сопровождения и `ph_gate.script`, Бар — арену и `gulag_escape.script`, а Припять и уровень «aes» —
  первые диалоги.

---

## Links / Ссылки

- [blender-xray](https://github.com/shibisty/blender-xray): X-Ray renderer museum in Blender / музей рендеров X-Ray в Blender
- [claude-commit-changer](https://github.com/shibisty/claude-commit-changer): the tool used to rewrite the commit messages / инструмент, которым переписаны сообщения коммитов
- [museum-notes](https://github.com/shibisty/xray-vss-archive/tree/museum-notes): method, build table, per-build texts / методика, таблица билдов, тексты билдов
- Source archive / исходный архив: [ixray-team/xray-vss-archive](https://github.com/ixray-team/xray-vss-archive)

[![Patreon](https://c5.patreon.com/external/logo/become_a_patron_button.png)](https://www.patreon.com/cw/shibisty)

If this project helps you, consider supporting its development on Patreon ❤️
