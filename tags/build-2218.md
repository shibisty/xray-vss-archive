X-Ray 1.0 build 2218 (xrCore 2005-01-28)

[![Patreon](https://c5.patreon.com/external/logo/become_a_patron_button.png)](https://www.patreon.com/cw/shibisty)

Part of the X-Ray renderer museum / часть музея рендеров X-Ray:
[blender-xray](https://github.com/shibisty/blender-xray) — the original X-Ray renderers inside Blender
(оригинальные рендеры X-Ray внутри Blender). Commit messages and tags written with
[claude-commit-changer](https://github.com/shibisty/claude-commit-changer).

## English

Six days after build 2212. Zmey clears out the old Lua scripts: about 80 files go, including the early monster
state machine, the helicopter and Rostok scripts and `lua_help.script`, and the remaining binders move to a shared
`db` registry. R2 splits its deferred shaders into high- and low-quality paths chosen by distance. It also tests
the hardware at start-up and falls back to R1. A benchmark mode, intro video experiments and per-renderer texture
filtering appear, and a new monster, the tushkano, arrives.
**Segment:** build-2212 → 2005-01-28 11:43 UTC, **418 check-ins**: Zmey 78, Oles 60, Slipch 33, Mad Max 32, Jim 32,
Dima 30, Alexmx 29, Dandy 23, Chugai 22, Stohe 17, Andy 17, Glory 12, Yuriy 10, Sidorovych 9, Prof 8, Vovan 5,
Koan 1.
**Engine:** DirectX 9, `xrCore.dll`, `xrRender_R1.dll`, `xrRender_R2.dll`, `xrSound.dll`, `xrCDB.dll`,
`xrParticles.dll`, `xrNetServer.dll`, `xrLUA.dll`, `xrXMLParser.dll`, `xrSE_Factory.dll`, `xrCPU_Pipe.dll`,
`ode.dll`, with the Ogg Vorbis and OpenAL DLLs and the .NET `xrLauncher.dll`.
**Binaries checked:** `xrCore.dll` was linked on 2005-01-28 at 12:25 UTC, `xrSound` and `xrLUA` at 12:26,
`XR_3DA.exe` at 12:33, `xrGame` at 12:37, `xrRender_R1` at 12:39 and `xrRender_R2` at 12:40. `xrSE_Factory` is from
01-25 and `ode` from 01-27. The original checkpoint, Dima's 16:15 check-in, is four hours after the core link, so
the tag was moved to Andy's 11:43 check-in, the last one before 12:25. Strings added at 14:33 and 14:44 are not in
the binaries. The archive also holds `fix2218.rar`, a later addition with files dated 2010.

### What appeared in this segment

- **Script cleanup** (Zmey, Chugai, Stohe, Dima): about 80 old Lua scripts are deleted in one day: the m_* monster AI,
  trader and commander schemes, helicopter and Rostok scripts and the 5700-line `lua_help.script`. Binders become
  `bind_monster`, `bind_stalker`, `bind_physic_object` and `bind_restrictor` around a new `db` registry, mutants get
  a Lua server class `se_monster`, and `_G.script` becomes the global namespace. Stohe starts a Lua state manager
  built on the action planner.
- **Physics schemes** (Dandy): new Lua schemes for idle, hit and impulse objects and surveillance cameras
  that track the actor in a view cone. Logic gets switch conditions for timers and NPCs in zones.
- **Rendering** (Oles): R2 deferred blenders get separate high- and low-quality paths chosen by screen-space
  distance, with the `r__dtex_range` and `r2_parallax_range` settings. R2 checks for pixel shader 2.0 and three render
  targets, and the engine falls back to R1 if R2 fails to load. LOD now depends on FOV and the new `r__geometry_lod`,
  texture filtering is set per renderer, and a 1600×900 video mode is added.
- **Benchmark and video** (Oles, Andy): a `-batch_benchmark` mode with a launcher form, looped demo playback and
  results that record the renderer. Intro video is tried through MCI and DirectShow, then turned off.
- **Game** (Jim, Dima, Slipch, Mad Max): the tushkano monster appears with its own community. Monsters flee from
  dangerous sounds, killers are recorded in spawns (spawn version 95) and humans get a group behaviour flag.
  `xr_resource` moves into `xrCore` and sounds can carry user data. Multiplayer gets anomaly sets and new prices.

## Русский

Шесть дней после билда 2212. Zmey вычищает старые скрипты на Lua: удалено около 80 файлов, в том числе ранняя
машина состояний монстров, скрипты вертолёта и Росток, а также `lua_help.script`. Оставшиеся биндеры переведены на
общий реестр `db`. R2 делит отложенные шейдеры на пути высокого и низкого качества, выбираемые по расстоянию. Ещё
он проверяет железо при запуске и откатывается на R1. Появились режим бенчмарка, эксперименты со вступительным
видео и фильтрация текстур отдельно для каждого рендера, а также новый монстр — тушкан.
**Сегмент:** build-2212 → 2005-01-28 11:43 UTC, **418 check-in'ов**: Zmey 78, Oles 60, Slipch 33, Mad Max 32, Jim 32,
Dima 30, Alexmx 29, Dandy 23, Chugai 22, Stohe 17, Andy 17, Glory 12, Yuriy 10, Sidorovych 9, Prof 8, Vovan 5,
Koan 1.
**Движок:** DirectX 9, `xrCore.dll`, `xrRender_R1.dll`, `xrRender_R2.dll`, `xrSound.dll`, `xrCDB.dll`,
`xrParticles.dll`, `xrNetServer.dll`, `xrLUA.dll`, `xrXMLParser.dll`, `xrSE_Factory.dll`, `xrCPU_Pipe.dll`,
`ode.dll`, DLL Ogg Vorbis и OpenAL и `xrLauncher.dll` на .NET.
**Сверено с бинарниками:** `xrCore.dll` слинкован 2005-01-28 в 12:25 UTC, `xrSound` и `xrLUA` — в 12:26,
`XR_3DA.exe` — в 12:33, `xrGame` — в 12:37, `xrRender_R1` — в 12:39, `xrRender_R2` — в 12:40. `xrSE_Factory` — от
01-25, `ode` — от 01-27. Исходная контрольная точка, check-in Dima в 16:15, на четыре часа позже линковки ядра,
поэтому тег перенесён на check-in Andy в 11:43 — последний до 12:25. Строк из check-in'ов в 14:33 и 14:44 в
бинарниках нет. В архиве также лежит `fix2218.rar` — позднее добавление с файлами 2010 года.

### Что появилось в этом сегменте

- **Чистка скриптов** (Zmey, Chugai, Stohe, Dima): за один день удалено около 80 старых скриптов на Lua: m_*-ИИ монстров,
  схемы торговца и командира, скрипты вертолёта и Ростка и `lua_help.script` на 5700 строк. Биндеры стали
  `bind_monster`, `bind_stalker`, `bind_physic_object` и `bind_restrictor` вокруг нового реестра `db`, у мутантов
  появился серверный класс на Lua `se_monster`, а `_G.script` стал глобальным пространством имён. Stohe начинает
  менеджер состояний на Lua поверх планировщика действий.
- **Физические схемы** (Dandy): новые схемы на Lua для покоя, попаданий и толчков объектов и для камер
  наблюдения, которые следят за актёром в конусе обзора. В логике появились условия переключения по таймеру и по
  NPC в зоне.
- **Рендер** (Oles): отложенные блендеры R2 получили отдельные пути высокого и низкого качества, выбираемые по
  экранному расстоянию, с настройками `r__dtex_range` и `r2_parallax_range`. R2 проверяет поддержку pixel shader 2.0 и
  трёх render target'ов, а движок откатывается на R1, если R2 не загрузился. LOD теперь зависит от FOV и новой
  настройки `r__geometry_lod`, фильтрация текстур задаётся отдельно для каждого рендера, добавлен режим 1600×900.
- **Бенчмарк и видео** (Oles, Andy): режим `-batch_benchmark` с формой в лаунчере, повторное проигрывание демо и
  результаты с указанием рендера. Вступительное видео пробуют через MCI и DirectShow, затем отключают.
- **Игра** (Jim, Dima, Slipch, Mad Max): появился тушкан со своим сообществом. Монстры убегают от опасных звуков,
  убийца записывается в спавн (версия спавна 95), у людей появился флаг группового поведения. `xr_resource`
  переехал в `xrCore`, а к звукам можно привязывать пользовательские данные. В мультиплеере появились наборы
  аномалий и новые цены.

---

## Links / Ссылки

- [blender-xray](https://github.com/shibisty/blender-xray): X-Ray renderer museum in Blender / музей рендеров X-Ray в Blender
- [claude-commit-changer](https://github.com/shibisty/claude-commit-changer): the tool used to rewrite the commit messages / инструмент, которым переписаны сообщения коммитов
- [museum-notes](https://github.com/shibisty/xray-vss-archive/tree/museum-notes): method, build table, per-build texts / методика, таблица билдов, тексты билдов
- Source archive / исходный архив: [ixray-team/xray-vss-archive](https://github.com/ixray-team/xray-vss-archive)

[![Patreon](https://c5.patreon.com/external/logo/become_a_patron_button.png)](https://www.patreon.com/cw/shibisty)

If this project helps you, consider supporting its development on Patreon ❤️
