X-Ray 1.0 build 2212 (xrCore 2005-01-22)

[![Patreon](https://c5.patreon.com/external/logo/become_a_patron_button.png)](https://www.patreon.com/cw/shibisty)

Part of the X-Ray renderer museum / часть музея рендеров X-Ray:
[blender-xray](https://github.com/shibisty/blender-xray) — the original X-Ray renderers inside Blender
(оригинальные рендеры X-Ray внутри Blender). Commit messages and tags written with
[claude-commit-changer](https://github.com/shibisty/claude-commit-changer).

## English

Three weeks after build 2008, picking up after the New Year break on 2005-01-05. The Escape, Garbage and Agroprom
storylines grow with dialogs, quest items, an encyclopedia of about a hundred weapon, ammo and anomaly articles and
English string tables. R1 gets hardware occlusion queries, particles can update on a second thread, and Oles removes
the old AI code from `xrGame`. New weapons arrive: the BM-16 shotgun and the RG-6 grenade launcher. The game also
learns the mouse wheel, saves the state of Lua binders, and gets a stamina bar and a multiplayer game log.
**Segment:** build-2008 → 2005-01-22 17:14 UTC, **1222 check-ins**: Stohe 188, Dima 117, Prof 110, Oles 109,
Slipch 90, Mad Max 89, Andy 89, Alexmx 69, Sidorovych 66, Zmey 57, Chugai 56, Jim 55, Shyshkin 32, Satan 32,
Dandy 26, Glory 10, Lestat 9, Yuriy 8, Koan 6, Rainbow 4.
**Engine:** DirectX 9, `xrCore.dll`, `xrRender_R1.dll`, `xrRender_R2.dll`, `xrSound.dll`, `xrCDB.dll`,
`xrParticles.dll`, `xrNetServer.dll`, `xrLUA.dll`, `xrXMLParser.dll`, `xrSE_Factory.dll`, `xrCPU_Pipe.dll`,
`ode.dll`, with the Ogg Vorbis and OpenAL DLLs and the .NET `xrLauncher.dll`.
**Binaries checked:** `xrCore.dll` was linked on 2005-01-22 at 17:15 UTC, `XR_3DA.exe` at 17:22, `xrSE_Factory` at
17:26, `xrRender_R2` at 18:08, `xrRender_R1` at 18:09 and `xrGame` at 18:37. The original checkpoint, Stohe's 18:00
check-in, is 45 minutes after the core link, so the tag was moved to Stohe's 17:14 check-in, the last one before
17:15. Oles's 16:42 strings are in the binaries. His renderer edits at 17:15–17:16 and Andy's `xrGame` edit at 17:46
went into DLLs linked later. The same binaries, with a 6-byte date patch in `xrCore.dll`, are passed around as
"build 2008".

### What appeared in this segment

- **Story and content** (Stohe, Chugai, Sidorovych, Prof): the Escape tutorial, the Garbage Duty and bandit scenes
  and the Agroprom quests get dialogs, quest items and info portions. A new encyclopedia has about a hundred
  articles with photos, and weapon configs link to their articles. English string tables are translated and
  switched on. Blowouts throw out artefacts, there are new minefield and pre-dawn weather settings, and the Mi-24
  helicopter and monster attacks are retuned.
- **Lua and AI** (Zmey, Dima, Sidorovych): new schemes for monster death, trade with callbacks, military radio and
  hit reactions. Property evaluators get unique names, and patrol paths get Lua extrapolation callbacks. The game
  saves the state of script binders and smart terrains. Lua errors inside overridden methods no longer crash the
  game. Stalkers react to grenades and avoid danger locations, and the old A* and FSM AI code is deleted.
- **Weapons and actor** (Andy, Mad Max, Slipch): the BM-16 shotgun and the six-round RG-6 grenade launcher arrive,
  and shotguns load shell by shell. Rockets get a flight sound. The stamina bar moves into the stance icon, the
  mouse wheel works in the UI and multiplayer gets a game log window. The actor's physics box limits its velocity
  in a separate file, and physics objects play collision sounds.
- **Rendering** (Oles): R1 gets a pool of D3D9 occlusion queries for hardware occlusion of glows and objects, and
  particles can update in parallel (`mt_particles`). Object lighting smooths sun and hemisphere values, and LOD
  billboards get normals. Wallmark lifetime and GLOD thresholds become console settings, and `stat_memory` reports
  memory, Lua and texture use.
- **Tools** (Alexmx, Dima): `xr_string` replaces `std::string` in the editors and in luabind. The Level Editor
  builds LOD textures with normal maps and moves wallmarks, and the editors show model errors and use mailslots to
  tell the lock owner. `xrLC` gets `-nosun`. The InstallShield installer gains MDAC 2.8 and folder rights.

## Русский

Три недели после билда 2008, работа возобновилась после новогоднего перерыва 2005-01-05. Сюжеты Кордона, Свалки и
Агропрома прирастают диалогами, квестовыми предметами, энциклопедией примерно на сотню статей об оружии,
боеприпасах и аномалиях, а также английскими таблицами строк. В R1 появились аппаратные occlusion-запросы, частицы
могут обновляться во втором потоке, а Oles удаляет старый код ИИ из `xrGame`. Появилось новое оружие: двустволка
BM-16 и гранатомёт РГ-6. Ещё игра научилась работать с колёсиком мыши, сохраняет состояние биндеров на Lua, а также
получила шкалу выносливости и журнал игры в мультиплеере.
**Сегмент:** build-2008 → 2005-01-22 17:14 UTC, **1222 check-in'а**: Stohe 188, Dima 117, Prof 110, Oles 109,
Slipch 90, Mad Max 89, Andy 89, Alexmx 69, Sidorovych 66, Zmey 57, Chugai 56, Jim 55, Shyshkin 32, Satan 32,
Dandy 26, Glory 10, Lestat 9, Yuriy 8, Koan 6, Rainbow 4.
**Движок:** DirectX 9, `xrCore.dll`, `xrRender_R1.dll`, `xrRender_R2.dll`, `xrSound.dll`, `xrCDB.dll`,
`xrParticles.dll`, `xrNetServer.dll`, `xrLUA.dll`, `xrXMLParser.dll`, `xrSE_Factory.dll`, `xrCPU_Pipe.dll`,
`ode.dll`, DLL Ogg Vorbis и OpenAL и `xrLauncher.dll` на .NET.
**Сверено с бинарниками:** `xrCore.dll` слинкован 2005-01-22 в 17:15 UTC, `XR_3DA.exe` — в 17:22, `xrSE_Factory` — в
17:26, `xrRender_R2` — в 18:08, `xrRender_R1` — в 18:09, `xrGame` — в 18:37. Исходная контрольная точка, check-in Stohe
в 18:00, на 45 минут позже линковки ядра, поэтому тег перенесён на check-in Stohe в 17:14 — последний до 17:15.
Строки из правки Oles в 16:42 в бинарниках есть. Его правки рендера в 17:15–17:16 и правка Andy в `xrGame` в 17:46
попали в DLL, слинкованные позже. Те же бинарники с правкой 6 байт даты в `xrCore.dll` распространяются как
«билд 2008».

### Что появилось в этом сегменте

- **Сюжет и контент** (Stohe, Chugai, Sidorovych, Prof): обучение на Кордоне, сцены с «Долгом» и бандитами на
  Свалке и квесты Агропрома получили диалоги, квестовые предметы и info portion'ы. Новая энциклопедия содержит около
  сотни статей с фотографиями, конфиги оружия ссылаются на свои статьи. Английские таблицы строк переведены и
  включены. Выбросы выбрасывают артефакты, появились настройки минного поля и предрассветной погоды, перенастроены
  вертолёт Ми-24 и атаки монстров.
- **Lua и ИИ** (Zmey, Dima, Sidorovych): новые схемы — смерть монстра, торговля с колбэками, военное радио и реакция
  на попадания. У property evaluator'ов появились уникальные имена, у патрульных путей — колбэки экстраполяции на
  Lua. Игра сохраняет состояние скриптовых биндеров и smart terrain'ов. Ошибки Lua в переопределённых методах больше
  не роняют игру. Сталкеры реагируют на гранаты и обходят опасные места, а старый код ИИ на A* и FSM удалён.
- **Оружие и актёр** (Andy, Mad Max, Slipch): появились двустволка BM-16 и шестизарядный гранатомёт РГ-6, дробовики
  заряжаются по одному патрону. У ракет появился звук полёта. Шкала выносливости переехала в значок позы, колёсико
  мыши работает в интерфейсе, а в мультиплеере появилось окно журнала игры. Физическая коробка актёра ограничивает
  его скорость и вынесена в отдельный файл, физические объекты проигрывают звуки столкновений.
- **Рендер** (Oles): в R1 появился пул occlusion-запросов D3D9 для аппаратного отсечения glow и объектов, а частицы
  могут обновляться параллельно (`mt_particles`). Освещение объектов сглаживает значения солнца и полусферы, у
  LOD-билбордов появились нормали. Время жизни следов на стенах и пороги GLOD стали консольными настройками, а
  `stat_memory` показывает расход памяти, Lua и текстур.
- **Инструменты** (Alexmx, Dima): `xr_string` заменил `std::string` в редакторах и в luabind. Редактор уровней строит
  LOD-текстуры с картами нормалей и перемещает следы на стенах, а редакторы показывают ошибки моделей и через
  mailslot'ы сообщают владельцу блокировки. У `xrLC` появился ключ `-nosun`. Установщик InstallShield получил MDAC 2.8 и
  права на папку.

---

## Links / Ссылки

- [blender-xray](https://github.com/shibisty/blender-xray): X-Ray renderer museum in Blender / музей рендеров X-Ray в Blender
- [claude-commit-changer](https://github.com/shibisty/claude-commit-changer): the tool used to rewrite the commit messages / инструмент, которым переписаны сообщения коммитов
- [museum-notes](https://github.com/shibisty/xray-vss-archive/tree/museum-notes): method, build table, per-build texts / методика, таблица билдов, тексты билдов
- Source archive / исходный архив: [ixray-team/xray-vss-archive](https://github.com/ixray-team/xray-vss-archive)

[![Patreon](https://c5.patreon.com/external/logo/become_a_patron_button.png)](https://www.patreon.com/cw/shibisty)

If this project helps you, consider supporting its development on Patreon ❤️
