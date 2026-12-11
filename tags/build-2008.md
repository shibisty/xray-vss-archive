X-Ray 1.0 build 2008 (xrCore 2004-12-30)

[![Patreon](https://c5.patreon.com/external/logo/become_a_patron_button.png)](https://www.patreon.com/cw/shibisty)

Part of the X-Ray renderer museum / часть музея рендеров X-Ray:
[blender-xray](https://github.com/shibisty/blender-xray) — the original X-Ray renderers inside Blender
(оригинальные рендеры X-Ray внутри Blender). Commit messages and tags written with
[claude-commit-changer](https://github.com/shibisty/claude-commit-changer).

## English

Two weeks after build 1994, ending at the year-end break. The engine moves from fatal asserts to exceptions:
`XRAY_EXCEPTIONS` and `THROW` macros let script and AI errors be logged and survived instead of stopping the game.
The main menu is rebuilt in Lua with new game, load, save and multiplayer pages. Saves get screenshots, autosave
and new-game options, and an intro video plays at start-up. Unused NPC schemes are removed, and the remaining ones
move to configurable `xr_logic` schemes. An InstallShield installer with an MSDE database starts, and R1 and R2
get reworked wallmarks and better per-object lighting.
**Segment:** build-1994 → 2004-12-30 20:40 UTC, **993 check-ins**: Dima 122, Stohe 100, Zmey 84, Slipch 84,
Satan 73, Oles 67, Alexmx 67, Dandy 66, Yuriy 63, Andy 63, Jim 57, Mad Max 56, Sidorovych 36, Chugai 27, Prof 15,
Koan 7, Glory 6.
**Engine:** DirectX 9, `xrCore.dll`, `xrRender_R1.dll`, `xrRender_R2.dll`, `xrSound.dll`, `xrCDB.dll`,
`xrParticles.dll`, `xrNetServer.dll`, `xrLUA.dll`, `xrXMLParser.dll`, `xrSE_Factory.dll`, `xrCPU_Pipe.dll`,
`ode.dll`, with the Ogg Vorbis and OpenAL DLLs and the .NET `xrLauncher.dll`.
**Binaries checked:** ⚠️ the known "build 2008" archive is not build 2008. It holds build 2212's binaries
(linked 2005-01-22: `xrCore` 17:15 UTC, `XR_3DA.exe` 17:22, renderers 18:08–18:09, `xrGame` 18:37), byte for byte
the same as the 2212 archive. The only change is 6 bytes in `xrCore.dll`, where the build date "Jan 22 2005" was
replaced with "Dec 30 2004" so that the engine reports build 2008. The archive's file dates were set to match.
The DLLs contain strings from January 2005 check-ins up to 01-22, which confirms this. No binary of build 2008
itself is known, so the tag stays on Dima's 20:40 check-in, the last one of 2004-12-30. Nothing more was
committed until 2005-01-05.

### What appeared in this segment

- **Exceptions instead of fatal errors** (Dima, Oles): `xrCore.h` gets an exception policy (`XRAY_EXCEPTIONS`,
  `_HAS_EXCEPTIONS`), and the projects are built with exception handling. Lua errors are logged with a stack and
  thrown, and stalkers catch them and reset their brain. `THROW` macros replace asserts in the registries, the ini
  reader and the GOAP planner. The stats overlay shows "!" log lines in red.
- **Main menu, saves and video** (Satan, Andy, Dima): the Lua main menu gets pages for a new game with difficulty
  buttons, load and save dialogs and multiplayer find and create. Loading and saving go through console commands.
  Saves get screenshots, and there is an autosave with an on-screen notice and new-game options for A-Life. AVI
  playback gets an alpha channel and an intro video, and the server list gets its own list item.
- **NPC and level scripts** (Zmey, Stohe, Sidorovych, Chugai): about fifteen old NPC schemes are deleted, and
  combat, death, wounded, rest and helicopter hunter become shared `xr_logic` schemes. New schemes are a monster
  walker and rest and search gulag jobs. The death scheme records the killer, and news plays PDA sounds. The Escape
  trader, Garbage and Agroprom quests continue, and `level.add_call` gives scripts a condition and action queue.
- **Game objects and physics** (Slipch, Dandy, Jim): destroyable objects get immunities, sounds and particles, and
  cars can explode and keep their health in spawns (spawn version 93). Friction and air control are tuned, the
  actor restrictor becomes a cylinder, and items get `can_take` and `can_trade` flags. The bloodsucker's vampire
  attack gets camera and post-process effects, and there are switch objects with two animated states.
- **Rendering and sound** (Alexmx, Oles): R1 and R2 group wallmarks by shader and draw static ones in batches, and
  object lighting adds a sun term and attenuated dynamic lights. The device can run delegates in parallel, and 2D
  sounds follow the listener while culled sounds fade out.
- **Tools and installer** (Alexmx): an InstallShield setup with MSDE 2000 and a `sql_config` helper DLL starts.
  The editors get keyboard shortcuts from ini files and a scene summary with texture memory. Dima's side project
  "bge" grows an Othello engine with minimax search.

## Русский

Две недели после билда 1994, до новогоднего перерыва. Движок переходит с фатальных assert'ов на исключения:
макросы `XRAY_EXCEPTIONS` и `THROW` позволяют записывать ошибки скриптов и ИИ в лог и продолжать игру, а не
останавливать её. Главное меню пересобрано на Lua: новая игра, загрузка, сохранение и мультиплеер. У сохранений
появились скриншоты, автосохранение и параметры новой игры, при запуске проигрывается вступительное видео.
Неиспользуемые схемы NPC удалены, оставшиеся переведены на настраиваемые схемы `xr_logic`. Начат установщик
InstallShield с базой MSDE, а в R1 и R2 переработаны следы на стенах и освещение объектов.
**Сегмент:** build-1994 → 2004-12-30 20:40 UTC, **993 check-in'а**: Dima 122, Stohe 100, Zmey 84, Slipch 84,
Satan 73, Oles 67, Alexmx 67, Dandy 66, Yuriy 63, Andy 63, Jim 57, Mad Max 56, Sidorovych 36, Chugai 27, Prof 15,
Koan 7, Glory 6.
**Движок:** DirectX 9, `xrCore.dll`, `xrRender_R1.dll`, `xrRender_R2.dll`, `xrSound.dll`, `xrCDB.dll`,
`xrParticles.dll`, `xrNetServer.dll`, `xrLUA.dll`, `xrXMLParser.dll`, `xrSE_Factory.dll`, `xrCPU_Pipe.dll`,
`ode.dll`, DLL Ogg Vorbis и OpenAL и `xrLauncher.dll` на .NET.
**Сверено с бинарниками:** ⚠️ известный архив «build 2008» — это не билд 2008. В нём бинарники билда 2212
(слинкованы 2005-01-22: `xrCore` в 17:15 UTC, `XR_3DA.exe` в 17:22, рендеры в 18:08–18:09, `xrGame` в 18:37),
побайтно совпадающие с архивом 2212. Отличаются только 6 байт в `xrCore.dll`: дата сборки «Jan 22 2005» заменена
на «Dec 30 2004», чтобы движок показывал билд 2008. Даты файлов в архиве подогнаны под неё. В DLL есть строки из
check-in'ов января 2005 года, вплоть до 01-22, что это подтверждает. Бинарники самого билда 2008 неизвестны,
поэтому тег остаётся на check-in'е Dima в 20:40 — последнем 2004-12-30. Следующие check-in'ы — только 2005-01-05.

### Что появилось в этом сегменте

- **Исключения вместо фатальных ошибок** (Dima, Oles): в `xrCore.h` появилась политика исключений
  (`XRAY_EXCEPTIONS`, `_HAS_EXCEPTIONS`), проекты собираются с обработкой исключений. Ошибки Lua пишутся в лог со
  стеком и выбрасываются, а сталкеры перехватывают их и сбрасывают свой «мозг». Макросы `THROW` заменяют assert'ы в
  реестрах, чтении ini и GOAP-планировщике. Строки лога с «!» показываются в статистике красным.
- **Главное меню, сохранения и видео** (Satan, Andy, Dima): в меню на Lua появились страницы новой игры с кнопками
  сложности, диалоги загрузки и сохранения, поиск и создание сервера. Загрузка и сохранение идут через консольные
  команды. У сохранений есть скриншоты, есть автосохранение с надписью на экране и параметры новой игры для A-Life.
  Проигрывание AVI получило альфа-канал и вступительный ролик, у списка серверов появился свой элемент.
- **Скрипты NPC и уровней** (Zmey, Stohe, Sidorovych, Chugai): удалено около пятнадцати старых схем NPC, а бой,
  смерть, ранение, отдых и охота на вертолёт стали общими схемами `xr_logic`. Новые схемы — ходьба монстров и
  работы гулага «отдых» и «поиск». Схема смерти запоминает убийцу, новости играют звуки PDA. Продолжаются квесты
  торговца на Кордоне, Свалки и Агропрома, а `level.add_call` даёт скриптам очередь условий и действий.
- **Игровые объекты и физика** (Slipch, Dandy, Jim): у разрушаемых объектов появились иммунитеты, звуки и частицы,
  машины могут взрываться и хранят здоровье в спавне (версия спавна 93). Настроены трение и управление в воздухе,
  ограничитель актёра стал цилиндром, у предметов появились флаги `can_take` и `can_trade`. Вампирская атака
  кровососа получила эффекты камеры и постобработки, появились переключатели с двумя анимированными состояниями.
- **Рендер и звук** (Alexmx, Oles): R1 и R2 группируют следы на стенах по шейдерам и рисуют статические пачками,
  освещение объектов учитывает солнце и затухание динамических источников. Устройство может выполнять делегаты
  параллельно, 2D-звуки следуют за слушателем, а отсечённые звуки плавно затихают.
- **Инструменты и установщик** (Alexmx): начат установщик InstallShield с MSDE 2000 и вспомогательной DLL
  `sql_config`. В редакторах появились горячие клавиши из ini-файлов и сводка сцены с памятью текстур. В побочном
  проекте Dima «bge» растёт движок «Отелло» с поиском минимакс.

---

## Links / Ссылки

- [blender-xray](https://github.com/shibisty/blender-xray): X-Ray renderer museum in Blender / музей рендеров X-Ray в Blender
- [claude-commit-changer](https://github.com/shibisty/claude-commit-changer): the tool used to rewrite the commit messages / инструмент, которым переписаны сообщения коммитов
- [museum-notes](https://github.com/shibisty/xray-vss-archive/tree/museum-notes): method, build table, per-build texts / методика, таблица билдов, тексты билдов
- Source archive / исходный архив: [ixray-team/xray-vss-archive](https://github.com/ixray-team/xray-vss-archive)

[![Patreon](https://c5.patreon.com/external/logo/become_a_patron_button.png)](https://www.patreon.com/cw/shibisty)

If this project helps you, consider supporting its development on Patreon ❤️
