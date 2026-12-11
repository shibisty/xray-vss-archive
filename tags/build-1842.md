X-Ray 1.0 build 1842 (xrCore 2004-06-17)

[![Patreon](https://c5.patreon.com/external/logo/become_a_patron_button.png)](https://www.patreon.com/cw/shibisty)

Part of the X-Ray renderer museum / часть музея рендеров X-Ray:
[blender-xray](https://github.com/shibisty/blender-xray) — the original X-Ray renderers inside Blender
(оригинальные рендеры X-Ray внутри Blender). Commit messages and tags written with
[claude-commit-changer](https://github.com/shibisty/claude-commit-changer).

## English

Five and a half weeks after the E3 build 1834 (9 May). Sound moves to OpenAL with a DirectSound fallback, and a
Lua script debugger with its own IDE appears. Dialogs, info portions and tasks become scriptable, and the first
trader quest is built on them. Squads get a GOAP agent manager, and stalker vision accumulates visibility over
time. R1 gets hardware skinning, the engine can survive a lost D3D device, and `xrLC` tries radiosity and
OpenMesh simplification of the collision form.
**Segment:** build-1834-may → 2004-06-17 18:10 UTC, **2207 check-ins**: Dima 451, Mad Max 243, Oles 211,
Dandy 202, Slipch 183, Alexmx 169, Jim 142, Vortex 139, Yuriy 120, Andy 115, Koan 87, Glory 36, Rainbow 30,
Prof 26, Lestat 26, Stohe 11, Dk 9, Sidorovych 6, Zmey 1.
**Engine:** DirectX 9, `xrCore.dll`, `xrRender_R1.dll`, `xrRender_R2.dll`, `xrSound.dll`, `xrCDB.dll`,
`xrParticles.dll`, `xrNetServer.dll`, `xrLUA.dll`, `xrXMLParser.dll`, with the Ogg Vorbis and OpenAL DLLs.
**Binaries checked:** two archives hold identical engine binaries. The core DLLs (`xrCore`, `xrCDB`, `xrLUA`,
`xrParticles`, `xrSound`) were linked on 2004-06-17 at 18:26 UTC, `XR_3DA.exe` and `xrRender_R2` at 18:27,
`xrRender_R1` at 18:29 and `xrGame` at 18:34. The original checkpoint, Jim's 18:10 check-in, is 16 minutes
before the core link, and nothing was committed until the next morning, so the tag was kept.

### What appeared in this segment

- **Sound** (Alexmx): `xrSound` is split into a common core and two back ends, OpenAL with EAX and DirectSound,
  chosen with `-openal`. OpenAL, Ogg Vorbis and the `oggenc` encoder are imported as external libraries.
- **Lua and scripting** (Andy, Dima, Dandy): a Lua script debugger talks to a separate MFC IDE over mailslots,
  with breakpoints, call stack, threads, locals and watches. Lua gets ini files, ALife objects, story IDs,
  memory queries, money and item transfer, and a table-driven object factory that registers classes by CLSID
  and script name.
- **Dialogs and quests** (Dandy, Koan, Stohe): phrase dialogs are loaded from XML with Lua preconditions and
  actions. Info portions get string IDs, and the first task objectives are checked by Lua functions. The first
  trader quest and Stohe's GOAP behaviour scripts (camp, meet, guard) are written.
- **AI** (Dima, Jim): an agent manager coordinates squads with GOAP, distributes enemies and gives orders.
  Stalker vision accumulates a visibility value over time and takes material transparency into account.
  Monsters get a generic state template, enemy search, dragging corpses to cover and burer scanning.
- **Rendering** (Oles): hardware skinning in R1 with bone matrices in shader constants, groundwork for
  resetting a lost D3D device, `d3d9.dll` loaded at run time, and the first shader-model-3 switch in R2.
  Particle groups get child effects on play, birth and death.
- **Level compiler** (Oles): `xrLC` gets a radiosity phase and OpenMesh quadric decimation of the collision
  form, and simplification is turned off again later. `xrAI` checks AI-map connectivity. Per-level
  environment modifiers blend fog and light.
- **Physics and network** (Slipch, Mad Max): per-object ODE islands with the QuickStep solver, physics objects
  saved per bone with quantized network state, ladder climbing, and debug checks of server entities.
- **Multiplayer and weapons** (Mad Max, Vortex, Yuriy, Glory): `System.ltx` is split into several files. The
  buy menu charges money and outfits pick the skin, and the UI moves to 1024x768. New weapons include the L85
  with SUSAT and M203, the BM-16 shotgun and the gauss rifle. The helicopter gets new movement code and Lua
  control.

## Русский

Пять с половиной недель после билда 1834 для E3 (9 мая). Звук переходит на OpenAL с запасным DirectSound, появился
отладчик Lua-скриптов со своей IDE. Диалоги, info portion'ы и задания стали скриптуемыми, на них собран первый
квест торговца. Отряды получили GOAP-менеджер агентов, а зрение сталкеров накапливает видимость со временем.
В R1 появился аппаратный скиннинг, движок научился переживать потерю устройства D3D, а `xrLC` пробует
radiosity и упрощение коллизионной геометрии через OpenMesh.
**Сегмент:** build-1834-may → 2004-06-17 18:10 UTC, **2207 check-in'ов**: Dima 451, Mad Max 243, Oles 211,
Dandy 202, Slipch 183, Alexmx 169, Jim 142, Vortex 139, Yuriy 120, Andy 115, Koan 87, Glory 36, Rainbow 30,
Prof 26, Lestat 26, Stohe 11, Dk 9, Sidorovych 6, Zmey 1.
**Движок:** DirectX 9, `xrCore.dll`, `xrRender_R1.dll`, `xrRender_R2.dll`, `xrSound.dll`, `xrCDB.dll`,
`xrParticles.dll`, `xrNetServer.dll`, `xrLUA.dll`, `xrXMLParser.dll` и DLL Ogg Vorbis и OpenAL.
**Сверено с бинарниками:** в двух архивах одинаковые бинарники движка. DLL ядра (`xrCore`, `xrCDB`, `xrLUA`,
`xrParticles`, `xrSound`) слинкованы 2004-06-17 в 18:26 UTC, `XR_3DA.exe` и `xrRender_R2` — в 18:27,
`xrRender_R1` — в 18:29, `xrGame` — в 18:34. Исходная контрольная точка, check-in Jim в 18:10, на 16 минут
раньше линковки ядра, а следующие правки появились только утром, поэтому тег оставлен на месте.

### Что появилось в этом сегменте

- **Звук** (Alexmx): `xrSound` разделён на общее ядро и два бэкенда — OpenAL с EAX и DirectSound, выбор ключом
  `-openal`. OpenAL, Ogg Vorbis и кодировщик `oggenc` импортированы как внешние библиотеки.
- **Lua и скрипты** (Andy, Dima, Dandy): отладчик Lua-скриптов общается с отдельной IDE на MFC через mailslot'ы:
  точки останова, стек вызовов, потоки, локальные переменные и watch-выражения. В Lua появились ini-файлы,
  объекты ALife, story ID, запросы к памяти, передача денег и предметов и табличная фабрика объектов, которая
  регистрирует классы по CLSID и имени для скриптов.
- **Диалоги и квесты** (Dandy, Koan, Stohe): фразовые диалоги грузятся из XML с условиями и действиями на Lua.
  У info portion'ов строковые ID, первые цели заданий проверяются функциями Lua. Написаны первый квест
  торговца и GOAP-скрипты поведения от Stohe (лагерь, встреча, охрана).
- **ИИ** (Dima, Jim): менеджер агентов координирует отряды через GOAP, распределяет врагов и раздаёт приказы.
  Зрение сталкеров накапливает значение видимости со временем и учитывает прозрачность материалов. У монстров
  появились общий шаблон состояний, поиск врага, перетаскивание трупов в укрытие и сканирование у бюрера.
- **Рендер** (Oles): аппаратный скиннинг в R1 с матрицами костей в константах шейдера, заготовка для сброса
  потерянного устройства D3D, загрузка `d3d9.dll` во время работы и первый переключатель shader model 3 в R2.
  Группы частиц получили дочерние эффекты на запуск, рождение и смерть частицы.
- **Компилятор уровней** (Oles): в `xrLC` появились фаза radiosity и квадрикное прореживание коллизионной
  геометрии через OpenMesh, позже упрощение снова выключено. `xrAI` проверяет связность AI-сетки. Модификаторы
  окружения на уровне смешивают туман и свет.
- **Физика и сеть** (Slipch, Mad Max): отдельные острова ODE на объект с решателем QuickStep, сохранение
  физических объектов по костям с квантованным сетевым состоянием, лазание по лестницам, отладочные проверки
  серверных сущностей.
- **Мультиплеер и оружие** (Mad Max, Vortex, Yuriy, Glory): `System.ltx` разбит на несколько файлов. Меню покупки
  списывает деньги, костюм определяет скин, интерфейс переведён на 1024x768. Новое оружие: L85 с SUSAT и M203,
  дробовик БМ-16 и гаусс-винтовка. У вертолёта новый код движения и управление из Lua.

---

## Links / Ссылки

- [blender-xray](https://github.com/shibisty/blender-xray): X-Ray renderer museum in Blender / музей рендеров X-Ray в Blender
- [claude-commit-changer](https://github.com/shibisty/claude-commit-changer): the tool used to rewrite the commit messages / инструмент, которым переписаны сообщения коммитов
- [museum-notes](https://github.com/shibisty/xray-vss-archive/tree/museum-notes): method, build table, per-build texts / методика, таблица билдов, тексты билдов
- Source archive / исходный архив: [ixray-team/xray-vss-archive](https://github.com/ixray-team/xray-vss-archive)

[![Patreon](https://c5.patreon.com/external/logo/become_a_patron_button.png)](https://www.patreon.com/cw/shibisty)

If this project helps you, consider supporting its development on Patreon ❤️
