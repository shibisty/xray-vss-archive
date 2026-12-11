X-Ray 1.0 build 1925 (xrCore 2004-10-08)

[![Patreon](https://c5.patreon.com/external/logo/become_a_patron_button.png)](https://www.patreon.com/cw/shibisty)

Part of the X-Ray renderer museum / часть музея рендеров X-Ray:
[blender-xray](https://github.com/shibisty/blender-xray) — the original X-Ray renderers inside Blender
(оригинальные рендеры X-Ray внутри Blender). Commit messages and tags written with
[claude-commit-changer](https://github.com/shibisty/claude-commit-changer).

## English

Eight days after build 1917. R2 gets its first working sun with shadow maps, after a week of rewrites that try
light-space perspective and trapezoidal shadow maps. Models get progressive levels of detail from sliding-window
VIPM, and `xrLC` tesselates for hemisphere lighting with QSlim. A .NET launcher with mod support appears, and
mods can ship as archives. Hit immunities, wounds and condition move into shared sections, and the snork, ladders
and multiplayer chat arrive.
**Segment:** build-1917 → 2004-10-08 13:18 UTC, **637 check-ins**: Oles 78, Dandy 70, Vortex 66, Slipch 55,
Stohe 52, Jim 49, Dima 48, Alexmx 46, Mad Max 37, Lestat 35, Andy 25, Sidorovych 20, Chugai 18, Koan 14, Zmey 13,
Yuriy 4, Jon 4, Prof 2, Glory 1.
**Engine:** DirectX 9, `xrCore.dll`, `xrRender_R1.dll`, `xrRender_R2.dll`, `xrSound.dll`, `xrCDB.dll`,
`xrParticles.dll`, `xrNetServer.dll`, `xrLUA.dll`, `xrXMLParser.dll`, `xrSE_Factory.dll`, `xrCPU_Pipe.dll`,
`ode.dll`, with the Ogg Vorbis and OpenAL DLLs and the .NET `xrLauncher.dll`.
**Binaries checked:** `xrCore` was linked on 2004-10-08 at 13:26 UTC, with `xrCDB`, `xrLUA` and `xrSound` at
13:26, `ode` and `XR_3DA.exe` at 13:27, `xrSE_Factory` at 13:30, `xrRender_R1` at 13:36, `xrGame` at 13:38 and
`xrRender_R2` at 13:40. The original checkpoint, Slipch's 16:38 check-in, is three hours after the core link,
so the tag was moved to Mad Max's 13:18 check-in, the last one before 13:26. Oles's 11:32 tone-mapping constants
are in the binaries, and Dima's 16:06 ALife strings are not.

### What appeared in this segment

- **R2 sun** (Oles): the deferred renderer gets a sun light with its own shadow maps. Oles tries light-space
  perspective shadow maps in TestBed and trapezoidal shadow maps in R2, then settles on a single `accum_sun`
  shader with a stencil mask, depth scale and bias settings and NVIDIA stencil recompression. Light transforms
  and visibility are recomputed per light type, and shadow-map phases are unified across blenders.
- **Progressive meshes and compiler** (Alexmx): a progressive visual loads levels of detail from a new OGF chunk
  built from VIPM swap records, and skinned models switch to sliding windows. `xrLC` gets adaptive tesselation for
  hemisphere lighting through `xrQSlim`, and R2 levels now go through the common lighting path.
- **Launcher and packages** (Andy, Alexmx): `xrLauncher`, a .NET Windows Forms launcher, reads `mod.inf` and gets
  Russian resources and a benchmark form. The file system mounts archives with `-pack`, so mods can ship as
  packages.
- **Actor, damage and weapons** (Dandy, Stohe, Mad Max): hit immunities move into their own class and shared
  `immunities_sect`/`condition_sect` sections. Wounds, bleeding, limping and walking power are tuned for the
  actor, stalkers and monsters. Shot camera kick uses a seeded random generator so it matches over the network.
  New weapon files split out the SPAS-12, Colt and Fort pistols.
- **Multiplayer** (Mad Max, Vortex): the GameSpy CD-key handshake gets its own messages, chat gets a log window
  and a server message with team filtering, and team deathmatch gets auto-balance.
- **Monsters, ladders and A-Life** (Jim, Slipch, Dima): the snork monster arrives, monster states move to the
  movement API, and the biting monster entity becomes `CSE_ALifeMonsterBase`. Climbable objects and the first
  ODE ladder physics appear. Specific characters are picked by community, rank and reputation, and spawn version
  78 adds an infinite-ammo flag for traders.
- **Scripts and dialogs** (Stohe, Zmey, Chugai, Sidorovych): dialog texts move to string tables, a leader and
  follower patrol scheme replaces the old patrol, and gulags get bandit camps. Lua can read engine streams, and
  script binders can save and load.

## Русский

Восемь дней после билда 1917. В R2 появилось первое работающее солнце с картами теней, после недели переписываний
с попытками light-space perspective и trapezoidal shadow maps. Модели получили прогрессивные уровни детализации на
основе sliding-window VIPM, а `xrLC` тесселирует геометрию для освещения от полусферы через QSlim. Появился
лаунчер на .NET с поддержкой модов, а моды можно поставлять архивами. Иммунитеты к попаданиям, ранения и
состояние вынесены в общие секции, появились снорк, лестницы и чат в мультиплеере.
**Сегмент:** build-1917 → 2004-10-08 13:18 UTC, **637 check-in'ов**: Oles 78, Dandy 70, Vortex 66, Slipch 55,
Stohe 52, Jim 49, Dima 48, Alexmx 46, Mad Max 37, Lestat 35, Andy 25, Sidorovych 20, Chugai 18, Koan 14, Zmey 13,
Yuriy 4, Jon 4, Prof 2, Glory 1.
**Движок:** DirectX 9, `xrCore.dll`, `xrRender_R1.dll`, `xrRender_R2.dll`, `xrSound.dll`, `xrCDB.dll`,
`xrParticles.dll`, `xrNetServer.dll`, `xrLUA.dll`, `xrXMLParser.dll`, `xrSE_Factory.dll`, `xrCPU_Pipe.dll`,
`ode.dll`, DLL Ogg Vorbis и OpenAL и `xrLauncher.dll` на .NET.
**Сверено с бинарниками:** `xrCore` слинкован 2004-10-08 в 13:26 UTC, `xrCDB`, `xrLUA` и `xrSound` — в 13:26,
`ode` и `XR_3DA.exe` — в 13:27, `xrSE_Factory` — в 13:30, `xrRender_R1` — в 13:36, `xrGame` — в 13:38,
`xrRender_R2` — в 13:40. Исходная контрольная точка, check-in Slipch в 16:38, на три часа позже линковки ядра,
поэтому тег перенесён на check-in Mad Max в 13:18 — последний до 13:26. Константы тонмаппинга из правки Oles в
11:32 в бинарниках есть, а строк ALife из правки Dima в 16:06 нет.

### Что появилось в этом сегменте

- **Солнце в R2** (Oles): deferred-рендер получил солнечный свет с собственными картами теней. Oles пробует
  light-space perspective shadow maps в TestBed и trapezoidal shadow maps в R2, а затем останавливается на одном
  шейдере `accum_sun` с маской в стенсиле, настройками масштаба и смещения глубины и сжатием стенсила NVIDIA.
  Преобразования и видимость источников пересчитываются для каждого типа света, а фазы карт теней в блендерах
  унифицированы.
- **Прогрессивные меши и компилятор** (Alexmx): прогрессивный визуал загружает уровни детализации из нового чанка
  OGF, построенного из записей перестановок VIPM, а модели со скиннингом перешли на скользящие окна. В `xrLC`
  появилась адаптивная тесселяция для освещения от полусферы через `xrQSlim`, а уровни для R2 теперь проходят
  общий путь освещения.
- **Лаунчер и пакеты** (Andy, Alexmx): `xrLauncher`, лаунчер на .NET Windows Forms, читает `mod.inf`, получил
  русские ресурсы и форму бенчмарка. Файловая система подключает архивы ключом `-pack`, так что моды можно
  поставлять пакетами.
- **Актёр, урон и оружие** (Dandy, Stohe, Mad Max): иммунитеты к попаданиям вынесены в отдельный класс и общие
  секции `immunities_sect`/`condition_sect`. Ранения, кровотечение, хромота и сила ходьбы настраиваются для
  актёра, сталкеров и монстров. Рывок камеры при выстреле использует генератор случайных чисел с общим сидом,
  чтобы совпадать по сети. В отдельные файлы оружия вынесены SPAS-12, кольт и пистолет «Форт».
- **Мультиплеер** (Mad Max, Vortex): у проверки CD-ключа GameSpy появились свои сообщения, у чата — окно лога и
  серверное сообщение с фильтром по команде, а в командном deathmatch — автобаланс.
- **Монстры, лестницы и A-Life** (Jim, Slipch, Dima): появился монстр снорк, состояния монстров переведены на API
  движения, а сущность кусающего монстра стала `CSE_ALifeMonsterBase`. Появились объекты, по которым можно
  лазать, и первая физика лестниц на ODE. Конкретные персонажи выбираются по группировке, рангу и репутации, а
  версия спавна 78 добавляет торговцам флаг бесконечных патронов.
- **Скрипты и диалоги** (Stohe, Zmey, Chugai, Sidorovych): тексты диалогов вынесены в таблицы строк, схема
  патруля с ведущим и ведомыми заменила старый патруль, а у гулагов появились лагеря бандитов. Lua может читать
  потоки движка, а скриптовые биндеры умеют сохраняться и загружаться.

---

## Links / Ссылки

- [blender-xray](https://github.com/shibisty/blender-xray): X-Ray renderer museum in Blender / музей рендеров X-Ray в Blender
- [claude-commit-changer](https://github.com/shibisty/claude-commit-changer): the tool used to rewrite the commit messages / инструмент, которым переписаны сообщения коммитов
- [museum-notes](https://github.com/shibisty/xray-vss-archive/tree/museum-notes): method, build table, per-build texts / методика, таблица билдов, тексты билдов
- Source archive / исходный архив: [ixray-team/xray-vss-archive](https://github.com/ixray-team/xray-vss-archive)

[![Patreon](https://c5.patreon.com/external/logo/become_a_patron_button.png)](https://www.patreon.com/cw/shibisty)

If this project helps you, consider supporting its development on Patreon ❤️
