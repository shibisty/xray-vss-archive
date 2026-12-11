X-Ray 1.0 build 1850 (xrCore 2004-06-25)

[![Patreon](https://c5.patreon.com/external/logo/become_a_patron_button.png)](https://www.patreon.com/cw/shibisty)

Part of the X-Ray renderer museum / часть музея рендеров X-Ray:
[blender-xray](https://github.com/shibisty/blender-xray) — the original X-Ray renderers inside Blender
(оригинальные рендеры X-Ray внутри Blender). Commit messages and tags written with
[claude-commit-changer](https://github.com/shibisty/claude-commit-changer).

## English

Eight days after build 1842. The server entity classes move into a new `xrSE_Factory` DLL, which the AI compiler
can link without the game. Entities are exported to Lua class by class, and the first entity classes are written
in Lua. The level designers' Lua schemes grow (patrol, follower, scout, wounded, camper), the physics skeleton
object is split out, and the multiplayer buy menu is reworked again. Antialiasing is removed from the device.
**Segment:** build-1842 → 2004-06-25 12:59 UTC, **563 check-ins**: Dima 138, Alexmx 75, Mad Max 56, Slipch 42,
Oles 34, Koan 32, Vortex 29, Jim 29, Dandy 24, Stohe 22, Sidorovych 21, Jon 20, Chugai 16, Andy 13, Zmey 4, Dk 4,
Prof 3, Glory 1.
**Engine:** DirectX 9, `xrCore.dll`, `xrRender_R1.dll`, `xrRender_R2.dll`, `xrSound.dll`, `xrCDB.dll`,
`xrParticles.dll`, `xrNetServer.dll`, `xrLUA.dll`, `xrXMLParser.dll`, with the Ogg Vorbis and OpenAL DLLs.
**Binaries checked:** the core (`xrCore`, `xrSound`) was linked on 2004-06-25 at 13:00:03 UTC and `XR_3DA.exe` at
13:01. `xrGame` (15:52) and `xrRender_R1` (15:54) were linked later. The archive has no `xrRender_R2.dll`. The
original checkpoint (16:32 UTC) is after the core link, so the tag was moved to the last check-in before it:
Koan's `dialogs.xml` fix at 12:59:29, 34 seconds before the core was linked. `xrGame` was built from newer
sources than the core: Dandy's 13:26 `blood_drops` keys are in it, but Dima's 14:19 script callback rework is not.

### What appeared in this segment

- **Server entity factory** (Dima): the new `xrSE_Factory` DLL holds the `CSE_*` server entities, the object
  factory and a copy of the script engine. It exports `create_object` and `destroy_object`, and `xrAI` links it
  instead of compiling the factory itself. The base entity classes move into `xrServer_Objects_Abstract.h`.
- **Lua** (Dima): every server entity is registered through a typelist and exported to Lua with luabind, and Lua
  can override how entities read and write their state. The first Lua-defined entity classes and a
  `class_registrator.script` appear. `xrLUA` gets Doug Lea's allocator and C-style comments in the lexer.
- **Level scripts** (Stohe, Sidorovych, Jon, Koan): the `xrStalker/Scripts` folder is deleted and re-added. New
  schemes cover wounded stalkers, scouts, followers, patrols with radio phrases, campers with searchlights and
  simple novice behaviour. A start-up "S.O.S." info portion and PDA script are added.
- **Physics** (Slipch): physics skeleton objects get their own class and server entity (`SPAWN_VERSION` 63 → 65),
  and the car derives from it.
- **Multiplayer** (Mad Max, Vortex): the buy menu gets addons, refunds for owned items and drag-and-drop items in
  their own class. A new `M_EVENT_PACK` message batches events, and the game type enums move into their own header.
- **Rendering and engine** (Oles, Alexmx): antialiasing is removed from device creation, wallmarks are grouped by
  shader and loaded per level, R2 compiles shaders with skinning defines, and Perlin noise is added. The file
  system gets a `-ebuild` mode that copies editor sources with each file.
- **Monsters** (Jim): the controller gets control of up to four monsters, with new attack and control states.

## Русский

Восемь дней после билда 1842. Серверные классы сущностей переехали в новую DLL `xrSE_Factory`, которую
компилятор ИИ может подключать без игры. Сущности экспортируются в Lua класс за классом, появились первые классы
сущностей, написанные на Lua. Растут Lua-схемы дизайнеров уровней (патруль, сопровождающий, разведчик, раненый,
кемпер), физический скелетный объект выделен в отдельный класс, меню покупки мультиплеера снова переделано. Из
устройства убрано сглаживание.
**Сегмент:** build-1842 → 2004-06-25 12:59 UTC, **563 check-in'а**: Dima 138, Alexmx 75, Mad Max 56, Slipch 42,
Oles 34, Koan 32, Vortex 29, Jim 29, Dandy 24, Stohe 22, Sidorovych 21, Jon 20, Chugai 16, Andy 13, Zmey 4, Dk 4,
Prof 3, Glory 1.
**Движок:** DirectX 9, `xrCore.dll`, `xrRender_R1.dll`, `xrRender_R2.dll`, `xrSound.dll`, `xrCDB.dll`,
`xrParticles.dll`, `xrNetServer.dll`, `xrLUA.dll`, `xrXMLParser.dll` и DLL Ogg Vorbis и OpenAL.
**Сверено с бинарниками:** ядро (`xrCore`, `xrSound`) слинковано 2004-06-25 в 13:00:03 UTC, `XR_3DA.exe` — в
13:01. `xrGame` (15:52) и `xrRender_R1` (15:54) собраны позже. `xrRender_R2.dll` в архиве нет. Исходная
контрольная точка (16:32 UTC) позже сборки ядра, поэтому тег перенесён на последний check-in перед ней — правку
`dialogs.xml` от Koan в 12:59:29, за 34 секунды до линковки ядра. `xrGame` собран из более новых исходников, чем
ядро: ключи `blood_drops` от Dandy (13:26) в нём есть, а переделки скриптовых колбэков от Dima (14:19) нет.

### Что появилось в этом сегменте

- **Фабрика серверных сущностей** (Dima): в новой DLL `xrSE_Factory` лежат серверные сущности `CSE_*`, фабрика
  объектов и копия скриптового движка. Она экспортирует `create_object` и `destroy_object`, и `xrAI` подключает
  её вместо того, чтобы компилировать фабрику сам. Базовые классы сущностей вынесены в
  `xrServer_Objects_Abstract.h`.
- **Lua** (Dima): каждая серверная сущность регистрируется через список типов и экспортируется в Lua через
  luabind, а Lua может переопределять чтение и запись состояния сущностей. Появились первые классы сущностей на
  Lua и `class_registrator.script`. `xrLUA` получил аллокатор Дуга Ли и комментарии в стиле C в лексере.
- **Скрипты уровней** (Stohe, Sidorovych, Jon, Koan): папка `xrStalker/Scripts` удалена и добавлена заново.
  Новые схемы описывают раненых сталкеров, разведчиков, сопровождающих, патрули с фразами по рации, кемперов с
  прожектором и простое поведение новичков. Добавлены стартовый info portion «S.O.S.» и скрипт PDA.
- **Физика** (Slipch): у физических скелетных объектов появились свой класс и серверная сущность
  (`SPAWN_VERSION` 63 → 65), машина теперь наследуется от неё.
- **Мультиплеер** (Mad Max, Vortex): меню покупки получило аддоны, возврат денег за уже имеющиеся предметы и
  перетаскиваемые предметы в отдельном классе. Новое сообщение `M_EVENT_PACK` упаковывает события пачкой, а
  перечисления типов игры вынесены в свой заголовок.
- **Рендер и движок** (Oles, Alexmx): сглаживание убрано из создания устройства, следы от попаданий сгруппированы
  по шейдерам и грузятся для каждого уровня, R2 компилирует шейдеры с макросами скиннинга, добавлен шум
  Перлина. У файловой системы появился режим `-ebuild`, копирующий вместе с файлом его исходники для редактора.
- **Монстры** (Jim): контролёр может подчинять до четырёх монстров, у него новые состояния атаки и контроля.

---

## Links / Ссылки

- [blender-xray](https://github.com/shibisty/blender-xray): X-Ray renderer museum in Blender / музей рендеров X-Ray в Blender
- [claude-commit-changer](https://github.com/shibisty/claude-commit-changer): the tool used to rewrite the commit messages / инструмент, которым переписаны сообщения коммитов
- [museum-notes](https://github.com/shibisty/xray-vss-archive/tree/museum-notes): method, build table, per-build texts / методика, таблица билдов, тексты билдов
- Source archive / исходный архив: [ixray-team/xray-vss-archive](https://github.com/ixray-team/xray-vss-archive)

[![Patreon](https://c5.patreon.com/external/logo/become_a_patron_button.png)](https://www.patreon.com/cw/shibisty)

If this project helps you, consider supporting its development on Patreon ❤️
