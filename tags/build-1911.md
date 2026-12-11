X-Ray 1.0 build 1911 (xrCore 2004-09-24)

[![Patreon](https://c5.patreon.com/external/logo/become_a_patron_button.png)](https://www.patreon.com/cw/shibisty)

Part of the X-Ray renderer museum / часть музея рендеров X-Ray:
[blender-xray](https://github.com/shibisty/blender-xray) — the original X-Ray renderers inside Blender
(оригинальные рендеры X-Ray внутри Blender). Commit messages and tags written with
[claude-commit-changer](https://github.com/shibisty/claude-commit-changer).

## English

Nine days after build 1902. Dima replaces most `dynamic_cast` calls with `smart_cast`, which picks a static cast
when the types allow it and counts fallbacks in debug builds. The GameSpy query-and-reporting SDK enters the
multiplayer server, and network ports become configurable. The Lua script debugger grows into a small IDE with
SourceSafe integration. R2 renders the faces of point lights as partial spheres and tunes the shadow-map size
per light. The actor gets night vision, and the gulag script starts to hand out faction jobs.
**Segment:** build-1902 → 2004-09-24 16:27 UTC, **710 check-ins**: Lestat 148, Oles 65, Andy 58, Dandy 56,
Dima 53, Vortex 50, Alexmx 42, Slipch 37, Stohe 34, Mad Max 33, Yuriy 31, Jon 21, Chugai 20, Sidorovych 19,
Prof 18, Zmey 13, Jim 9, Rainbow 2, Koan 1.
**Engine:** DirectX 9, `xrCore.dll`, `xrRender_R1.dll`, `xrRender_R2.dll`, `xrSound.dll`, `xrCDB.dll`,
`xrParticles.dll`, `xrNetServer.dll`, `xrLUA.dll`, `xrXMLParser.dll`, `xrSE_Factory.dll`, `xrCPU_Pipe.dll`,
`ode.dll`, with the Ogg Vorbis and OpenAL DLLs.
**Binaries checked:** the core DLLs (`xrCore`, `xrCDB`, `xrLUA`, `xrSound`) were linked on 2004-09-24 at
16:56 UTC, `ode` at 16:56, `XR_3DA.exe` at 16:57, `xrSE_Factory` at 16:58, `xrGame` at 17:05 and both renderers
at 17:07. The original checkpoint, Dima's 19:38 check-in, is two and a half hours after the core link, so the tag
was moved to Dima's 16:27 check-in, the last one before 16:56. Jim's 13:08 debug strings and Mad Max's 15:22
`crouch_toggle` are in the binaries.

### What appeared in this segment

- **smart_cast** (Dima, Oles): a compile-time list of type pairs lets `smart_cast` use `static_cast` where a type
  is a base of another and `dynamic_cast` elsewhere. Game objects get virtual `cast_*` accessors, debug builds
  check the result against `dynamic_cast`, and console commands show how often the fallback is used.
- **Multiplayer and network** (Mad Max, Oles, Andy): the GameSpy QR2 SDK is imported and the server reports to
  it. The server tries ports 5445–5545, and clients read `port=` from their connect options. Andy builds the
  first Lua dialogs for the Last Standing mode: character selection, a header with score and round time, and
  scripted list windows.
- **Script debugger** (Andy): `xrScriptDebugIde` gets a Lua lexer with function colouring, SourceSafe status,
  diff and get-latest, find and replace, a function list, word completion, project folders and auto-indent.
  `lua_help.script` dumps every class exported to Lua.
- **R2 renderer** (Oles): partial point lights are drawn through a new sphere-part volume. The shadow-map size
  is chosen per light from its screen area, intensity and frustum, and bloom feeds the luminance pass.
- **Actor and weapons** (Dandy, Slipch, Mad Max): night vision gets a key, a post-process effect, sounds and a
  battery. Weapon recoil gains a horizontal component, hits push characters through the movement controller, and
  crouch can be toggled.
- **Scripts and AI** (Stohe, Zmey, Chugai, Jim, Dima): `gulag_tasks.script` gives faction members jobs on their
  territory, and `move_mgr.script` becomes a patrol state machine with waypoint sounds and searchlights. The bar
  gets scripted drinking and talking stalkers. Monsters get a step manager for footsteps and a profiled think
  loop, stalkers notice anomalies, and the game graph stores a section per level.
- **Balance** (Lestat, Yuriy, Prof): monster attacks, camera effects, grenade blasts, fire dispersion and the
  radiation post-process are tuned in well over a hundred check-ins.

## Русский

Девять дней после билда 1902. Dima заменяет большинство вызовов `dynamic_cast` на `smart_cast`, который
выбирает статическое приведение, когда это позволяют типы, и в отладочных сборках считает откаты к
`dynamic_cast`. В мультиплеерный сервер добавлен GameSpy SDK для запросов и отчётов, а сетевые порты стали
настраиваемыми. Отладчик скриптов Lua вырос в небольшую IDE с интеграцией SourceSafe. R2 рисует грани точечных
источников как части сфер и подбирает размер карты теней для каждого источника. У актёра появился прибор
ночного видения, а скрипт гулагов начал раздавать работы группировкам.
**Сегмент:** build-1902 → 2004-09-24 16:27 UTC, **710 check-in'ов**: Lestat 148, Oles 65, Andy 58, Dandy 56,
Dima 53, Vortex 50, Alexmx 42, Slipch 37, Stohe 34, Mad Max 33, Yuriy 31, Jon 21, Chugai 20, Sidorovych 19,
Prof 18, Zmey 13, Jim 9, Rainbow 2, Koan 1.
**Движок:** DirectX 9, `xrCore.dll`, `xrRender_R1.dll`, `xrRender_R2.dll`, `xrSound.dll`, `xrCDB.dll`,
`xrParticles.dll`, `xrNetServer.dll`, `xrLUA.dll`, `xrXMLParser.dll`, `xrSE_Factory.dll`, `xrCPU_Pipe.dll`,
`ode.dll` и DLL Ogg Vorbis и OpenAL.
**Сверено с бинарниками:** DLL ядра (`xrCore`, `xrCDB`, `xrLUA`, `xrSound`) слинкованы 2004-09-24 в 16:56 UTC,
`ode` — в 16:56, `XR_3DA.exe` — в 16:57, `xrSE_Factory` — в 16:58, `xrGame` — в 17:05, оба рендера — в 17:07.
Исходная контрольная точка, check-in Dima в 19:38, на два с половиной часа позже линковки ядра, поэтому тег
перенесён на check-in Dima в 16:27 — последний до 16:56. Отладочные строки Jim из правки в 13:08 и
`crouch_toggle` от Mad Max из правки в 15:22 в бинарниках есть.

### Что появилось в этом сегменте

- **smart_cast** (Dima, Oles): список пар типов, собранный на этапе компиляции, позволяет `smart_cast`
  использовать `static_cast`, когда один тип — база другого, и `dynamic_cast` в остальных случаях. У игровых
  объектов появились виртуальные методы `cast_*`, отладочные сборки сверяют результат с `dynamic_cast`, а
  консольные команды показывают, как часто срабатывает откат.
- **Мультиплеер и сеть** (Mad Max, Oles, Andy): импортирован GameSpy QR2 SDK, сервер отчитывается через него.
  Сервер перебирает порты 5445–5545, а клиенты читают `port=` из параметров подключения. Andy собирает первые
  диалоги на Lua для режима Last Standing: выбор персонажа, заголовок со счётом и временем раунда и скриптовые
  окна-списки.
- **Отладчик скриптов** (Andy): в `xrScriptDebugIde` появились лексер Lua с подсветкой функций, статус
  SourceSafe, сравнение и получение последней версии, поиск и замена, список функций, автодополнение слов, папки
  проекта и автоотступ. `lua_help.script` содержит дамп всех классов, экспортированных в Lua.
- **Рендер R2** (Oles): частичные точечные источники рисуются через новый объём в виде части сферы. Размер карты
  теней выбирается для каждого источника по его площади на экране, яркости и пирамиде видимости, а bloom
  передаётся в проход яркости.
- **Актёр и оружие** (Dandy, Slipch, Mad Max): у ночного видения появились клавиша, постэффект, звуки и батарея.
  У отдачи оружия появилась горизонтальная составляющая, попадания толкают персонажей через контроллер движения,
  а приседание можно переключать.
- **Скрипты и ИИ** (Stohe, Zmey, Chugai, Jim, Dima): `gulag_tasks.script` раздаёт членам группировки работы на их
  территории, а `move_mgr.script` стал конечным автоматом патруля со звуками на точках пути и прожекторами. В
  баре появились скриптовые сталкеры, которые пьют и разговаривают. У монстров появились менеджер шагов и
  профилируемый цикл мышления, сталкеры замечают аномалии, а игровой граф хранит секцию для каждого уровня.
- **Баланс** (Lestat, Yuriy, Prof): атаки монстров, эффекты камеры, взрывы гранат, разброс стрельбы и
  постэффект радиации настраиваются в сотне с лишним check-in'ов.

---

## Links / Ссылки

- [blender-xray](https://github.com/shibisty/blender-xray): X-Ray renderer museum in Blender / музей рендеров X-Ray в Blender
- [claude-commit-changer](https://github.com/shibisty/claude-commit-changer): the tool used to rewrite the commit messages / инструмент, которым переписаны сообщения коммитов
- [museum-notes](https://github.com/shibisty/xray-vss-archive/tree/museum-notes): method, build table, per-build texts / методика, таблица билдов, тексты билдов
- Source archive / исходный архив: [ixray-team/xray-vss-archive](https://github.com/ixray-team/xray-vss-archive)

[![Patreon](https://c5.patreon.com/external/logo/become_a_patron_button.png)](https://www.patreon.com/cw/shibisty)

If this project helps you, consider supporting its development on Patreon ❤️
