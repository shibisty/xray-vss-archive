X-Ray 1.0 build 1994 (xrCore 2004-12-16)

[![Patreon](https://c5.patreon.com/external/logo/become_a_patron_button.png)](https://www.patreon.com/cw/shibisty)

Part of the X-Ray renderer museum / часть музея рендеров X-Ray:
[blender-xray](https://github.com/shibisty/blender-xray) — the original X-Ray renderers inside Blender
(оригинальные рендеры X-Ray внутри Blender). Commit messages and tags written with
[claude-commit-changer](https://github.com/shibisty/claude-commit-changer).

## English

Three weeks after build 1971. The Escape tutorial takes shape: the trader, Wolf's camp, the wounded stalker, the
helicopter attack, artefact quests and level tips are scripted in Lua and XML. Zmey's `xr_logic` lets designers
switch NPC schemes from config sections with info-portion conditions, and gulags get jobs for Escape, Garbage and
Agroprom. Belt artefacts start to affect the actor, monsters get species relations, morale and a vampire attack
for the bloodsucker, and new anomalies arrive. Satan builds the multiplayer and options menus in Lua, the first
English string tables and an InstallShield project appear, and R2 gets motion blur.
**Segment:** build-1971 → 2004-12-16 19:02 UTC, **2515 check-ins**: Satan 334, Stohe 326, Dima 245, Lestat 203,
Slipch 202, Mad Max 153, Dandy 150, Yuriy 143, Jim 121, Chugai 104, Sidorovych 102, Oles 100, Alexmx 91, Zmey 87,
Jon 80, Andy 42, Prof 15, Koan 6, Shyshkin 5, Glory 4, Gkhola 1, Aza 1.
**Engine:** DirectX 9, `xrCore.dll`, `xrRender_R1.dll`, `xrRender_R2.dll`, `xrSound.dll`, `xrCDB.dll`,
`xrParticles.dll`, `xrNetServer.dll`, `xrLUA.dll`, `xrXMLParser.dll`, `xrSE_Factory.dll`, `xrCPU_Pipe.dll`,
`ode.dll`, with the Ogg Vorbis and OpenAL DLLs and the .NET `xrLauncher.dll`.
**Binaries checked:** the core DLLs (`xrCore`, `xrLUA`, `xrCDB`, `xrSound`) were linked on 2004-12-16 at
19:05 UTC, `XR_3DA.exe` at 19:07, `xrRender_R1` at 19:08, `xrRender_R2` at 19:09, `ode` at 19:59 and `xrGame` at
20:32. The original checkpoint, Stohe's 20:14 check-in, is an hour after the core link, so the tag was moved to
Chugai's 19:02 check-in, the last one before 19:05. Alexmx's 17:56 file-age strings are in the binaries. `xrGame`
was linked later and also has Dima's 19:41 `-anews` switch.

### What appeared in this segment

- **Escape tutorial and level scripts** (Stohe, Chugai, Jon, Sidorovych): the Escape trader becomes a chain of
  remark sections that teaches the PDA and map, and the camp, the wounded stalker and the helicopter attack are
  scripted around info portions. Garbage and Agroprom get gulags, raids, a helicopter crash and a factory battle.
  Level tips and a news manager send messages to the PDA, and tasks and dialogs move into per-level files.
- **NPC logic** (Zmey, Stohe, Dima): `xr_logic` switches schemes by config sections and condition lists over info
  portions, and `modules.script` loads all schemes. New schemes cover remarks, deaths, doors, tests and patrols,
  and NPC sounds move to recorded `characters_voice` themes. Stalkers see the actor by light level, panic,
  carry weapons on their backs and use torches at night.
- **Items and anomalies** (Dandy, Slipch, Yuriy): artefacts on the belt restore or drain health, power and
  radiation and absorb hits, and an artefact panel appears on the HUD. The amoeba, hair and visual anomalies,
  minefields, explosive barrels, destroyable physics objects and triggers arrive. Weapons get attachable
  silencers, HUD inertia and a long balance pass.
- **Monsters** (Jim, Lestat): monster state managers become templates, and monsters get morale, species-based
  relations, run attacks and a die-in-anomaly sound. The bloodsucker gets a vampire attack that takes control of
  the actor, and Lestat tunes per-bone hit tables in hundreds of check-ins.
- **UI and multiplayer** (Satan, Mad Max, Andy): Lua menus get multiplayer find and create dialogs with game type,
  map and options tabs, an options dialog with profile, video, sound, game and controls tabs, a combo box and
  three-texture buttons. A stance icon appears on the HUD. Multiplayer gets server-controlled hits, frozen
  respawn points and invincibility after respawn.
- **Engine and rendering** (Oles, Alexmx, Slipch): R1 and R2 share per-object lighting through `CROS_impl`, and
  R2 gets motion blur, a fallback for hardware without mixed-depth targets, editor wire shaders and new lightmap
  blenders. `xrLC` writes tangents and binormals. Skeleton motions skip constant keys, physics objects get collision
  groups, and ODE ignores invalid forces.
- **Localisation and packaging** (Stohe, Alexmx, Andy): English string tables appear next to the Russian ones, and
  an InstallShield project starts. `xrCompress` gets more `-diff` options.

## Русский

Три недели после билда 1971. Складывается обучение на Кордоне: торговец, лагерь Волка, раненый сталкер, атака
вертолёта, задания на артефакты и подсказки уровня написаны на Lua и XML. `xr_logic` от Zmey позволяет дизайнерам
переключать схемы NPC через секции конфигов с условиями по info portion'ам, а у гулагов появились работы для
Кордона, Свалки и Агропрома. Артефакты на поясе начинают влиять на актёра, у монстров появились отношения по видам,
мораль и вампирская атака кровососа, добавлены новые аномалии. Satan собирает на Lua меню мультиплеера и
настроек, появились первые английские таблицы строк и проект InstallShield, а в R2 — размытие в движении.
**Сегмент:** build-1971 → 2004-12-16 19:02 UTC, **2515 check-in'ов**: Satan 334, Stohe 326, Dima 245, Lestat 203,
Slipch 202, Mad Max 153, Dandy 150, Yuriy 143, Jim 121, Chugai 104, Sidorovych 102, Oles 100, Alexmx 91, Zmey 87,
Jon 80, Andy 42, Prof 15, Koan 6, Shyshkin 5, Glory 4, Gkhola 1, Aza 1.
**Движок:** DirectX 9, `xrCore.dll`, `xrRender_R1.dll`, `xrRender_R2.dll`, `xrSound.dll`, `xrCDB.dll`,
`xrParticles.dll`, `xrNetServer.dll`, `xrLUA.dll`, `xrXMLParser.dll`, `xrSE_Factory.dll`, `xrCPU_Pipe.dll`,
`ode.dll`, DLL Ogg Vorbis и OpenAL и `xrLauncher.dll` на .NET.
**Сверено с бинарниками:** DLL ядра (`xrCore`, `xrLUA`, `xrCDB`, `xrSound`) слинкованы 2004-12-16 в 19:05 UTC,
`XR_3DA.exe` — в 19:07, `xrRender_R1` — в 19:08, `xrRender_R2` — в 19:09, `ode` — в 19:59, `xrGame` — в 20:32.
Исходная контрольная точка, check-in Stohe в 20:14, на час позже линковки ядра, поэтому тег перенесён на check-in
Chugai в 19:02 — последний до 19:05. Строки о времени файлов из правки Alexmx в 17:56 в бинарниках есть. `xrGame`
слинкован позже, и в нём есть ещё ключ `-anews` из правки Dima в 19:41.

### Что появилось в этом сегменте

- **Обучение на Кордоне и скрипты уровней** (Stohe, Chugai, Jon, Sidorovych): торговец на Кордоне стал цепочкой
  секций-реплик, которая учит пользоваться PDA и картой, а лагерь, раненый сталкер и атака вертолёта построены
  вокруг info portion'ов. На Свалке и в Агропроме появились гулаги, рейды, падение вертолёта и бой на заводе.
  Подсказки уровня и менеджер новостей отправляют сообщения в PDA, а задания и диалоги разнесены по файлам уровней.
- **Логика NPC** (Zmey, Stohe, Dima): `xr_logic` переключает схемы по секциям конфига и спискам условий по info
  portion'ам, а `modules.script` загружает все схемы. Новые схемы — реплики, смерть, двери, тесты и патрули, а
  звуки NPC переведены на записанные темы `characters_voice`. Сталкеры видят актёра в зависимости от освещённости,
  паникуют, носят оружие за спиной и ночью включают фонари.
- **Предметы и аномалии** (Dandy, Slipch, Yuriy): артефакты на поясе восстанавливают или отнимают здоровье, силы
  и радиацию и поглощают попадания, на HUD появилась панель артефактов. Добавлены аномалии «амёба», «волосы» и
  визуальные аномалии, минные поля, взрывоопасные бочки, разрушаемые физические объекты и триггеры. У оружия
  появились съёмные глушители и инерция HUD, прошёл большой проход по балансу.
- **Монстры** (Jim, Lestat): менеджеры состояний монстров стали шаблонами, у монстров появились мораль, отношения
  по видам, атаки на бегу и звук гибели в аномалии. Кровосос получил вампирскую атаку, перехватывающую управление
  актёром, а Lestat настраивает таблицы попаданий по костям в сотнях check-in'ов.
- **Интерфейс и мультиплеер** (Satan, Mad Max, Andy): в меню на Lua появились диалоги поиска и создания сервера
  с вкладками режима игры, карты и настроек, диалог настроек с вкладками профиля, видео, звука, игры и
  управления, выпадающий список и кнопки с тремя текстурами. На HUD появился значок позы. В мультиплеере
  появились попадания под контролем сервера, замороженные точки возрождения и неуязвимость после возрождения.
- **Движок и рендер** (Oles, Alexmx, Slipch): R1 и R2 используют общее освещение объектов через `CROS_impl`, а в
  R2 появились размытие в движении, запасной путь для железа без render target'ов со смешанной глубиной, шейдеры
  каркаса для редактора и новые блендеры лайтмап. `xrLC` пишет тангенсы и бинормали. Анимации скелета пропускают
  постоянные ключи, у физических объектов появились группы столкновений, а ODE игнорирует некорректные силы.
- **Локализация и упаковка** (Stohe, Alexmx, Andy): рядом с русскими появились английские таблицы строк, начат
  проект InstallShield. У `xrCompress` появились новые параметры режима `-diff`.

---

## Links / Ссылки

- [blender-xray](https://github.com/shibisty/blender-xray): X-Ray renderer museum in Blender / музей рендеров X-Ray в Blender
- [claude-commit-changer](https://github.com/shibisty/claude-commit-changer): the tool used to rewrite the commit messages / инструмент, которым переписаны сообщения коммитов
- [museum-notes](https://github.com/shibisty/xray-vss-archive/tree/museum-notes): method, build table, per-build texts / методика, таблица билдов, тексты билдов
- Source archive / исходный архив: [ixray-team/xray-vss-archive](https://github.com/ixray-team/xray-vss-archive)

[![Patreon](https://c5.patreon.com/external/logo/become_a_patron_button.png)](https://www.patreon.com/cw/shibisty)

If this project helps you, consider supporting its development on Patreon ❤️
