X-Ray 1.0 build 1964 (xrCore 2004-11-16)

[![Patreon](https://c5.patreon.com/external/logo/become_a_patron_button.png)](https://www.patreon.com/cw/shibisty)

Part of the X-Ray renderer museum / часть музея рендеров X-Ray:
[blender-xray](https://github.com/shibisty/blender-xray) — the original X-Ray renderers inside Blender
(оригинальные рендеры X-Ray внутри Blender). Commit messages and tags written with
[claude-commit-changer](https://github.com/shibisty/claude-commit-changer).

## English

Four weeks after build 1936. Satan and Andy build the menus in Lua: main menu, new game, options, and save and load
dialogs that list files through a new script file-system API. The game gets autosave, pause and a Lua-visible
game time. Cars get damage, explosions and a dashboard with a speedometer and tachometer, and the cat monster
arrives. Progressive meshes move to sliding windows in OGF and level files, wall marks stick to skeletons, and R2
tries filtered sun light and an emulation of ATI R4xx cards. Multiplayer gets bans, map rotation, voting and
friendly indicators.
**Segment:** build-1936 → 2004-11-16 14:05 UTC, **1894 check-ins**: Satan 373, Dandy 182, Oles 179, Dima 151,
Andy 151, Jim 146, Slipch 142, Rainbow 117, Mad Max 110, Yuriy 85, Alexmx 80, Version 76, Stohe 48, Prof 21,
Zmey 10, Vortex 10, Sidorovych 7, Jon 2, Chugai 2, Lestat 1, Koan 1.
**Engine:** DirectX 9, `xrCore.dll`, `xrRender_R1.dll`, `xrRender_R2.dll`, `xrSound.dll`, `xrCDB.dll`,
`xrParticles.dll`, `xrNetServer.dll`, `xrLUA.dll`, `xrXMLParser.dll`, `xrSE_Factory.dll`, `xrCPU_Pipe.dll`,
`ode.dll`, with the Ogg Vorbis and OpenAL DLLs and the .NET `xrLauncher.dll`.
**Binaries checked:** `xrLUA` and `xrSE_Factory` were linked on 2004-11-16 at 14:16–14:17 UTC, the core DLLs
(`xrCore`, `xrCDB`, `xrSound`) at 14:45–14:46, `XR_3DA.exe` and `ode` at 14:46, `xrGame` at 16:25 and both
renderers at 16:27. The original checkpoint, Prof's 17:33 check-in, is almost three hours after the core link, so
the tag was moved to Slipch's 14:05 check-in, the last one before 14:45. None of the strings added later that
afternoon (Dandy's goodwill keys, Oles's `particle-clip`, Andy's `-dpack`) are in the binaries.

### What appeared in this segment

- **Lua menus** (Satan, Andy): the save, load, main menu, new game and options dialogs are written in Lua over
  hundreds of small check-ins. A file-system API for scripts lists, sorts, copies and renames files, the console
  and a game time class are exported to Lua, and list windows get two-column items and selection messages.
- **Game flow** (Dima, Andy, Oles): A-Life autosaves on a configurable interval, quick save and sleeping wait
  until the actor is ready to save, and a `pause` command freezes the device timers. Screenshots get modes for
  JPEG, cube maps and save-game thumbnails, and the spawn builder can place the actor on a chosen start level.
- **Vehicles** (Slipch, Satan): cars take collision damage per bone, lose doors and wheels, smoke and explode,
  and their state is saved per door and wheel. A car panel shows health, speed and engine revs, and braking and
  the gearbox are reworked.
- **Rendering** (Oles, Alexmx): sliding-window progressive meshes are stored in OGF chunks and in levels, and
  both renderers compute LOD from screen area. Wall marks are split into static and skeleton marks, and bullets
  leave marks on characters. R2 gets a global material override, filtered sun light, separate near and far sun
  passes, an environment-map model blender and an `-r4xx` mode that emulates ATI R4xx hardware; it no longer
  requires hardware shadow maps but needs 256 pixel-shader instructions. Rainbow tunes the weather presets in
  dozens of check-ins.
- **Multiplayer** (Mad Max, Andy): servers keep a ban list in `banned.ltx`, rotate maps, freeze recently used
  respawn points, hold votes and draw indicators over friendly players. The knife is free and equipped by
  default.
- **Characters, monsters and A-Life** (Dandy, Jim, Dima, Stohe): relations are rebuilt around community ids,
  ranks and eight reputation levels, and a "zombied" community appears. The cat monster gets jumps and jump
  attacks, monsters get a melee checker and an event manager, and stalkers track needs for food, medkits and
  ammo. Spawn versions go from 85 to 90 and add dynamic restrictions, the actor's vehicle and PDA data.

## Русский

Четыре недели после билда 1936. Satan и Andy собирают меню на Lua: главное меню, новая игра, настройки и диалоги
сохранения и загрузки, которые получают список файлов через новый API файловой системы для скриптов. В игре
появились автосохранение, пауза и игровое время, доступное из Lua. Машины получили повреждения, взрывы и приборную
панель со спидометром и тахометром, появился монстр кот. Прогрессивные меши перешли на скользящие окна в файлах OGF
и уровней, следы попаданий остаются на скелетах, а в R2 опробованы фильтрованный солнечный свет и эмуляция карт
ATI R4xx. В мультиплеере появились баны, ротация карт, голосования и индикаторы союзников.
**Сегмент:** build-1936 → 2004-11-16 14:05 UTC, **1894 check-in'а**: Satan 373, Dandy 182, Oles 179, Dima 151,
Andy 151, Jim 146, Slipch 142, Rainbow 117, Mad Max 110, Yuriy 85, Alexmx 80, Version 76, Stohe 48, Prof 21,
Zmey 10, Vortex 10, Sidorovych 7, Jon 2, Chugai 2, Lestat 1, Koan 1.
**Движок:** DirectX 9, `xrCore.dll`, `xrRender_R1.dll`, `xrRender_R2.dll`, `xrSound.dll`, `xrCDB.dll`,
`xrParticles.dll`, `xrNetServer.dll`, `xrLUA.dll`, `xrXMLParser.dll`, `xrSE_Factory.dll`, `xrCPU_Pipe.dll`,
`ode.dll`, DLL Ogg Vorbis и OpenAL и `xrLauncher.dll` на .NET.
**Сверено с бинарниками:** `xrLUA` и `xrSE_Factory` слинкованы 2004-11-16 в 14:16–14:17 UTC, DLL ядра (`xrCore`,
`xrCDB`, `xrSound`) — в 14:45–14:46, `XR_3DA.exe` и `ode` — в 14:46, `xrGame` — в 16:25, оба рендера — в 16:27.
Исходная контрольная точка, check-in Prof в 17:33, почти на три часа позже линковки ядра, поэтому тег перенесён на
check-in Slipch в 14:05 — последний до 14:45. Строк, добавленных позже в тот же день (ключи goodwill от Dandy,
`particle-clip` от Oles, `-dpack` от Andy), в бинарниках нет.

### Что появилось в этом сегменте

- **Меню на Lua** (Satan, Andy): диалоги сохранения, загрузки, главного меню, новой игры и настроек написаны на Lua
  в сотнях мелких check-in'ов. API файловой системы для скриптов умеет получать списки, сортировать, копировать и
  переименовывать файлы, в Lua экспортированы консоль и класс игрового времени, а у окон-списков появились
  двухколоночные элементы и сообщения о выборе.
- **Ход игры** (Dima, Andy, Oles): A-Life автоматически сохраняет игру с настраиваемым интервалом, быстрое
  сохранение и сон ждут, пока актёр готов к сохранению, а команда `pause` останавливает таймеры устройства. У
  скриншотов появились режимы JPEG, кубических карт и миниатюр сохранений, а сборщик спавна может поставить актёра
  на выбранный стартовый уровень.
- **Транспорт** (Slipch, Satan): машины получают урон от столкновений по костям, теряют двери и колёса, дымят и
  взрываются, а их состояние сохраняется для каждой двери и колеса. Панель машины показывает здоровье, скорость и
  обороты двигателя, торможение и коробка передач переделаны.
- **Рендер** (Oles, Alexmx): прогрессивные меши со скользящими окнами хранятся в чанках OGF и в уровнях, а оба
  рендера вычисляют LOD по площади на экране. Следы попаданий разделены на статические и скелетные, пули оставляют
  следы на персонажах. В R2 появились глобальная подмена материала, фильтрованный солнечный свет, раздельные
  ближний и дальний проходы солнца, блендер моделей с картой окружения и режим `-r4xx`, эмулирующий железо ATI
  R4xx; аппаратные карты теней больше не обязательны, но нужны 256 инструкций пиксельного шейдера. Rainbow
  настраивает пресеты погоды в десятках check-in'ов.
- **Мультиплеер** (Mad Max, Andy): серверы хранят список банов в `banned.ltx`, меняют карты по ротации,
  замораживают недавно использованные точки возрождения, проводят голосования и рисуют индикаторы над союзниками.
  Нож бесплатный и выдаётся по умолчанию.
- **Персонажи, монстры и A-Life** (Dandy, Jim, Dima, Stohe): отношения перестроены вокруг идентификаторов
  группировок, рангов и восьми уровней репутации, появилась группировка «зомбированные». Кот получил прыжки и
  атаки в прыжке, у монстров появились проверка ближнего боя и менеджер событий, а сталкеры отслеживают
  потребности в еде, аптечках и патронах. Версия спавна прошла от 85 до 90 и добавила динамические ограничения,
  транспорт актёра и данные PDA.

---

## Links / Ссылки

- [blender-xray](https://github.com/shibisty/blender-xray): X-Ray renderer museum in Blender / музей рендеров X-Ray в Blender
- [claude-commit-changer](https://github.com/shibisty/claude-commit-changer): the tool used to rewrite the commit messages / инструмент, которым переписаны сообщения коммитов
- [museum-notes](https://github.com/shibisty/xray-vss-archive/tree/museum-notes): method, build table, per-build texts / методика, таблица билдов, тексты билдов
- Source archive / исходный архив: [ixray-team/xray-vss-archive](https://github.com/ixray-team/xray-vss-archive)

[![Patreon](https://c5.patreon.com/external/logo/become_a_patron_button.png)](https://www.patreon.com/cw/shibisty)

If this project helps you, consider supporting its development on Patreon ❤️
