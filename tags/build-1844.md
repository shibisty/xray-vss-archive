X-Ray 1.0 build 1844 (xrCore 2004-02-19)

[![Patreon](https://c5.patreon.com/external/logo/become_a_patron_button.png)](https://www.patreon.com/cw/shibisty)

Part of the X-Ray renderer museum / часть музея рендеров X-Ray:
[blender-xray](https://github.com/shibisty/blender-xray) — the original X-Ray renderers inside Blender
(оригинальные рендеры X-Ray внутри Blender). Commit messages and tags written with
[claude-commit-changer](https://github.com/shibisty/claude-commit-changer).

## English

Nine days after build 1835, the busiest segment of the month. R2 drops its NV3x path, gets a separate float
depth target and starts parallax mapping. Skinning gets a hand-written SSE path. Object names become shared
strings across the engine. The first helicopter, attachable items (radio, walkie-talkie) and data-driven
post-process effects for anomalies and monster attacks appear.
**Segment:** build-1835 → 2004-02-19 13:12 UTC, **978 check-ins**: Sidorovych 224, Dima 201, Oles 130, Jim 88,
Alexmx 73, Slipch 66, Rainbow 56, Prof 47, Koan 22, Dandy 21, Mad Max 17, Manowar 16, Dk 9, Zmey 8.
**Engine:** DirectX 9, `xrCore.dll`, `xrRender_R1.dll`, `xrRender_R2.dll`, `xrSound.dll`, `xrCDB.dll`,
`ParticleDLL.dll`, `xrCPU_Pipe.dll`, `xrLUA.dll`, `xrXMLParser.dll`, with the Ogg Vorbis DLLs.
**Binaries checked:** the archive is a RAR with an inner 7z and `patch_scripts.7z`. `xrCore`, `xrCDB`, `xrLUA`,
`xrSound` and `XR_3DA.exe` were linked on 2004-02-19 at 13:18 UTC. `xrCore.dll` has the `__DATE__` "Feb 19 2004",
which is build 1844. Both renderers were relinked at 16:01, and `xrGame.dll` after midnight (02-20 01:27). R2
already has Oles's 12:54 `s_depth` sampler. The original checkpoint (20:58 UTC) is after the core link, so the
tag was moved to the last check-in before it (Sidorovych, 13:12 UTC).

### What appeared in this segment

- **R2 renderer** (Oles): the NV3x "MET" path is removed. Depth goes to its own R32F target (`rt_Depth`),
  which decompression and combining read. Parallax mapping arrives: an extra `_bumpX` texture is built from the
  normal map, with an `r2_parallax_h` console variable. Trees get shadow passes. The material lookup table is
  stored as A8L8.
- **R1 renderer:** shadows are cached for 30 seconds. Glows become camera-facing quads in world space and are
  skipped behind the camera. Shader constants support 4x2 matrices and are aligned to 16 bytes.
- **Engine:** skinning gets an SSE path written in inline assembler (Manowar, Oles). Object names, sections
  and visuals become shared strings (`ref_str`), and the ini reader accepts them. Skeleton bones are looked
  up in sorted vectors. Particle actions become an exported list stored as raw data until compiled. Particle
  systems start playing at the beginning of the frame. The scheduler gets a load balance setting.
  `-no_dp3`, `-novs`, `-multipass` and `-emu_fog` command-line switches are removed.
- **Physics** (Slipch): ODE uses a quad tree space. The triangle collider is split into box, cylinder and sphere
  files. Every game object can set up its own physics shell. Physics time can be scaled (`ph_timefactor`).
- **Game objects:** the first helicopter, with a scripted motion path and engine sound. Attachable items follow a
  bone (walkie-talkie on the head, radio in the hand). The actor gets a pickup mode and torso animations for
  seven weapon slots. Bolts become server entities (`SPAWN_VERSION` 51). Weapons send their ammo type and state
  over the network. Map markers from info portions can follow objects.
- **Post-processing:** anomalies, monster attacks and explosions use effects described in config
  (`[postprocess_new]`, duality, blur, gray, noise, colours) instead of hard-coded calls. Bloodsucker and
  explosion camera shakes are added.
- **AI** (Dima, Jim): stalkers get new states for checking anomalies and hidden enemies. Level vertex search is
  faster. The AI compiler renumbers `level.ai` nodes by position (`XRAI_CURRENT_VERSION` 6), and spawn merging
  runs per level in threads. Monsters align pitch to the ground, turn their heads and walk away from bad paths.
- **Lua and levels** (Sidorovych, Zmey, Rainbow): scripts can explode grenades, set the game time, use looped and
  2D sounds, and drive monster movement. New scenarios include monster attack waves, chasers and patrols with
  random sounds. The weather and lens flares are retuned many times.
- **Editors** (Alexmx): the Level Editor saves each tool to its own file and plays object animations. The
  Particle Editor gets a text parser for effects.

## Русский

Девять дней после билда 1835 — самый насыщенный сегмент месяца. R2 отказывается от пути для NV3x, получает
отдельную float-цель глубины и начинает parallax mapping. У скиннинга появился путь на SSE, написанный вручную.
Имена объектов по всему движку становятся разделяемыми строками. Появляются первый вертолёт, прикрепляемые
предметы (рация, переносное радио) и эффекты постобработки для аномалий и атак монстров, описанные в конфигах.
**Сегмент:** build-1835 → 2004-02-19 13:12 UTC, **978 check-in'ов**: Sidorovych 224, Dima 201, Oles 130, Jim 88,
Alexmx 73, Slipch 66, Rainbow 56, Prof 47, Koan 22, Dandy 21, Mad Max 17, Manowar 16, Dk 9, Zmey 8.
**Движок:** DirectX 9, `xrCore.dll`, `xrRender_R1.dll`, `xrRender_R2.dll`, `xrSound.dll`, `xrCDB.dll`,
`ParticleDLL.dll`, `xrCPU_Pipe.dll`, `xrLUA.dll`, `xrXMLParser.dll` и DLL Ogg Vorbis.
**Сверено с бинарниками:** архив — RAR с вложенным 7z и `patch_scripts.7z`. `xrCore`, `xrCDB`, `xrLUA`, `xrSound` и
`XR_3DA.exe` слинкованы 2004-02-19 в 13:18 UTC. `__DATE__` в `xrCore.dll` — "Feb 19 2004", то есть билд 1844. Оба
рендера пересобраны в 16:01, `xrGame.dll` — после полуночи (20.02 в 01:27). В R2 уже есть сэмплер `s_depth` от
Oles (12:54). Исходная контрольная точка (20:58 UTC) позже линковки ядра, поэтому тег перенесён на последний
check-in перед ней (Sidorovych, 13:12 UTC).

### Что появилось в этом сегменте

- **Рендер R2** (Oles): удалён путь «MET» для NV3x. Глубина пишется в отдельную цель R32F (`rt_Depth`), её читают
  распаковка и сведение. Появился parallax mapping: из карты нормалей строится дополнительная текстура `_bumpX`,
  есть консольная переменная `r2_parallax_h`. У деревьев появились проходы теней. Таблица материалов хранится
  в формате A8L8.
- **Рендер R1:** тени кэшируются на 30 секунд. Ореолы стали четырёхугольниками в мировых координатах, повёрнутыми
  к камере, и пропускаются за камерой. Шейдерные константы поддерживают матрицы 4x2 и выровнены по 16 байтам.
- **Движок:** у скиннинга появился путь на SSE на ассемблерных вставках (Manowar, Oles). Имена объектов, секций и
  визуалов стали разделяемыми строками (`ref_str`), чтение ini их принимает. Кости скелета ищутся в
  отсортированных векторах. Действия частиц стали экспортируемым списком, который хранится в сыром виде до
  компиляции. Системы частиц запускаются в начале кадра. У планировщика есть настройка балансировки нагрузки.
  Ключи командной строки `-no_dp3`, `-novs`, `-multipass` и `-emu_fog` удалены.
- **Физика** (Slipch): ODE использует дерево квадрантов. Коллайдер треугольников разделён на файлы для бокса,
  цилиндра и сферы. Каждый игровой объект может сам настроить свою физическую оболочку. Время физики можно
  масштабировать (`ph_timefactor`).
- **Игровые объекты:** первый вертолёт с заданной траекторией и звуком двигателя. Прикрепляемые предметы следуют
  за костью (рация на голове, радио в руке). У актора появились режим подбора и анимации торса для семи слотов
  оружия. Болты стали серверными объектами (`SPAWN_VERSION` 51). Оружие передаёт по сети тип патронов и
  состояние. Метки на карте из информации могут следовать за объектами.
- **Постобработка:** аномалии, атаки монстров и взрывы используют эффекты, описанные в конфиге
  (`[postprocess_new]`, двоение, размытие, обесцвечивание, шум, цвета), вместо зашитых вызовов. Добавлена тряска
  камеры от кровососа и взрывов.
- **ИИ** (Dima, Jim): у сталкеров новые состояния проверки аномалий и скрытых врагов. Поиск вершины уровня
  ускорен. Компилятор ИИ перенумеровывает узлы `level.ai` по положению (`XRAI_CURRENT_VERSION` 6), а слияние
  спавна идёт по уровням в потоках. Монстры выравнивают наклон по земле, поворачивают голову и уходят с плохих
  путей.
- **Lua и уровни** (Sidorovych, Zmey, Rainbow): скрипты могут взрывать гранаты, задавать игровое время,
  использовать зацикленные и 2D-звуки и управлять движением монстров. Среди новых сценариев — волны атаки
  монстров, преследователи и патрули со случайными звуками. Погода и блики объектива много раз перенастроены.
- **Редакторы** (Alexmx): Level Editor сохраняет каждый инструмент в свой файл и проигрывает анимации объектов.
  Particle Editor получил текстовый парсер эффектов.

---

## Links / Ссылки

- [blender-xray](https://github.com/shibisty/blender-xray): X-Ray renderer museum in Blender / музей рендеров X-Ray в Blender
- [claude-commit-changer](https://github.com/shibisty/claude-commit-changer): the tool used to rewrite the commit messages / инструмент, которым переписаны сообщения коммитов
- [museum-notes](https://github.com/shibisty/xray-vss-archive/tree/museum-notes): method, build table, per-build texts / методика, таблица билдов, тексты билдов
- Source archive / исходный архив: [ixray-team/xray-vss-archive](https://github.com/ixray-team/xray-vss-archive)

[![Patreon](https://c5.patreon.com/external/logo/become_a_patron_button.png)](https://www.patreon.com/cw/shibisty)

If this project helps you, consider supporting its development on Patreon ❤️
