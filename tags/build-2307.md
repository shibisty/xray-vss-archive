X-Ray 1.0 build 2307 (xrCore 2005-10-25)

[![Patreon](https://c5.patreon.com/external/logo/become_a_patron_button.png)](https://www.patreon.com/cw/shibisty)

Part of the X-Ray renderer museum / часть музея рендеров X-Ray:
[blender-xray](https://github.com/shibisty/blender-xray) — the original X-Ray renderers inside Blender
(оригинальные рендеры X-Ray внутри Blender). Commit messages and tags written with
[claude-commit-changer](https://github.com/shibisty/claude-commit-changer).

## English

Ten weeks after build 2232. Oles, Andy and Dima bring LuaJIT into the tree as `xrLUA_JIT`, move the scripts to Lua
5.1 syntax and give the script engine an incremental garbage collector, while Alexmx builds a new `xrPlugins` set of
Maya, LightWave and 3ds Max exporters. The actor gets a visual memory of its own, monsters a psy dog with phantoms,
an anomaly detector and cover locking, and anomalies timed on/off cycles, no-gravity and teleport zones. Multiplayer
gets renamed ranks, item limits per rank, a speech menu, a warm-up countdown and recorded network demos, and the
writers fill per-level character files with generated names and start Yantar, AES, Sarcofag and Dead City. New
names appear: Fangahra writes the Yantar scientist dialogs and the Bar ecologist rescue, Storm the `gulag_kishka`
scripts, and Justin_summers balances `weapons_mp.ltx`.
**Segment:** build-2232 → 2005-10-25 09:57 UTC, **4082 check-ins**: Stohe 356, Krondor 314, Andy 267, Fangahra 266,
Haron 258, Jim 257, Yuriy 250, Alexmx 244, Prof 242, Slipch 227, Sidorovych 175, Gkhola 159, Chugai 159, Dima 119,
Version 112, Mad Max 108, Koan 105, Satan 99, Oles 98, E1 87, Mustdie 64, Glory 31, Shyshkin 24, Storm 18,
Justin_summers 17, Rainbow 14, Dk 7, Vovan 5.
**Engine:** DirectX 9, `xrCore.dll`, `xrRender_R1.dll`, `xrRender_R2.dll`, `xrSound.dll`, `xrCDB.dll`,
`xrParticles.dll`, `xrNetServer.dll`, `xrLUA.dll`, `xrXMLParser.dll`, `xrSE_Factory.dll`, `xrCPU_Pipe.dll`,
`ode.dll`, `xrGameSpy.dll`, `theora.dll` (Ogg Theora video), the null device `D3D9-Null.dll`, the dedicated server
`Stalker_net.exe` and `xrStatisticConvert.exe`, with the Ogg Vorbis and OpenAL DLLs; this archive also has the
Borland editor DLLs, the .NET `xrLauncher.dll` and the Lua script debugger IDE `xrScriptDbgIde.exe` (built
2005-09-13).
**Binaries checked:** a genuine 7z archive whose file dates equal the link times (UTC+2). `xrCDB`, `xrSound` and
`xrParticles` were linked on 2005-10-25 at 09:52 UTC, `XR_3DA.exe` and `xrCPU_Pipe` at 09:53, `xrRender_R2` at
09:56, `xrRender_R1` at 09:57, `xrGame` at 10:11, and `xrCore`, `xrLUA`, `xrSE_Factory` and `xrAI` last, at 10:14;
`xrGameSpy.dll` is still the one from July 27. The tag was moved from Oles's 15:31 check-in to Stohe's 09:57 script
check-in, the last one before the 10:14 core link; between 09:52 and 10:14 nothing else was checked in. The only
later string hit, Oles's 12:02 `"strdup"`, is a DEBUG-only memory tag that also occurs in the C runtime, so it
proves nothing.

### What appeared in this segment

- **Multiplayer** (Mad Max, Satan, Gkhola, Justin_summers): ranks are renamed Novice, Experienced, Veteran and
  Legend, Legend unlocks the Gauss rifle and the RPG-7, `CRestrictions` limits item counts per rank, and
  `rank_diff_exp_bonus` scales experience by the ranks of shooter and victim. Satan adds a speech menu
  (`CUISpeechMenu`, `mp_st_speechmenu.xml`), reworked team and skin selectors and the `CUIMapInfo` window, and Mad
  Max a deathmatch warm-up countdown (`net_srv_warmuptime`), headshot particles, radiation damage in multiplayer and
  network demo recording with `-tdemo` (`Level_network_Demo.cpp`). `NET_PacketSizeLimit` goes from 16384 to 4096
  and then 8192.
- **Lua and scripting** (Oles, Andy, Dima, Version): Andy imports `xrLUA_JIT`, a LuaJIT variant of `xrLUA` with
  DynASM, Coco coroutines and a `-nojit` switch. The Lua state allocates through `xr_realloc`, `CLevel::script_gc()`
  runs an incremental GC every frame (`mt_script_gc`), and the scripts move to Lua 5.1: `version.isLua51`, `pairs()`
  loops and `...` varargs. Lua also gets `create_ini_file`, `app_ready()`, `set_const_force`, camera effectors,
  post-process effectors (`postprocess.script`) and `CPhraseDialog`, and the script debugger shows watches as strings.
- **Engine core** (Oles, Alexmx, Version, Mad Max): xrCore timing moves to `CPU::GetCLK()` and QPC, `xrDebug` gets a
  crash handler hook, `xr_shared.h` adds refcounted shared containers, and `xr_alloc<T>`, the `-memo` switch and a
  reworked leak dump serve memory debugging. `CFileWriter` can open files exclusively, `PatternMatch` is exported,
  `xrCompress` writes `.xrp` volumes of up to 1 GB, levels can have a loading logo, and the `ref_sound` wrappers
  verify the sound lock (`i_locked()`). Spawn version goes from 104 to 109.
- **Rendering and environment** (Oles, Alexmx, Prof, Andy): R2 gets a post-process phase with
  `r2_sun_lumscale_amb`, anisotropic filtering in the G-buffer pass and lens flares in the bloom phase. R1 and R2
  draw the skeleton LOD of small dynamic objects, `IRenderable` allocates render data lazily, and the lightmap
  colour gives way to sky and hemisphere colours. `CEnvironment` is split into three files, weather gains the
  `mrachno`, fog, surge and Pripyat sets and the "stancia" thunderbolts, and Andy's `CUIVideoPlayerWnd` plays Theora
  video while the actor sleeps.
- **Tools** (Alexmx): `xrPlugins` collects Maya exporters up to Maya 7.0, LightWave exporters and shaders and 3ds
  Max 6 projects, with the editor mesh code compiled into them. ETools gains an OGG encoder and a `CDB::Collector`
  API, and xrLC writes a build quality (`XRLC_quality`) into the level header, skipping CFORM simplification and
  implicit lighting in draft builds.
- **AI and monsters** (Dima, Jim, Chugai): `CActorMemory` gives the actor a visual memory, used by the binoculars
  and to hide unseen enemy map spots. Patrol paths are written into the spawn by `CPatrolPathStorage` in xrAI. Jim
  adds the psy dog with phantoms and a psy aura, `CAnomalyDetector`, `CMonsterCoverManager` with squad cover
  locking, attack-camp states, a reworked `CControlJump` and the pseudo-giant's threaten control. Stalkers load
  their voices from a per-character prefix, and Chugai builds the Yantar psy antenna (`sr_psy_antenna.script`).
- **Weapons, vehicles and zones** (Yuriy, Slipch, Andy, Prof, Glory): Yuriy adds and tunes the Kamaz, UAZ, Niva,
  TR13 and Mi-24 configs in hundreds of check-ins, and `CCar` explodes into `CPHDestroyable` parts. Slipch adds
  `CNoGravityZone`, collision damage factors and the IKAN arm solver sources. Andy gives zones timed on/off and
  accumulate/awake phases and stalkers per-bone armour (`SBoneProtections`), with directional hit markers. The LR300
  gets an M203, the FN2000 is built up, and hit immunities move to `immunities_sect` sections.
- **Story and characters** (Krondor, Haron, Fangahra, Stohe, Sidorovych, Koan, Storm): characters split into
  per-level `character_desc_*.xml` files with generated names and `<snd_config>` voice sets. Fangahra writes the
  Yantar scientist and psy helmet dialogs, Haron the Pripyat waves, `dream.script` and the first Dead City jail,
  Krondor the Escape update and the Sarcofag, Sidorovych the `xr_patrol.script` patrol scheme, Stohe
  `dialog_manager.script` and AES texts, and Storm `gulag_kishka`. The 1830-line `game.ltx` is split into six files.

## Русский

Десять недель после билда 2232. Oles, Andy и Dima вводят в дерево LuaJIT как `xrLUA_JIT`, переводят скрипты на
синтаксис Lua 5.1 и дают скриптовому движку инкрементальный сборщик мусора, а Alexmx собирает новый набор
экспортёров `xrPlugins` для Maya, LightWave и 3ds Max. Актёр получил собственную зрительную память, монстры — пси-пса
с фантомами, детектор аномалий и занятие укрытий, а аномалии — циклы включения и выключения, зоны невесомости и
телепорты. В мультиплеере звания переименованы, появились лимиты предметов по званиям, меню фраз, отсчёт разминки и
запись сетевых демо, а сценаристы заполняют поуровневые файлы персонажей генерируемыми именами и начинают Янтарь,
АЭС, Саркофаг и Мёртвый город. Появились новые имена: Fangahra пишет диалоги учёного на Янтаре и спасение эколога в
Баре, Storm — скрипты `gulag_kishka`, а Justin_summers балансирует `weapons_mp.ltx`.
**Сегмент:** build-2232 → 2005-10-25 09:57 UTC, **4082 check-in'а**: Stohe 356, Krondor 314, Andy 267, Fangahra 266,
Haron 258, Jim 257, Yuriy 250, Alexmx 244, Prof 242, Slipch 227, Sidorovych 175, Gkhola 159, Chugai 159, Dima 119,
Version 112, Mad Max 108, Koan 105, Satan 99, Oles 98, E1 87, Mustdie 64, Glory 31, Shyshkin 24, Storm 18,
Justin_summers 17, Rainbow 14, Dk 7, Vovan 5.
**Движок:** DirectX 9, `xrCore.dll`, `xrRender_R1.dll`, `xrRender_R2.dll`, `xrSound.dll`, `xrCDB.dll`,
`xrParticles.dll`, `xrNetServer.dll`, `xrLUA.dll`, `xrXMLParser.dll`, `xrSE_Factory.dll`, `xrCPU_Pipe.dll`,
`ode.dll`, `xrGameSpy.dll`, `theora.dll` (видео Ogg Theora), пустое устройство `D3D9-Null.dll`, выделенный сервер
`Stalker_net.exe` и `xrStatisticConvert.exe`, DLL Ogg Vorbis и OpenAL; в этом архиве есть также DLL редакторов на
Borland, `xrLauncher.dll` на .NET и IDE отладчика скриптов Lua `xrScriptDbgIde.exe` (собрана 2005-09-13).
**Сверено с бинарниками:** настоящий архив 7z, даты файлов совпадают со временем линковки (UTC+2). `xrCDB`,
`xrSound` и `xrParticles` слинкованы 2005-10-25 в 09:52 UTC, `XR_3DA.exe` и `xrCPU_Pipe` — в 09:53, `xrRender_R2` —
в 09:56, `xrRender_R1` — в 09:57, `xrGame` — в 10:11, и последними, в 10:14, — `xrCore`, `xrLUA`, `xrSE_Factory` и
`xrAI`; `xrGameSpy.dll` всё ещё от 27 июля. Тег перенесён с check-in'а Oles в 15:31 на check-in Stohe со скриптом в
09:57 — последний до линковки ядра в 10:14; между 09:52 и 10:14 больше ничего не регистрировалось. Единственное
более позднее совпадение строки, `"strdup"` из check-in'а Oles в 12:02, — метка памяти только для DEBUG, которая
встречается и в библиотеке времени выполнения C, так что она ничего не доказывает.

### Что появилось в этом сегменте

- **Мультиплеер** (Mad Max, Satan, Gkhola, Justin_summers): звания переименованы в Novice, Experienced, Veteran и
  Legend, Legend открывает винтовку Гаусса и РПГ-7, `CRestrictions` ограничивает число предметов по званию, а
  `rank_diff_exp_bonus` масштабирует опыт по званиям стрелка и жертвы. Satan добавил меню фраз (`CUISpeechMenu`,
  `mp_st_speechmenu.xml`), переделанные окна выбора команды и скина и окно `CUIMapInfo`, а Mad Max — отсчёт
  разминки в deathmatch (`net_srv_warmuptime`), частицы при попадании в голову, урон от радиации в мультиплеере и
  запись сетевых демо по `-tdemo` (`Level_network_Demo.cpp`). `NET_PacketSizeLimit` уменьшен с 16384 до 4096, а
  затем поднят до 8192.
- **Lua и скрипты** (Oles, Andy, Dima, Version): Andy импортировал `xrLUA_JIT` — вариант `xrLUA` на LuaJIT с
  DynASM, сопрограммами Coco и ключом `-nojit`. Состояние Lua выделяет память через `xr_realloc`,
  `CLevel::script_gc()` запускает инкрементальную сборку мусора каждый кадр (`mt_script_gc`), а скрипты переходят на
  Lua 5.1: `version.isLua51`, циклы через `pairs()` и переменные аргументы `...`. В Lua появились также
  `create_ini_file`, `app_ready()`, `set_const_force`, эффекторы камеры, эффекторы постобработки
  (`postprocess.script`) и `CPhraseDialog`, а отладчик скриптов показывает значения наблюдаемых выражений строками.
- **Ядро движка** (Oles, Alexmx, Version, Mad Max): замер времени в xrCore перешёл на `CPU::GetCLK()` и QPC,
  `xrDebug` получил перехватчик аварий, `xr_shared.h` добавил разделяемые контейнеры со счётчиком ссылок, а
  `xr_alloc<T>`, ключ `-memo` и переделанный дамп утечек служат отладке памяти. `CFileWriter` умеет открывать файлы
  монопольно, `PatternMatch` экспортирован, `xrCompress` пишет тома `.xrp` до 1 ГБ, у уровней может быть логотип
  загрузки, а обёртки `ref_sound` проверяют блокировку звука (`i_locked()`). Версия спавна выросла со 104 до 109.
- **Рендер и окружение** (Oles, Alexmx, Prof, Andy): R2 получил фазу постобработки с `r2_sun_lumscale_amb`,
  анизотропную фильтрацию в проходе G-буфера и блики линз в фазе bloom. R1 и R2 рисуют LOD скелета для мелких
  динамических объектов, `IRenderable` выделяет данные рендера по требованию, а цвет лайтмапа уступил место цветам
  неба и полусферы. `CEnvironment` разделён на три файла, погода получила наборы `mrachno`, туман, выброс и Припять
  и молнии «stancia», а `CUIVideoPlayerWnd` от Andy проигрывает видео Theora, пока актёр спит.
- **Инструменты** (Alexmx): в `xrPlugins` собраны экспортёры для Maya вплоть до Maya 7.0, экспортёры и шейдеры
  LightWave и проекты для 3ds Max 6, в которые компилируется код мешей редактора. ETools получил кодировщик OGG и
  API `CDB::Collector`, а xrLC записывает качество сборки (`XRLC_quality`) в заголовок уровня и в черновых сборках
  пропускает упрощение CFORM и неявное освещение.
- **ИИ и монстры** (Dima, Jim, Chugai): `CActorMemory` даёт актёру зрительную память, которой пользуются бинокль и
  скрытие невидимых врагов на карте. Пути патрулей записываются в спавн через `CPatrolPathStorage` в xrAI. Jim
  добавил пси-пса с фантомами и пси-аурой, `CAnomalyDetector`, `CMonsterCoverManager` с занятием укрытий отрядом,
  состояния атаки из засады, переделанный `CControlJump` и управление угрозой у псевдогиганта. Сталкеры загружают
  голоса по префиксу персонажа, а Chugai строит пси-антенну Янтаря (`sr_psy_antenna.script`).
- **Оружие, техника и аномалии** (Yuriy, Slipch, Andy, Prof, Glory): Yuriy добавил и в сотнях check-in'ов
  настроил конфиги КамАЗа, УАЗа, Нивы, TR13 и Ми-24, а `CCar` разлетается на части `CPHDestroyable`. Slipch добавил
  `CNoGravityZone`, коэффициенты урона от столкновений и исходники решателя руки IKAN. Andy дал аномалиям циклы
  включения и выключения и фазы накопления и пробуждения, а сталкерам — броню по костям (`SBoneProtections`) и
  направленные маркеры попаданий. LR300 получил M203, собран новый FN2000, а иммунитеты к попаданиям переехали в
  секции `immunities_sect`.
- **Сюжет и персонажи** (Krondor, Haron, Fangahra, Stohe, Sidorovych, Koan, Storm): персонажи разнесены по
  поуровневым файлам `character_desc_*.xml` с генерируемыми именами и наборами голосов `<snd_config>`. Fangahra
  пишет диалоги учёного и пси-шлемов на Янтаре, Haron — волны Припяти, `dream.script` и первую тюрьму Мёртвого
  города, Krondor — обновление Кордона и Саркофаг, Sidorovych — схему патрулей `xr_patrol.script`, Stohe —
  `dialog_manager.script` и тексты АЭС, а Storm — `gulag_kishka`. `game.ltx` на 1830 строк разделён на шесть файлов.

---

## Links / Ссылки

- [blender-xray](https://github.com/shibisty/blender-xray): X-Ray renderer museum in Blender / музей рендеров X-Ray в Blender
- [claude-commit-changer](https://github.com/shibisty/claude-commit-changer): the tool used to rewrite the commit messages / инструмент, которым переписаны сообщения коммитов
- [museum-notes](https://github.com/shibisty/xray-vss-archive/tree/museum-notes): method, build table, per-build texts / методика, таблица билдов, тексты билдов
- Source archive / исходный архив: [ixray-team/xray-vss-archive](https://github.com/ixray-team/xray-vss-archive)

[![Patreon](https://c5.patreon.com/external/logo/become_a_patron_button.png)](https://www.patreon.com/cw/shibisty)

If this project helps you, consider supporting its development on Patreon ❤️
