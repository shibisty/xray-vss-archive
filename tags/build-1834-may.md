X-Ray 1.0 build 1834, May (xrCore 2004-05-09)

[![Patreon](https://c5.patreon.com/external/logo/become_a_patron_button.png)](https://www.patreon.com/cw/shibisty)

Part of the X-Ray renderer museum / часть музея рендеров X-Ray:
[blender-xray](https://github.com/shibisty/blender-xray) — the original X-Ray renderers inside Blender
(оригинальные рендеры X-Ray внутри Blender). Commit messages and tags written with
[claude-commit-changer](https://github.com/shibisty/claude-commit-changer).

## English

The second build numbered 1834, one day after build 1833, made for E3 2004: the archive
`xrCore_build_1834_-_May_9_2004.rar` also holds `e3_2004_patch_01.7z`. The number repeats the February build
1834 because the build number formula counts days only from July. The segment is the E3 weekend: weapon and
monster balance, hacks that turn asserts into early returns, anomaly detector settings and network traffic
statistics. A third of the check-ins (36) are VSS service check-ins of the empty `~sak*.tmp` probe file.
**Segment:** build-1833 → 2004-05-10 16:42 UTC, **106 check-ins**: Jim 23, Dima 22, Dandy 17, Mad Max 16, Slipch 8,
Lestat 5, Alexmx 5, Oles 4, Andy 3, Koan 2, Yuriy 1.
**Engine:** DirectX 9, `xrCore.dll`, `xrRender_R1.dll`, `xrRender_R2.dll`, `xrSound.dll`, `xrCDB.dll`,
`xrParticles.dll`, `xrNetServer.dll`, `xrLUA.dll`, `xrXMLParser.dll`, with the Ogg Vorbis DLLs.
**Binaries checked:** `xrCore.dll` says "May 9 2004", but the core DLLs (`xrCore`, `xrCDB`, `xrLUA`,
`xrParticles`, `xrSound`, `xrXMLParser`) and `XR_3DA.exe` were linked on 2004-05-10 at 12:40 UTC, `xrNetServer`
at 16:04, `xrGame`, `xrCPU_Pipe` and `xrRender_R2` at 17:01 and `xrRender_R1` at 17:02. `xrGame` contains
Andy's 14:06 helicopter path string but not Mad Max's 16:49 network statistics strings, so the tag is Mad Max's
16:42 check-in, the last one before 16:49. His 16:12–16:42 `xrNetServer` changes came after that DLL was
linked at 16:04.

### What appeared in this segment

- **Weapon balance** (Koan, Lestat, Alexmx, Yuriy): the AK74 loses hit power and recoil, the SVD no longer
  misfires, pistols and rifles switch to the `fire_wound` hit type, and the Vintorez and LR300 are retuned.
  Dropped weapons and grenades disappear after 60 s instead of 180 s, Artefact Hunt gets the torch slot, and
  the SecuROM copy protection is turned on in release builds.
- **Monsters** (Jim): biting monsters are initialised in the constructor and get a run-away state, the squad
  attack algorithm is dropped, and memories and managers are reset on reinit. Burer gravi and tele attacks
  read their parameters from `M_burer.ltx`, telekinesis skips inactive physics shells, and the giant gets its
  own attack and idle sounds.
- **Stalkers and ALife** (Dima, Slipch, Oles): the stalker sound threshold comes from the config, the sight
  manager updates every frame, and ALife updates only offline interactive objects. Several asserts become
  early returns marked "hack", and a free torso animation forces the stand body state.
- **Anomalies and artefacts** (Dandy, Mad Max, Oles): zones can be hidden from the detector, the detector
  learns the gravi zone, and zone lights get a height. Artefact particles are tried as `pe00`–`pe02` and then
  commented out. The artefact hunt HUD hides its indicators, and map locations move into `map_location.h`.
- **Network and helicopter** (Mad Max, Andy, Oles): `xrNetServer` counts bytes sent, a smoothed bytes per
  second and blocked sends, with a call to clear the statistics. The helicopter patrol trajectory grows to 200
  keys, and the minimum rocket attack distance drops to 15 m. Physics object flags are added to the network
  state and commented out again an hour and a half later.

## Русский

Второй билд с номером 1834, через день после билда 1833, собранный к E3 2004: в архиве
`xrCore_build_1834_-_May_9_2004.rar` лежит ещё и `e3_2004_patch_01.7z`. Номер совпадает с февральским билдом
1834, потому что формула номера билда считает дни только с июля. Сегмент — выходные перед E3: баланс оружия и
монстров, «хаки», заменяющие assert'ы ранним выходом, настройки детектора аномалий и статистика сетевого
трафика. Треть check-in'ов (36) — служебные check-in'ы VSS с пустым пробным файлом `~sak*.tmp`.
**Сегмент:** build-1833 → 2004-05-10 16:42 UTC, **106 check-in'ов**: Jim 23, Dima 22, Dandy 17, Mad Max 16,
Slipch 8, Lestat 5, Alexmx 5, Oles 4, Andy 3, Koan 2, Yuriy 1.
**Движок:** DirectX 9, `xrCore.dll`, `xrRender_R1.dll`, `xrRender_R2.dll`, `xrSound.dll`, `xrCDB.dll`,
`xrParticles.dll`, `xrNetServer.dll`, `xrLUA.dll`, `xrXMLParser.dll` и DLL Ogg Vorbis.
**Сверено с бинарниками:** `xrCore.dll` сообщает "May 9 2004", но DLL ядра (`xrCore`, `xrCDB`, `xrLUA`,
`xrParticles`, `xrSound`, `xrXMLParser`) и `XR_3DA.exe` слинкованы 2004-05-10 в 12:40 UTC, `xrNetServer` — в
16:04, `xrGame`, `xrCPU_Pipe` и `xrRender_R2` — в 17:01, `xrRender_R1` — в 17:02. В `xrGame` есть строка пути
вертолёта от Andy (14:06), но нет строк сетевой статистики от Mad Max (16:49), поэтому тег стоит на check-in'е
Mad Max в 16:42 — последнем перед 16:49. Его правки `xrNetServer` с 16:12 до 16:42 сделаны уже после линковки
этой DLL в 16:04.

### Что появилось в этом сегменте

- **Баланс оружия** (Koan, Lestat, Alexmx, Yuriy): у АК74 снижены сила попадания и отдача, СВД больше не
  клинит, пистолеты и винтовки переведены на тип попадания `fire_wound`, перенастроены Винторез и LR300.
  Брошенное оружие и гранаты исчезают через 60 с вместо 180, в Artefact Hunt появился слот фонарика, защита
  от копирования SecuROM включена в релизных сборках.
- **Монстры** (Jim): кусающиеся монстры инициализируются в конструкторе и получили состояние бегства, алгоритм
  атаки отрядом убран, память и менеджеры сбрасываются при reinit. Гравитационная и телекинетическая атаки
  бюрера читают параметры из `M_burer.ltx`, телекинез пропускает неактивные физические оболочки, у гиганта
  свои звуки атаки и простоя.
- **Сталкеры и ALife** (Dima, Slipch, Oles): порог слышимости сталкера берётся из конфига, менеджер взгляда
  обновляется каждый кадр, ALife обновляет только офлайновые интерактивные объекты. Несколько assert'ов
  заменены ранним выходом с пометкой «hack», свободная анимация торса принудительно ставит тело в стойку.
- **Аномалии и артефакты** (Dandy, Mad Max, Oles): зоны можно скрыть от детектора, детектор узнаёт
  гравитационную зону, у света зон появилась высота. Частицы артефактов перебирают `pe00`–`pe02`, а потом
  закомментированы. HUD Artefact Hunt прячет индикаторы, метки карты вынесены в `map_location.h`.
- **Сеть и вертолёт** (Mad Max, Andy, Oles): `xrNetServer` считает отправленные байты, сглаженные байты в
  секунду и заблокированные отправки, статистику можно сбросить. Траектория патрулирования вертолёта выросла до
  200 ключей, минимальная дистанция ракетной атаки снижена до 15 м. Флаги физических объектов добавлены в
  сетевое состояние и через полтора часа снова закомментированы.

---

## Links / Ссылки

- [blender-xray](https://github.com/shibisty/blender-xray): X-Ray renderer museum in Blender / музей рендеров X-Ray в Blender
- [claude-commit-changer](https://github.com/shibisty/claude-commit-changer): the tool used to rewrite the commit messages / инструмент, которым переписаны сообщения коммитов
- [museum-notes](https://github.com/shibisty/xray-vss-archive/tree/museum-notes): method, build table, per-build texts / методика, таблица билдов, тексты билдов
- Source archive / исходный архив: [ixray-team/xray-vss-archive](https://github.com/ixray-team/xray-vss-archive)

[![Patreon](https://c5.patreon.com/external/logo/become_a_patron_button.png)](https://www.patreon.com/cw/shibisty)

If this project helps you, consider supporting its development on Patreon ❤️
