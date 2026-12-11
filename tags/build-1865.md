X-Ray 1.0 build 1865 (xrCore 2004-08-09)

[![Patreon](https://c5.patreon.com/external/logo/become_a_patron_button.png)](https://www.patreon.com/cw/shibisty)

Part of the X-Ray renderer museum / часть музея рендеров X-Ray:
[blender-xray](https://github.com/shibisty/blender-xray) — the original X-Ray renderers inside Blender
(оригинальные рендеры X-Ray внутри Blender). Commit messages and tags written with
[claude-commit-changer](https://github.com/shibisty/claude-commit-changer).

## English

Six and a half weeks after build 1850. Level designers now build much of the game in Lua. Stalker schemes,
job-based camps (gulags) and the Escape, Bar and Agroprom scripts grow fast. `xrSE_Factory` becomes a real DLL
boundary that the Level Editor loads at run time, and server entities can be defined and edited from Lua. The
file system moves into `xrCore`, and `xrQSlim` mesh simplification appears. Dialogs, info portions, the
encyclopedia and string tables load from XML by index, and the poltergeist and zombie get their own monster
classes.
**Segment:** build-1850 → 2004-08-09 15:06 UTC, **2929 check-ins**: Dima 524, Stohe 321, Vortex 267, Jon 234,
Dandy 233, Jim 214, Alexmx 207, Sidorovych 181, Slipch 166, Andy 122, Mad Max 119, Oles 112, Chugai 99, Zmey 64,
Koan 29, Prof 14, Gkhola 12, Glory 8, Manowar 2, Yuriy 1.
**Engine:** DirectX 9, `xrCore.dll`, `xrRender_R1.dll`, `xrRender_R2.dll`, `xrSound.dll`, `xrCDB.dll`,
`xrParticles.dll`, `xrNetServer.dll`, `xrLUA.dll`, `xrXMLParser.dll`, `xrSE_Factory.dll`, `ode.dll`, with the
Ogg Vorbis and OpenAL DLLs.
**Binaries checked:** the core DLLs (`xrCore`, `xrCDB`, `xrLUA`, `xrSound`) were linked on 2004-08-09 at
16:03 UTC, `ode` at 16:04, `XR_3DA.exe` at 16:06, `xrRender_R1` at 16:08, `xrRender_R2` at 16:11 and `xrGame` at
16:12. The original checkpoint, Dandy's 15:06 check-in, is 57 minutes before the core link, and nothing was
committed until the next morning (08-10 06:09), so the tag was kept.

### What appeared in this segment

- **Lua level scripting** (Stohe, Jon, Sidorovych, Chugai, Zmey): new stalker schemes include state (body
  postures), robbers, report, talker, scientist, sniper, chaser, ambush, bandit and bodyguard. The gulag script
  hands out prioritised jobs (guard, patrol, sleeper, follower) to members of a faction. Escape gets raids,
  patrols, the dog Bobik, creaking-sound zones and a novice weapon quest. Monster behaviour is also tried in Lua.
- **Scripted entities and game types** (Dima, Andy): server entities can be written in Lua, with saved state and
  editor properties of every type, and test entities exercise them all. Game types are registered from Lua, and
  a Lua deathmatch is tried. The CTF, assault and Counter-Strike-style modes are dropped.
- **Server entity factory** (Dima, Alexmx): `xrSE_Factory` exports `create_entity` and `destroy_entity`, and the
  Level Editor loads it with `LoadLibrary`. Entities get interfaces for saving and loading, a script version
  and Lua-exported property helpers. Generic loader, saver, cloner and comparer templates replace hand-written
  serialization.
- **Core and tools** (Oles, Alexmx, Dima): the file system moves from a short-lived `xrFS` module into `xrCore`,
  which gets a `-nocache` switch. `xrQSlim` is ported from QSlim, and the DXT tool moves to the 2003 NVIDIA
  library with parallax height maps. A profiler for AI timers is added, FastDelegate and TinyXML are imported,
  and a Visual Studio 2005 conversion is tried and reverted.
- **Dialogs, PDA and UI** (Dandy, Vortex): dialogs, info portions and encyclopedia articles load by index from
  several XML files, and the first string tables appear with Russian and German text. The PDA, maps, inventory and
  trade windows are redesigned, and HUD captions are added for multiplayer.
- **Monsters** (Jim): the poltergeist gets invisibility driven by an energy value, fireballs and telekinesis.
  The controller gets a psy aura with telepathic hits, and the zombie becomes a monster class with its own
  attacks.
- **Physics, rendering and network** (Slipch, Oles, Mad Max): physics shells are exported to Lua, islands get
  size limits, and destroyed corpses are swapped for crash models. Vegetation sways with the weather wind, and
  sun shadow maps are prototyped in TestBed. Remote actors are interpolated with splines, and zones can be
  switched off over the network.

## Русский

Шесть с половиной недель после билда 1850. Дизайнеры уровней теперь собирают значительную часть игры на Lua.
Быстро растут схемы сталкеров, лагеря с работами (гулаги) и скрипты Кордона, Бара и Агропрома. `xrSE_Factory`
становится настоящей границей DLL, которую редактор уровней загружает во время работы, а серверные сущности
можно описывать и редактировать из Lua. Файловая система переехала в `xrCore`, появилось упрощение мешей
`xrQSlim`. Диалоги, info portion'ы, энциклопедия и таблицы строк грузятся из XML по индексу, а у полтергейста и
зомби появились собственные классы монстров.
**Сегмент:** build-1850 → 2004-08-09 15:06 UTC, **2929 check-in'ов**: Dima 524, Stohe 321, Vortex 267, Jon 234,
Dandy 233, Jim 214, Alexmx 207, Sidorovych 181, Slipch 166, Andy 122, Mad Max 119, Oles 112, Chugai 99, Zmey 64,
Koan 29, Prof 14, Gkhola 12, Glory 8, Manowar 2, Yuriy 1.
**Движок:** DirectX 9, `xrCore.dll`, `xrRender_R1.dll`, `xrRender_R2.dll`, `xrSound.dll`, `xrCDB.dll`,
`xrParticles.dll`, `xrNetServer.dll`, `xrLUA.dll`, `xrXMLParser.dll`, `xrSE_Factory.dll`, `ode.dll` и DLL Ogg
Vorbis и OpenAL.
**Сверено с бинарниками:** DLL ядра (`xrCore`, `xrCDB`, `xrLUA`, `xrSound`) слинкованы 2004-08-09 в 16:03 UTC,
`ode` — в 16:04, `XR_3DA.exe` — в 16:06, `xrRender_R1` — в 16:08, `xrRender_R2` — в 16:11, `xrGame` — в 16:12.
Исходная контрольная точка, check-in Dandy в 15:06, на 57 минут раньше линковки ядра, а следующие правки
появились только утром (10.08 в 06:09), поэтому тег оставлен на месте.

### Что появилось в этом сегменте

- **Скрипты уровней на Lua** (Stohe, Jon, Sidorovych, Chugai, Zmey): новые схемы сталкеров — состояния тела,
  грабители, доклад, разговор, учёный, снайпер, преследователь, засада, бандиты и телохранитель. Скрипт гулага
  раздаёт членам группировки работы по приоритету (охрана, патруль, сон, сопровождение). На Кордоне появились
  рейды, патрули, пёс Бобик, зоны со скрипом и квест с оружием для новичка. Поведение монстров тоже пробуют
  писать на Lua.
- **Скриптовые сущности и режимы игры** (Dima, Andy): серверные сущности можно писать на Lua, с сохраняемым
  состоянием и свойствами в редакторе любых типов, и тестовые сущности проверяют их все. Режимы игры
  регистрируются из Lua, опробован deathmatch на Lua. Режимы CTF, assault и в духе Counter-Strike убраны.
- **Фабрика серверных сущностей** (Dima, Alexmx): `xrSE_Factory` экспортирует `create_entity` и
  `destroy_entity`, а редактор уровней загружает её через `LoadLibrary`. У сущностей появились интерфейсы
  сохранения и загрузки, версия скрипта и экспортированные в Lua помощники свойств. Обобщённые шаблоны загрузки,
  сохранения, клонирования и сравнения заменили ручную сериализацию.
- **Ядро и инструменты** (Oles, Alexmx, Dima): файловая система переехала из недолго жившего модуля `xrFS` в
  `xrCore`, у которого появился ключ `-nocache`. `xrQSlim` портирован из QSlim, инструмент DXT переведён на
  библиотеку NVIDIA 2003 года с картами высот для параллакса. Добавлен профайлер таймеров ИИ, импортированы
  FastDelegate и TinyXML, переход на Visual Studio 2005 опробован и откачен.
- **Диалоги, PDA и интерфейс** (Dandy, Vortex): диалоги, info portion'ы и статьи энциклопедии грузятся по индексу
  из нескольких XML-файлов, появились первые таблицы строк с русским и немецким текстом. Переделаны окна PDA,
  карт, инвентаря и торговли, для мультиплеера добавлены надписи на HUD.
- **Монстры** (Jim): полтергейст получил невидимость, зависящую от запаса энергии, огненные шары и телекинез. У
  контролёра появилась пси-аура с телепатическими ударами, а зомби стал отдельным классом монстра со своими
  атаками.
- **Физика, рендер и сеть** (Slipch, Oles, Mad Max): физические оболочки экспортированы в Lua, у островов
  появились ограничения размера, а уничтоженные трупы заменяются моделями разорванного тела. Растительность
  качается от ветра погоды, в TestBed опробованы карты теней от солнца. Удалённые актёры интерполируются
  сплайнами, а зоны можно выключать по сети.

---

## Links / Ссылки

- [blender-xray](https://github.com/shibisty/blender-xray): X-Ray renderer museum in Blender / музей рендеров X-Ray в Blender
- [claude-commit-changer](https://github.com/shibisty/claude-commit-changer): the tool used to rewrite the commit messages / инструмент, которым переписаны сообщения коммитов
- [museum-notes](https://github.com/shibisty/xray-vss-archive/tree/museum-notes): method, build table, per-build texts / методика, таблица билдов, тексты билдов
- Source archive / исходный архив: [ixray-team/xray-vss-archive](https://github.com/ixray-team/xray-vss-archive)

[![Patreon](https://c5.patreon.com/external/logo/become_a_patron_button.png)](https://www.patreon.com/cw/shibisty)

If this project helps you, consider supporting its development on Patreon ❤️
