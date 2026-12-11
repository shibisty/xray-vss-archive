X-Ray 1.0 build 1893 (xrCore 2004-09-06)

[![Patreon](https://c5.patreon.com/external/logo/become_a_patron_button.png)](https://www.patreon.com/cw/shibisty)

Part of the X-Ray renderer museum / часть музея рендеров X-Ray:
[blender-xray](https://github.com/shibisty/blender-xray) — the original X-Ray renderers inside Blender
(оригинальные рендеры X-Ray внутри Blender). Commit messages and tags written with
[claude-commit-changer](https://github.com/shibisty/claude-commit-changer).

## English

Four weeks after build 1865. NPCs get space restrictions, so level designers can keep them inside or outside
marked areas, and monsters start to act in squads. R2 gets a shadow-map atlas, translucent shadows and wall
marks, and spot and point lights share one shadowed-light path. `xrLC` simplifies collision forms with QSlim and
tesselates geometry for hemisphere lighting. The encyclopedia, diary, game tasks and NPC profiles take shape in
XML, and a "Last Standing" multiplayer mode is written in Lua.
**Segment:** build-1865 → 2004-09-06 09:37 UTC, **1695 check-ins**: Vortex 230, Oles 209, Dandy 187, Lestat 174,
Stohe 153, Dima 133, Mad Max 126, Alexmx 94, Andy 64, Slipch 63, Jon 56, Jim 41, Prof 38, Sidorovych 36, Zmey 35,
Chugai 22, Yuriy 15, Koan 8, Rainbow 4, Glory 4, Shyshkin 3.
**Engine:** DirectX 9, `xrCore.dll`, `xrRender_R1.dll`, `xrRender_R2.dll`, `xrSound.dll`, `xrCDB.dll`,
`xrParticles.dll`, `xrNetServer.dll`, `xrLUA.dll`, `xrXMLParser.dll`, `xrSE_Factory.dll`, `xrCPU_Pipe.dll`,
`ode.dll`, with the Ogg Vorbis and OpenAL DLLs.
**Binaries checked:** the core DLLs (`xrCore`, `xrCDB`, `xrSound`) were linked on 2004-09-06 at 09:46 UTC,
`ode` at 10:22, `XR_3DA.exe` at 10:23, `xrSE_Factory` at 10:24, both renderers at 10:30 and `xrGame` at 10:31.
The original checkpoint, Dandy's 15:12 check-in, is five and a half hours after the core link, so the tag was
moved to Vortex's 09:37 `talk.xml` edit, the last check-in before 09:46. Vortex's log-colour strings from
08:45–08:51 are in the binaries.

### What appeared in this segment

- **Space restrictions** (Dima): a new `space_restrictor` game object and a restriction manager in the level let
  designers keep NPCs inside or outside marked shapes. Spawn version 73 stores restrictors per monster. The level
  graph gets access masks, and path building treats restriction borders as walls. Anomalies become a restriction,
  and stalkers get an action planner for anomalies they have not detected yet.
- **Monsters** (Jim, Jon, Lestat, Prof): the fracture monster and a bloodsucker invisibility driven by energy
  arrive, and a squad system lets biting monsters attack and rest together. Bloodsucker, boar and dog behaviour
  is also written in Lua. Monster attack tables, camera effects on hit and movement speeds are tuned in hundreds
  of small check-ins.
- **R2 renderer and skinning** (Oles, Alexmx): deferred shaders are built through one `uber_deffer` path. Spot
  shadow maps are packed into a shared atlas, translucent shadows and a hardware depth shadow map arrive, and
  point lights use the same shadowed-light list as spots. R2 gets wall marks and a particle blender. Bone matrices
  are split into animation and render transforms, and skinned vertices gain tangents and binormals for bump
  mapping.
- **Compiler and mesh tools** (Oles, Alexmx): `xrLC` decimates the collision form with `xrQSlim`, tesselates
  geometry adaptively for hemisphere lighting and smooths vertex colours. OGF headers store bounds. Alexmx ports
  QSlim's property-based simplifier and imports Tom Forsyth's view-independent progressive mesh sample.
- **Lua and scripting** (Dima, Slipch, Andy, Stohe, Sidorovych, Zmey): luabind and Lua are updated. Lua gets
  C++-style comments and `dlmalloc`, and a `lua_help` console command lists every exported class. Objects can
  take use callbacks and tips, and any game object can be bound to a script. A Scintilla-based script debugger
  IDE is built. New stalker schemes add punches, SOS calls, guides, robber guards and formations.
- **UI, story data and multiplayer** (Vortex, Dandy, Mad Max, Andy): the encyclopedia (zone, mutants,
  equipment, locations), the actor diary, contracts and XML game tasks appear. Character profiles split into
  specific characters with rank, reputation and community, and trade and dialog screens are redrawn. In
  multiplayer the server moves to client IDs and an event queue, deathmatch gets a spectator mode, and Andy
  writes the Lua "Last Standing" mode.

## Русский

Четыре недели после билда 1865. У NPC появились ограничения пространства: дизайнеры уровней могут держать их
внутри или снаружи отмеченных областей, а монстры начинают действовать отрядами. В R2 появились атлас карт теней,
прозрачные тени и следы на стенах, а точечные и прожекторные источники идут по одному пути теневых источников.
`xrLC` упрощает формы коллизии через QSlim и тесселирует геометрию для освещения от полусферы. Энциклопедия,
дневник, игровые задания и профили NPC оформляются в XML, а на Lua написан мультиплеерный режим «Last Standing».
**Сегмент:** build-1865 → 2004-09-06 09:37 UTC, **1695 check-in'ов**: Vortex 230, Oles 209, Dandy 187, Lestat 174,
Stohe 153, Dima 133, Mad Max 126, Alexmx 94, Andy 64, Slipch 63, Jon 56, Jim 41, Prof 38, Sidorovych 36, Zmey 35,
Chugai 22, Yuriy 15, Koan 8, Rainbow 4, Glory 4, Shyshkin 3.
**Движок:** DirectX 9, `xrCore.dll`, `xrRender_R1.dll`, `xrRender_R2.dll`, `xrSound.dll`, `xrCDB.dll`,
`xrParticles.dll`, `xrNetServer.dll`, `xrLUA.dll`, `xrXMLParser.dll`, `xrSE_Factory.dll`, `xrCPU_Pipe.dll`,
`ode.dll` и DLL Ogg Vorbis и OpenAL.
**Сверено с бинарниками:** DLL ядра (`xrCore`, `xrCDB`, `xrSound`) слинкованы 2004-09-06 в 09:46 UTC, `ode` —
в 10:22, `XR_3DA.exe` — в 10:23, `xrSE_Factory` — в 10:24, оба рендера — в 10:30, `xrGame` — в 10:31. Исходная
контрольная точка, check-in Dandy в 15:12, на пять с половиной часов позже линковки ядра, поэтому тег перенесён
на правку `talk.xml` от Vortex в 09:37 — последний check-in до 09:46. Строки цветов лога от Vortex, добавленные в
08:45–08:51, в бинарниках есть.

### Что появилось в этом сегменте

- **Ограничения пространства** (Dima): новый игровой объект `space_restrictor` и менеджер ограничений на уровне
  позволяют держать NPC внутри или снаружи отмеченных фигур. Версия спавна 73 хранит ограничители для каждого
  монстра. Граф уровня получил маски доступа, а построение пути считает границы ограничений стенами. Аномалии
  стали ограничениями, а у сталкеров появился планировщик действий для ещё не замеченных аномалий.
- **Монстры** (Jim, Jon, Lestat, Prof): появились монстр fracture и невидимость кровососа, зависящая от энергии, а
  система отрядов позволяет кусающим монстрам вместе атаковать и отдыхать. Поведение кровососа, кабана и собаки
  тоже пишут на Lua. Таблицы атак монстров, эффекты камеры при ударе и скорости движения настраиваются в сотнях
  мелких check-in'ов.
- **Рендер R2 и скиннинг** (Oles, Alexmx): deferred-шейдеры собираются через единый путь `uber_deffer`. Карты
  теней прожекторов упаковываются в общий атлас, появились прозрачные тени и аппаратная карта глубины для теней,
  а точечные источники используют тот же список теневых источников, что и прожекторы. В R2 появились следы на
  стенах и блендер частиц. Матрицы костей разделены на анимационную и рендерную, а у вершин со скиннингом
  появились тангенсы и бинормали для бамп-маппинга.
- **Компилятор и инструменты для мешей** (Oles, Alexmx): `xrLC` упрощает форму коллизии через `xrQSlim`,
  адаптивно тесселирует геометрию для освещения от полусферы и сглаживает цвета вершин. Заголовки OGF хранят
  ограничивающие объёмы. Alexmx портирует упрощение по свойствам из QSlim и импортирует пример
  view-independent progressive mesh Тома Форсайта.
- **Lua и скрипты** (Dima, Slipch, Andy, Stohe, Sidorovych, Zmey): обновлены luabind и Lua. В Lua появились
  комментарии в стиле C++ и `dlmalloc`, а консольная команда `lua_help` выводит все экспортированные классы.
  Объектам можно назначать обработчики использования и подсказки, а к скрипту можно привязать любой игровой
  объект. Собрана IDE отладчика скриптов на Scintilla. Новые схемы сталкеров добавляют удары, просьбы о помощи,
  проводников, охрану грабителей и построения.
- **Интерфейс, сюжетные данные и мультиплеер** (Vortex, Dandy, Mad Max, Andy): появились энциклопедия (Зона,
  мутанты, снаряжение, локации), дневник актёра, контракты и игровые задания в XML. Профили персонажей разделены
  на конкретных персонажей с рангом, репутацией и группировкой, перерисованы экраны торговли и диалогов. В
  мультиплеере сервер перешёл на идентификаторы клиентов и очередь событий, в deathmatch появился режим
  наблюдателя, а Andy написал на Lua режим «Last Standing».

---

## Links / Ссылки

- [blender-xray](https://github.com/shibisty/blender-xray): X-Ray renderer museum in Blender / музей рендеров X-Ray в Blender
- [claude-commit-changer](https://github.com/shibisty/claude-commit-changer): the tool used to rewrite the commit messages / инструмент, которым переписаны сообщения коммитов
- [museum-notes](https://github.com/shibisty/xray-vss-archive/tree/museum-notes): method, build table, per-build texts / методика, таблица билдов, тексты билдов
- Source archive / исходный архив: [ixray-team/xray-vss-archive](https://github.com/ixray-team/xray-vss-archive)

[![Patreon](https://c5.patreon.com/external/logo/become_a_patron_button.png)](https://www.patreon.com/cw/shibisty)

If this project helps you, consider supporting its development on Patreon ❤️
