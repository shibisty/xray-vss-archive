X-Ray 1.0 build 1935 (xrCore 2004-10-18)

[![Patreon](https://c5.patreon.com/external/logo/become_a_patron_button.png)](https://www.patreon.com/cw/shibisty)

Part of the X-Ray renderer museum / часть музея рендеров X-Ray:
[blender-xray](https://github.com/shibisty/blender-xray) — the original X-Ray renderers inside Blender
(оригинальные рендеры X-Ray внутри Blender). Commit messages and tags written with
[claude-commit-changer](https://github.com/shibisty/claude-commit-changer).

## English

Ten days after build 1925. A-Life gets smart terrains, a surge schedule, offline movement flags and a relation
registry, and `xrAI` builds the game spawn from per-level constructors. R2 gets a near cascade for sun shadows,
sky environment maps and hemisphere lightmaps from `xrLC`. The launcher gets render, sound and benchmark pages,
and the server gets passwords, kicking and level changes. NPC data is split into per-faction character files with
ranks, and monster configs get per-bone damage tables.
**Segment:** build-1925 → 2004-10-18 14:29 UTC, **676 check-ins**: Dima 81, Stohe 72, Dandy 72, Lestat 66, Oles 63,
Slipch 48, Vortex 46, Mad Max 40, Prof 37, Jim 37, Andy 33, Zmey 21, Alexmx 18, Sidorovych 16, Jon 10, Yuriy 6,
Chugai 5, Koan 3, Glory 2.
**Engine:** DirectX 9, `xrCore.dll`, `xrRender_R1.dll`, `xrRender_R2.dll`, `xrSound.dll`, `xrCDB.dll`,
`xrParticles.dll`, `xrNetServer.dll`, `xrLUA.dll`, `xrXMLParser.dll`, `xrSE_Factory.dll`, `xrCPU_Pipe.dll`,
`ode.dll`, with the Ogg Vorbis and OpenAL DLLs and the .NET `xrLauncher.dll`.
**Binaries checked:** the archive was repacked later and mixes builds. Only `xrCore` is from the build day: it was
linked on 2004-10-18 at 14:30 UTC. The other DLLs are older: `xrCDB`, `xrLUA` and `ode` from 10-14 15:49–15:50,
`xrSound` and `XR_3DA.exe` from 10-14 16:11, the renderers from 10-14 16:48 and `xrGame` from 10-16 14:06. The
original checkpoint, Dima's 16:53 check-in, is after the core link, so the tag was moved to Dandy's 14:29
check-in, 67 seconds before it. As expected, none of the 10-18 strings are in the older DLLs.

### What appeared in this segment

- **A-Life** (Dima): smart terrains appear as a server entity with a Lua class that holds touching monsters
  offline for a while. Surges come every 96 game hours and call an `on_surge` hook on entities. Objects get a "no
  move in offline" flag, traders keep a per-person relation table, and stalkers get A-Life task actions. `xrAI`
  builds the game spawn from per-level constructors and writes it in chunks, and objects can be teleported.
- **R2 renderer** (Oles): sun shadows get a clipped receiver box, a separate near cascade and separate depth bias
  settings for near and far. `xrLC` writes a second hemisphere lightmap that R2 samples, and the sky gets small
  environment cube maps, made by a new "Make Small" button in the image editor. Trees render as dynamic visuals.
- **Launcher and multiplayer** (Andy, Mad Max): the .NET launcher gets render and sound pages and a benchmark
  results form, and a constant-FPS mode makes demo playback repeatable. The server gets session passwords,
  friendly fire, kicking and player lists, and can change level and game type; its console commands are renamed
  to `sv_*`.
- **Characters and factions** (Stohe, Dandy, Prof): character descriptions split into files for stalkers,
  soldiers, Duty, Freedom, Monolith, killers and ecologists, with novice to master ranks. A community class
  appears, outfits are reworked and immunities move into `immunities.ltx`.
- **UI** (Vortex): the PDA gets actor statistics, a stalker ranking tab and job items, and task objectives link to
  encyclopedia articles.
- **Monsters and scripts** (Lestat, Jim, Zmey, Jon, Sidorovych): monster configs move to per-monster files with
  per-bone damage tables and a separate wound block. Monster states move to the new movement API, and the snork
  gets animations and jumping. New Lua schemes include an assassin, a dramatic ambush scene, a raid on Garbage and
  zone managers for sleeping troops and campers.

## Русский

Десять дней после билда 1925. В A-Life появились smart terrain'ы, расписание выбросов, флаги перемещения в
офлайне и реестр отношений, а `xrAI` собирает игровой спавн из конструкторов отдельных уровней. В R2 появились
ближний каскад солнечных теней, карты окружения неба и лайтмапы освещения от полусферы из `xrLC`. В лаунчере
появились страницы рендера, звука и бенчмарка, а сервер получил пароли, кик и смену уровня. Данные NPC разнесены
по файлам персонажей для группировок с рангами, а конфиги монстров получили таблицы урона по костям.
**Сегмент:** build-1925 → 2004-10-18 14:29 UTC, **676 check-in'ов**: Dima 81, Stohe 72, Dandy 72, Lestat 66,
Oles 63, Slipch 48, Vortex 46, Mad Max 40, Prof 37, Jim 37, Andy 33, Zmey 21, Alexmx 18, Sidorovych 16, Jon 10,
Yuriy 6, Chugai 5, Koan 3, Glory 2.
**Движок:** DirectX 9, `xrCore.dll`, `xrRender_R1.dll`, `xrRender_R2.dll`, `xrSound.dll`, `xrCDB.dll`,
`xrParticles.dll`, `xrNetServer.dll`, `xrLUA.dll`, `xrXMLParser.dll`, `xrSE_Factory.dll`, `xrCPU_Pipe.dll`,
`ode.dll`, DLL Ogg Vorbis и OpenAL и `xrLauncher.dll` на .NET.
**Сверено с бинарниками:** архив перепакован позже и смешивает сборки. Только `xrCore` относится к дню билда: он
слинкован 2004-10-18 в 14:30 UTC. Остальные DLL старше: `xrCDB`, `xrLUA` и `ode` — от 14.10 15:49–15:50,
`xrSound` и `XR_3DA.exe` — от 14.10 16:11, рендеры — от 14.10 16:48, `xrGame` — от 16.10 14:06. Исходная
контрольная точка, check-in Dima в 16:53, позже линковки ядра, поэтому тег перенесён на check-in Dandy в 14:29,
за 67 секунд до неё. Как и ожидалось, строк из правок 18.10 в более старых DLL нет.

### Что появилось в этом сегменте

- **A-Life** (Dima): smart terrain'ы появились как серверная сущность с классом на Lua, который на время держит
  попавших в него монстров в офлайне. Выбросы идут каждые 96 игровых часов и вызывают у сущностей обработчик
  `on_surge`. У объектов появился флаг «не двигаться в офлайне», у торговцев — таблица отношений к каждому
  персонажу, у сталкеров — действия A-Life для заданий. `xrAI` собирает игровой спавн из конструкторов уровней и
  пишет его по чанкам, а объекты можно телепортировать.
- **Рендер R2** (Oles): солнечные тени получили обрезанный объём приёмников, отдельный ближний каскад и отдельные
  настройки смещения глубины для ближних и дальних теней. `xrLC` пишет вторую лайтмапу освещения от полусферы,
  которую читает R2, а у неба появились уменьшенные кубические карты окружения, которые делает новая кнопка «Make
  Small» в редакторе изображений. Деревья рисуются как динамические визуалы.
- **Лаунчер и мультиплеер** (Andy, Mad Max): в лаунчере на .NET появились страницы рендера и звука и форма
  результатов бенчмарка, а режим постоянного FPS делает воспроизведение демо повторяемым. Сервер получил пароли
  сессий, огонь по своим, кик и список игроков и умеет менять уровень и режим игры; его консольные команды
  переименованы в `sv_*`.
- **Персонажи и группировки** (Stohe, Dandy, Prof): описания персонажей разнесены по файлам для сталкеров,
  военных, «Долга», «Свободы», «Монолита», наёмников и экологов, с рангами от новичка до мастера. Появился класс
  группировки, костюмы переработаны, а иммунитеты вынесены в `immunities.ltx`.
- **Интерфейс** (Vortex): в PDA появились статистика актёра, вкладка рейтинга сталкеров и элементы работ, а цели
  заданий ссылаются на статьи энциклопедии.
- **Монстры и скрипты** (Lestat, Jim, Zmey, Jon, Sidorovych): конфиги монстров разнесены по отдельным файлам с
  таблицами урона по костям и отдельным блоком ранений. Состояния монстров переведены на новый API движения, а
  снорк получил анимации и прыжки. Новые схемы на Lua — наёмный убийца, драматическая сцена засады, рейд на
  Свалке и менеджеры зон для спящих отрядов и засадных монстров.

---

## Links / Ссылки

- [blender-xray](https://github.com/shibisty/blender-xray): X-Ray renderer museum in Blender / музей рендеров X-Ray в Blender
- [claude-commit-changer](https://github.com/shibisty/claude-commit-changer): the tool used to rewrite the commit messages / инструмент, которым переписаны сообщения коммитов
- [museum-notes](https://github.com/shibisty/xray-vss-archive/tree/museum-notes): method, build table, per-build texts / методика, таблица билдов, тексты билдов
- Source archive / исходный архив: [ixray-team/xray-vss-archive](https://github.com/ixray-team/xray-vss-archive)

[![Patreon](https://c5.patreon.com/external/logo/become_a_patron_button.png)](https://www.patreon.com/cw/shibisty)

If this project helps you, consider supporting its development on Patreon ❤️
