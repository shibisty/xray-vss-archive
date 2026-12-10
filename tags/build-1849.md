X-Ray 1.0 build 1849 (xrCore 2004-02-24)

[![Patreon](https://c5.patreon.com/external/logo/become_a_patron_button.png)](https://www.patreon.com/cw/shibisty)

Part of the X-Ray renderer museum / часть музея рендеров X-Ray:
[blender-xray](https://github.com/shibisty/blender-xray) — the original X-Ray renderers inside Blender
(оригинальные рендеры X-Ray внутри Blender). Commit messages and tags written with
[claude-commit-changer](https://github.com/shibisty/claude-commit-changer).

## English

Five days after build 1844. Multiplayer rounds wait until every client has loaded the level. Vehicles get a
common base class shared by the car and the helicopter. Skinning gets SSE and 3DNow! paths, and particles
take an explicit time step. Anomaly detectors beep per zone type, and Dima starts a GOAP state manager.
**Segment:** build-1844 → 2004-02-24 08:38 UTC, **352 check-ins**: Dima 65, Dandy 47, Slipch 44, Jim 35,
Sidorovych 33, Rainbow 29, Oles 22, Koan 22, Prof 18, Alexmx 11, Mad Max 10, Zmey 8, Manowar 8.
**Engine:** DirectX 9, `xrCore.dll`, `xrRender_R1.dll`, `xrRender_R2.dll`, `xrSound.dll`, `xrCDB.dll`,
`ParticleDLL.dll`, `xrCPU_Pipe.dll`, `xrLUA.dll`, `xrXMLParser.dll`, with the Ogg Vorbis DLLs.
**Binaries checked:** three archives hold two links of build 1849. Archives 2 and 3 have the core linked on
2004-02-23 at 23:38 UTC (renderers and exe 23:39–23:40, `xrGame` 02-24 08:23). Archive 1 has the core linked on
02-24 at 09:48 UTC (renderers 09:50, `xrGame` 09:51). Both cores have the `__DATE__` "Feb 24 2004", because the
team worked in UTC+2. The original checkpoint (14:39 UTC) is after both, so the tag was moved to the last
check-in before the later link: Dima's 08:38 server workaround marked "For 24.02.2004 only!". That marker is a
`#pragma todo`, so it cannot be seen in the binary, and Dima removed it at 10:00.

### What appeared in this segment

- **Multiplayer** (Mad Max, Dima): a new `M_CLIENTREADY` message makes a deathmatch round wait until all players
  are ready. The server skips events for missing entities instead of asserting.
- **Vehicles** (Alexmx): `CVehicleCustom` becomes the base for the car and the helicopter. The helicopter code is
  split into camera, input and movement files.
- **Engine:** skinning with two bone weights gets a faster SSE path ("Good on P4, same on Athlon") and a new
  3DNow! path (Manowar). Visuals cast to their skeleton types with virtual functions instead of
  `dynamic_cast`. Particles lose the static time step and get it passed in. A Practical Perspective Shadow Maps
  demo is added to TestBed. A console variable scales the colour of detail objects.
- **HUD and effects:** the HUD can be hidden and the zone map zoomed from the numpad. Monster attacks shake the
  camera. Hits from shots trigger a post-process effect with blur, gray and noise.
- **Anomalies** (Dandy): detectors beep with a frequency set per zone type and by distance. Entrance particles
  stick to the object that entered the zone.
- **AI** (Dima, Jim): memory managers ignore their own team and can be turned off. Enemy choice weighs
  1/distance². Monsters get a panic sound. Dima adds the first GOAP (goal oriented action planning) state
  manager headers.
- **Physics** (Slipch): shell activation moves to its own file. Monsters and stalkers get a shot-up factor
  for hits. Physics `VERIFY` checks were turned off and on several times the evening before the build.
- **Lua and levels:** sound actions take Lua sounds, sound play types are renamed `s2d`/`s3d`, and new scripts
  set up mutant patrols and shooting stalkers. Many weather sections are retuned.

## Русский

Пять дней после билда 1844. Раунды мультиплеера ждут, пока все клиенты загрузят уровень. Машина и вертолёт
получили общий базовый класс транспорта. У скиннинга появились пути на SSE и 3DNow!, а частицы получают шаг
времени явно. Детекторы аномалий пищат по типу зоны, а Dima начинает менеджер состояний на GOAP.
**Сегмент:** build-1844 → 2004-02-24 08:38 UTC, **352 check-in'а**: Dima 65, Dandy 47, Slipch 44, Jim 35,
Sidorovych 33, Rainbow 29, Oles 22, Koan 22, Prof 18, Alexmx 11, Mad Max 10, Zmey 8, Manowar 8.
**Движок:** DirectX 9, `xrCore.dll`, `xrRender_R1.dll`, `xrRender_R2.dll`, `xrSound.dll`, `xrCDB.dll`,
`ParticleDLL.dll`, `xrCPU_Pipe.dll`, `xrLUA.dll`, `xrXMLParser.dll` и DLL Ogg Vorbis.
**Сверено с бинарниками:** в трёх архивах две сборки билда 1849. В архивах 2 и 3 ядро слинковано 2004-02-23 в
23:38 UTC (рендеры и exe — 23:39–23:40, `xrGame` — 24.02 в 08:23). В архиве 1 ядро слинковано 24.02 в 09:48 UTC
(рендеры — 09:50, `xrGame` — 09:51). `__DATE__` обоих ядер — "Feb 24 2004", потому что команда работала по UTC+2.
Исходная контрольная точка (14:39 UTC) позже обеих, поэтому тег перенесён на последний check-in перед поздней
сборкой: временную правку сервера от Dima (08:38) с пометкой «For 24.02.2004 only!». Эта пометка — `#pragma
todo`, в бинарнике её не видно, а в 10:00 Dima её убрал.

### Что появилось в этом сегменте

- **Мультиплеер** (Mad Max, Dima): новое сообщение `M_CLIENTREADY` заставляет раунд deathmatch ждать готовности
  всех игроков. Сервер пропускает события для отсутствующих объектов вместо остановки на assert.
- **Транспорт** (Alexmx): `CVehicleCustom` стал базой для машины и вертолёта. Код вертолёта разделён на файлы
  камер, ввода и движения.
- **Движок:** скиннинг с двумя весами костей получил более быстрый путь на SSE («Good on P4, same on Athlon») и
  новый путь на 3DNow! (Manowar). Визуалы приводятся к типам скелетов через виртуальные функции вместо
  `dynamic_cast`. Частицы больше не хранят статический шаг времени, он передаётся явно. В TestBed добавлено
  демо Practical Perspective Shadow Maps. Консольная переменная масштабирует цвет детальных объектов.
- **HUD и эффекты:** HUD можно скрыть, а карту зоны приблизить с цифровой клавиатуры. Атаки монстров трясут
  камеру. Попадания пуль включают эффект постобработки с размытием, обесцвечиванием и шумом.
- **Аномалии** (Dandy): детекторы пищат с частотой, зависящей от типа зоны и расстояния. Частицы входа
  прикрепляются к объекту, вошедшему в зону.
- **ИИ** (Dima, Jim): менеджеры памяти игнорируют свою команду и могут выключаться. Выбор врага учитывает
  1/расстояние². У монстров появился звук паники. Dima добавил первые заголовки менеджера состояний на GOAP
  (планирование действий по целям).
- **Физика** (Slipch): активация оболочки вынесена в отдельный файл. Монстры и сталкеры получили коэффициент
  подброса от попаданий. Проверки физики `VERIFY` несколько раз выключали и включали вечером перед билдом.
- **Lua и уровни:** звуковые действия принимают звуки Lua, типы проигрывания переименованы в `s2d`/`s3d`, новые
  скрипты задают патрули мутантов и стреляющих сталкеров. Перенастроено много секций погоды.

---

## Links / Ссылки

- [blender-xray](https://github.com/shibisty/blender-xray): X-Ray renderer museum in Blender / музей рендеров X-Ray в Blender
- [claude-commit-changer](https://github.com/shibisty/claude-commit-changer): the tool used to rewrite the commit messages / инструмент, которым переписаны сообщения коммитов
- [museum-notes](https://github.com/shibisty/xray-vss-archive/tree/museum-notes): method, build table, per-build texts / методика, таблица билдов, тексты билдов
- Source archive / исходный архив: [ixray-team/xray-vss-archive](https://github.com/ixray-team/xray-vss-archive)

[![Patreon](https://c5.patreon.com/external/logo/become_a_patron_button.png)](https://www.patreon.com/cw/shibisty)

If this project helps you, consider supporting its development on Patreon ❤️
