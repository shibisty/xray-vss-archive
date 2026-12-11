X-Ray 1.0 build 2215 (xrCore 2005-04-25)

[![Patreon](https://c5.patreon.com/external/logo/become_a_patron_button.png)](https://www.patreon.com/cw/shibisty)

Part of the X-Ray renderer museum / часть музея рендеров X-Ray:
[blender-xray](https://github.com/shibisty/blender-xray) — the original X-Ray renderers inside Blender
(оригинальные рендеры X-Ray внутри Blender). Commit messages and tags written with
[claude-commit-changer](https://github.com/shibisty/claude-commit-changer).

## English

Ten days after build 2205. The sky is rebuilt: clouds get their own hemisphere dome, shader and colours, and the
environment gains ambient sounds and particles played around the camera, switched by an indoor test based on
hemisphere lighting. Portals fade out instead of popping in both renderers. Binoculars start framing visible
enemies, the mouse wheel changes scope zoom, and the actor gets light and noise bars. Multiplayer server options
turn into console variables, and the client is now asked for its build version when it connects.
**Segment:** build-2205 → 2005-04-25 13:36 UTC, **349 check-ins**: Andy 51, Oles 49, Mad Max 49, Alexmx 44,
Slipch 34, Sidorovych 25, Jim 20, Chugai 12, Yuriy 9, Satan 9, Stohe 7, Krondor 7, Dima 7, Version 6, Rainbow 6,
Prof 4, Zmey 3, Vovan 3, Koan 3, Shyshkin 1.
**Engine:** DirectX 9, `xrCore.dll`, `xrRender_R1.dll`, `xrRender_R2.dll`, `xrSound.dll`, `xrCDB.dll`,
`xrParticles.dll`, `xrNetServer.dll`, `xrLUA.dll`, `xrXMLParser.dll`, `xrSE_Factory.dll`, `xrCPU_Pipe.dll`,
`ode.dll`, the dedicated server `Stalker_net.exe`, with the Ogg Vorbis and OpenAL DLLs.
**Binaries checked:** the archive is a 2009 repack ("MODDED XRAY ENGINE BUILD 2215"), but the PE link times are
original. `xrCore.dll` was linked on 2005-04-25 at 14:34 UTC, `XR_3DA.exe` and `xrCPU_Pipe` at 14:37,
`Stalker_net.exe` and the compilers at 14:42, `xrSE_Factory` at 14:44, `xrRender_R1` at 14:45, `xrRender_R2` and
`xrAI` at 14:46 and `xrGame` at 14:50. Oles's 14:01 change to R1 (the `-newtc` switch) is not in `xrRender_R1`, and
Satan's 14:19 chat changes are not in `xrGame`, so the sources were taken before 14:01. The tag was moved from
Andy's 15:15 check-in to Andy's 13:36 check-in, the last one before that. The same engine DLLs also lie in the
"build 2205" archive, byte for byte (see build-2205).

### What appeared in this segment

- **Sky and weather** (Alexmx, Oles): `CEnvironment::RenderFirst` splits into `RenderSky` and `RenderClouds`. The
  cloud dome is built from the new `xrHemisphere` direction tables (26, 91 and 196 directions) with its own `clouds`
  shader, `clouds_color` and two wind directions in the vertex colour. Weather config splits into `env_ambient.ltx`,
  `flares.ltx` and `thunderbolt.ltx`, and the new `CEnvAmbient` plays sounds and particles around the camera.
- **Rendering** (Oles): portal fade in `CPortalTraverser::fade_render` for R1 and R2, `get_luminocity_hemi()` in
  the light tracker for indoor detection, shader includes from a `shared\` folder, `IRender_Visual::Depart()` for
  pooled visuals. Particle queues move from `IGame_Level` to `IGame_Persistent`. Level compiler format goes to 14.
- **Weapons and actor** (Andy, Mad Max): binoculars mark visible enemies with corner frames (`CBinocularsVision`),
  the mouse wheel changes scope zoom in three steps, scope and silencer bones show on the HUD model. Explosions
  muffle the sound and add a post-process (`SndShockEffector`). The HUD gets luminosity and noise bars, and holding
  CapsLock shows player names in team deathmatch.
- **Multiplayer** (Mad Max): server options move into console variables (`sv_friendlyfire`, `sv_dmgblock`,
  `sv_voting_enabled`) synchronised to clients. The connection gains `M_AUTH_CHALLENGE` with separate GameSpy
  CD-key and build-version checks. A railroad map is added.
- **AI and physics** (Jim, Slipch, Chugai): monsters can jump over physics objects, first on the chimera. Corpses
  are placed by the new `CPHActivationShape` when ragdolls activate. A GOAP combat scheme `xr_combat_camper.script`
  appears.
- **UI and scripts** (Satan, Andy, Stohe, Koan): text is laid out by new `CUILine`/`CUISubLine` with coloured parts
  and wrapping, fonts are recreated on the new device-reset event, and the cursor draws through `CUIStaticItem`.
  NPC voice themes move into `script_sound.ltx`, Military quests get their own `mil_tasks.script`, and the level
  list in `game.ltx` is renumbered.

## Русский

Десять дней после билда 2205. Небо переделано: облака получили свой полусферический купол, шейдер и цвета, а
окружение — фоновые звуки и частицы вокруг камеры, которые включаются по проверке «в помещении» на основе
полусферического освещения. Порталы в обоих рендерах теперь плавно гаснут, а не появляются рывком. Бинокль начал
обводить видимых врагов, колесо мыши меняет кратность прицела, у актёра появились шкалы освещённости и шума.
Настройки сервера мультиплеера стали консольными переменными, а при подключении клиента теперь спрашивают версию
билда.
**Сегмент:** build-2205 → 2005-04-25 13:36 UTC, **349 check-in'ов**: Andy 51, Oles 49, Mad Max 49, Alexmx 44,
Slipch 34, Sidorovych 25, Jim 20, Chugai 12, Yuriy 9, Satan 9, Stohe 7, Krondor 7, Dima 7, Version 6, Rainbow 6,
Prof 4, Zmey 3, Vovan 3, Koan 3, Shyshkin 1.
**Движок:** DirectX 9, `xrCore.dll`, `xrRender_R1.dll`, `xrRender_R2.dll`, `xrSound.dll`, `xrCDB.dll`,
`xrParticles.dll`, `xrNetServer.dll`, `xrLUA.dll`, `xrXMLParser.dll`, `xrSE_Factory.dll`, `xrCPU_Pipe.dll`,
`ode.dll`, выделенный сервер `Stalker_net.exe`, DLL Ogg Vorbis и OpenAL.
**Сверено с бинарниками:** архив — перепаковка 2009 года («MODDED XRAY ENGINE BUILD 2215»), но время линковки в
PE оригинальное. `xrCore.dll` слинкован 2005-04-25 в 14:34 UTC, `XR_3DA.exe` и `xrCPU_Pipe` — в 14:37,
`Stalker_net.exe` и компиляторы — в 14:42, `xrSE_Factory` — в 14:44, `xrRender_R1` — в 14:45, `xrRender_R2` и
`xrAI` — в 14:46, `xrGame` — в 14:50. Правки Oles в R1 от 14:01 (ключ `-newtc`) в `xrRender_R1` нет, правок чата
Satan от 14:19 нет в `xrGame`, значит исходники взяты до 14:01. Тег перенесён с check-in'а Andy в 15:15 на
check-in Andy в 13:36 — последний до этого момента. Те же DLL движка байт в байт лежат и в архиве «билда 2205»
(см. build-2205).

### Что появилось в этом сегменте

- **Небо и погода** (Alexmx, Oles): `CEnvironment::RenderFirst` разделён на `RenderSky` и `RenderClouds`. Купол
  облаков строится по новым таблицам направлений `xrHemisphere` (26, 91 и 196 направлений) со своим шейдером
  `clouds`, параметром `clouds_color` и двумя направлениями ветра в цвете вершин. Конфиг погоды разделён на
  `env_ambient.ltx`, `flares.ltx` и `thunderbolt.ltx`, новый `CEnvAmbient` проигрывает звуки и частицы вокруг камеры.
- **Рендер** (Oles): плавное гашение порталов в `CPortalTraverser::fade_render` для R1 и R2,
  `get_luminocity_hemi()` в трекере освещения для определения помещений, подключение шейдеров из папки `shared\`,
  `IRender_Visual::Depart()` для визуалов из пула. Очереди частиц переехали из `IGame_Level` в `IGame_Persistent`.
  Формат компилятора уровней поднят до 14.
- **Оружие и актёр** (Andy, Mad Max): бинокль обводит видимых врагов уголками (`CBinocularsVision`), колесо мыши
  меняет кратность прицела в три шага, кости прицела и глушителя показываются на модели в HUD. Взрывы глушат звук и
  добавляют пост-эффект (`SndShockEffector`). В HUD появились шкалы освещённости и шума, а в командном deathmatch по
  зажатому CapsLock видны имена игроков.
- **Мультиплеер** (Mad Max): настройки сервера стали консольными переменными (`sv_friendlyfire`, `sv_dmgblock`,
  `sv_voting_enabled`) с синхронизацией на клиентов. В подключении появился `M_AUTH_CHALLENGE` с раздельной
  проверкой CD-ключа GameSpy и версии билда. Добавлена карта railroad.
- **ИИ и физика** (Jim, Slipch, Chugai): монстры научились перепрыгивать физические объекты, первой — химера. Трупы
  при включении ragdoll расставляются новым `CPHActivationShape`. Появилась боевая схема на GOAP
  `xr_combat_camper.script`.
- **Интерфейс и скрипты** (Satan, Andy, Stohe, Koan): текст раскладывают новые `CUILine`/`CUISubLine` с цветными
  частями и переносом, шрифты пересоздаются по новому событию сброса устройства, курсор рисуется через
  `CUIStaticItem`. Голосовые темы NPC переехали в `script_sound.ltx`, у квестов Военных складов появился свой
  `mil_tasks.script`, список уровней в `game.ltx` перенумерован.

---

## Links / Ссылки

- [blender-xray](https://github.com/shibisty/blender-xray): X-Ray renderer museum in Blender / музей рендеров X-Ray в Blender
- [claude-commit-changer](https://github.com/shibisty/claude-commit-changer): the tool used to rewrite the commit messages / инструмент, которым переписаны сообщения коммитов
- [museum-notes](https://github.com/shibisty/xray-vss-archive/tree/museum-notes): method, build table, per-build texts / методика, таблица билдов, тексты билдов
- Source archive / исходный архив: [ixray-team/xray-vss-archive](https://github.com/ixray-team/xray-vss-archive)

[![Patreon](https://c5.patreon.com/external/logo/become_a_patron_button.png)](https://www.patreon.com/cw/shibisty)

If this project helps you, consider supporting its development on Patreon ❤️
