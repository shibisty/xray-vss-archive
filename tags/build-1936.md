X-Ray 1.0 build 1936 (xrCore 2004-10-19)

[![Patreon](https://c5.patreon.com/external/logo/become_a_patron_button.png)](https://www.patreon.com/cw/shibisty)

Part of the X-Ray renderer museum / часть музея рендеров X-Ray:
[blender-xray](https://github.com/shibisty/blender-xray) — the original X-Ray renderers inside Blender
(оригинальные рендеры X-Ray внутри Blender). Commit messages and tags written with
[claude-commit-changer](https://github.com/shibisty/claude-commit-changer).

## English

One day after build 1935. ALife spawning is reworked around spawn groups with probabilities, intervals and flags,
and the spawn format moves from version 81 to 85 in two days. Character descriptions split into one XML file per
community, and `game_relations.ltx` defines the communities. Alexmx turns QSlim into a progressive-mesh library,
ladder climbing is reworked, and R2 gets a tone-mapping switch and a detail-map blender.
**Segment:** build-1935 → 2004-10-19 18:17 UTC, **145 check-ins**: Dima 37, Stohe 29, Dandy 28, Oles 13,
Slipch 7, Jon 6, Jim 5, Zmey 4, Mad Max 4, Alexmx 4, Sidorovych 3, Prof 3, Chugai 2.
**Engine:** DirectX 9, `xrCore.dll`, `xrRender_R1.dll`, `xrRender_R2.dll`, `xrSound.dll`, `xrCDB.dll`,
`xrParticles.dll`, `xrNetServer.dll`, `xrLUA.dll`, `xrXMLParser.dll`, `xrSE_Factory.dll`, `xrCPU_Pipe.dll`,
`ode.dll`, with the Ogg Vorbis and OpenAL DLLs.
**Binaries checked:** ⚠️ none could be read. The 7z archive fails with data errors on all 70 binaries. Its
listing dates `xrCore`, `xrCDB` and `xrSound` 2004-10-20 11:22 (the packer's local time), the renderers 10-20 and
10-21, `xrGame` 10-23 and `XR_3DA.exe` 10-24. The tag stays on Stohe's 18:17 check-in, the last one on 10-19,
the build's date; nothing was committed until 10-20 06:15. If the core was relinked on 10-20, the source snapshot
may include some of that morning's check-ins.

### What appeared in this segment

- **ALife spawning** (Dima): spawn groups get a probability, minimum and maximum spawn intervals, a control
  section and flags (active, on surge only, single item, only if destroyed, single time). A server-entity wrapper
  saves spawns and their update packets in chunks, the surge splits into steps, and the spawn registry builds
  root spawns. The spawn format goes from version 81 to 85.
- **Communities** (Dandy, Stohe, Prof): character descriptions move into files per community (Duty, ecologists,
  killers, Monolith, military, stalkers, Freedom, bandits), each entry gets a class and community, and
  `game_relations.ltx` uses the new community names. New outfits are added for bandits, the army and Freedom.
- **Tools and compiler** (Alexmx, Oles): `xrQSlim` becomes a library for sliding-window progressive meshes with a
  small C API. `xrLC` normalises normals in double precision and blends face normals into direct lighting.
- **Rendering** (Oles): R2 gets tone-mapping console variables and a fog-colour constant, and a new detail-map
  blender (`BmmD`) gets an R2 deferred path.
- **Gameplay** (Slipch, Stohe, Zmey, Mad Max): ladder climbing gets its own camera and better axis detection. New
  NPC profiles and a zone-guard scheme are scripted, and the network server starts IP ban support.

## Русский

Один день после билда 1935. Спавн ALife переделан вокруг групп спавна с вероятностями, интервалами и флагами, а
формат спавна за два дня прошёл от версии 81 до 85. Описания персонажей разнесены по XML-файлам для каждой
группировки, а `game_relations.ltx` задаёт группировки. Alexmx превращает QSlim в библиотеку прогрессивных
мешей, лазание по лестницам переделано, а в R2 появились переключатель тонмаппинга и блендер детальных карт.
**Сегмент:** build-1935 → 2004-10-19 18:17 UTC, **145 check-in'ов**: Dima 37, Stohe 29, Dandy 28, Oles 13,
Slipch 7, Jon 6, Jim 5, Zmey 4, Mad Max 4, Alexmx 4, Sidorovych 3, Prof 3, Chugai 2.
**Движок:** DirectX 9, `xrCore.dll`, `xrRender_R1.dll`, `xrRender_R2.dll`, `xrSound.dll`, `xrCDB.dll`,
`xrParticles.dll`, `xrNetServer.dll`, `xrLUA.dll`, `xrXMLParser.dll`, `xrSE_Factory.dll`, `xrCPU_Pipe.dll`,
`ode.dll` и DLL Ogg Vorbis и OpenAL.
**Сверено с бинарниками:** ⚠️ ни один не читается. Архив 7z выдаёт ошибки данных на всех 70 бинарниках. В его
оглавлении `xrCore`, `xrCDB` и `xrSound` датированы 2004-10-20 11:22 (местное время упаковщика), рендеры — 20 и
21.10, `xrGame` — 23.10, `XR_3DA.exe` — 24.10. Тег оставлен на check-in'е Stohe в 18:17 — последнем за 19.10,
дату билда; следующие правки появились только 20.10 в 06:15. Если ядро перелинковали 20.10, исходники билда могут
включать часть утренних check-in'ов этого дня.

### Что появилось в этом сегменте

- **Спавн ALife** (Dima): у групп спавна появились вероятность, минимальный и максимальный интервалы, секция
  управления и флаги (активна, только при выбросе, один предмет, только после уничтожения, однократно). Обёртка
  серверных сущностей сохраняет спавны и их пакеты обновления по чанкам, выброс разбит на шаги, а реестр спавна
  строит корневые спавны. Формат спавна прошёл от версии 81 до 85.
- **Группировки** (Dandy, Stohe, Prof): описания персонажей разнесены по файлам группировок («Долг», экологи,
  наёмники, «Монолит», военные, сталкеры, «Свобода», бандиты), у каждой записи появились класс и группировка, а
  `game_relations.ltx` использует новые имена группировок. Добавлены костюмы для бандитов, армии и «Свободы».
- **Инструменты и компилятор** (Alexmx, Oles): `xrQSlim` стал библиотекой прогрессивных мешей со скользящим
  окном и небольшим C API. `xrLC` нормализует нормали в двойной точности и подмешивает нормаль грани в прямое
  освещение.
- **Рендер** (Oles): в R2 появились консольные переменные тонмаппинга и константа цвета тумана, а новый блендер
  детальных карт (`BmmD`) получил путь для deferred-рендера R2.
- **Геймплей** (Slipch, Stohe, Zmey, Mad Max): у лазания по лестницам своя камера и лучшее определение оси.
  Добавлены новые профили NPC и схема охраны зоны на Lua, а сетевой сервер начал поддерживать бан по IP.

---

## Links / Ссылки

- [blender-xray](https://github.com/shibisty/blender-xray): X-Ray renderer museum in Blender / музей рендеров X-Ray в Blender
- [claude-commit-changer](https://github.com/shibisty/claude-commit-changer): the tool used to rewrite the commit messages / инструмент, которым переписаны сообщения коммитов
- [museum-notes](https://github.com/shibisty/xray-vss-archive/tree/museum-notes): method, build table, per-build texts / методика, таблица билдов, тексты билдов
- Source archive / исходный архив: [ixray-team/xray-vss-archive](https://github.com/ixray-team/xray-vss-archive)

[![Patreon](https://c5.patreon.com/external/logo/become_a_patron_button.png)](https://www.patreon.com/cw/shibisty)

If this project helps you, consider supporting its development on Patreon ❤️
