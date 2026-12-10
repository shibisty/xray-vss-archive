X-Ray 1.0 build 1469 (xrCore 2003-05-09)

[![Patreon](https://c5.patreon.com/external/logo/become_a_patron_button.png)](https://www.patreon.com/cw/shibisty)

Part of the X-Ray renderer museum / часть музея рендеров X-Ray:
[blender-xray](https://github.com/shibisty/blender-xray) — the original X-Ray renderers inside Blender
(оригинальные рендеры X-Ray внутри Blender). Commit messages and tags written with
[claude-commit-changer](https://github.com/shibisty/claude-commit-changer).

## English

**The first build with the renderers in separate DLLs**, two months after build 1465: in spring 2003 the
engine is cut into modules (`xrSound`, `xrCDB`, `xrParticles`, `xrRender_R1`, `xrRender_R2`), and the deferred
renderer R2 grows from the test bed into a working DLL with sun and point-light shadows, bump mapping and bloom.
The stalker AI gets a large state machine, and weapons, grenades, cars and anomalies keep growing.
**Segment:** build-1465 → 2003-05-09 10:06 UTC, **2 616 check-ins**: Oles 1 160, Dima 614, Alexmx 266,
Reutsky 260, Slipch 195, Koan 64, Andrew 57.
**Engine:** DirectX 9, `xrCore.dll`; `XR_3DA.exe` loads `xrRender_R1.dll`, or `xrRender_R2.dll` with `-r2`;
`xrSound.dll`, `xrCDB.dll`, `ParticleDLL.dll`.
**Binaries checked:** `xrCore.dll` linked 2003-05-09 12:07 UTC (`__DATE__` "May 9 2003"), `XR_3DA.exe` 12:09,
`xrGame.dll` 12:11, both renderer DLLs 12:12. The binaries contain strings of check-ins up to 09:56, but not the
log string added at 10:58 (only its older form) nor the console command added at 11:34, so the sources were taken
between 10:06 and 10:58; the original table pointed to the last check-in of the day (19:46).

### Engine split into modules

- **`xrSound.dll`** (2003-03-24/25): a new sound core (`CSoundRender_Core`, emitters, sources, targets) with
  environments (`sEnvironment.xr`, reverb/echo), occlusion and environment geometry, voice priority and
  stealing; the engine no longer depends on DirectSound directly.
- **`xrCDB.dll`** (2003-03-24): the OPCODE collision database becomes a stand-alone module.
- **`xrRender_R1.dll`** (2003-03-27): the static renderer, detail objects, portals, HOM, glows, wallmarks, light
  database and model pool leave `xr_3da.exe`; the exe exports an empty `Render` interface filled by the DLL.
- **`xrRender_R2.dll`** (2003-04-01): created next to R1 and chosen by `-r2` (2003-04-07); per-renderer console
  variables (`r1_*`, `r2_*`, `r__*`).
- **`xrParticles`** (2003-04-05): the particle API becomes its own project; particle groups with time limits,
  static level particles (`level.ps_static`).
- File system rework: path aliases (`$game_data$`, `$level$`, …) instead of fixed paths, `CInifile` and string
  helpers moved to xrCore.

### R2, the deferred renderer

- G-buffer of position, normal and colour in 16-bit float targets with multiple render targets (2003-04-04),
  first visible output 2003-04-07/08 (also via the D3D reference device).
- Sun shadows with a 1024² R32F shadow map (2003-04-08…10) and an animated sun; point lights with cube
  shadow maps (2003-04-15/16) drawn as light-volume spheres with stencil masking; unshadowed point lights and
  spot lights with projected textures (2003-04-30).
- Bump mapping when `<texture>_bump.dds` exists; a lookup-texture material model; hemisphere lighting from xrLC;
  bloom with a separable Gaussian filter (2003-04-25/26); sky and sun flags; tone/dynamic-range constants.
- xrLC gets a `-r2` mode: tangent basis via NVMeshMender, an R2 vertex format, hemisphere and light precalculation
  instead of lightmaps.

### Game (`xrGame`)

- **Stalker AI** (Dima): a state machine with cover, pursuit, search and sound exploration states, condition
  flags A…M, visibility by light and distance, per-bone hit reactions, footsteps by game material, weapon-class
  torso animations.
- Weapons and items: RPG-7 with a physical rocket and smoke trail, F1 and RGD-5 grenades with explosions and
  dynamic light, VAL, Vintorez, Walther, USP45, weapon wear; anomalies spawn particles; detector with physics.
- Vehicles: the actor can enter and drive a car through door bones; car impact damages characters.
- A non-combat idol NPC (`CAI_Idol`); hanging lamps with a light-animation library and physics; A-Life settings
  in `System.ltx` (a 2 800-line game config first checked in on 2003-03-31).

## Русский

**Первый билд с рендерами в отдельных DLL**, через два месяца после билда 1465: весной 2003 года движок
разделён на модули (`xrSound`, `xrCDB`, `xrParticles`, `xrRender_R1`, `xrRender_R2`), а отложенный рендер R2
вырастает из тестового стенда в работающую DLL с тенями от солнца и точечных источников, бамп-маппингом и bloom.
AI сталкера получает большой конечный автомат, растут оружие, гранаты, машины и аномалии.
**Сегмент:** build-1465 → 2003-05-09 10:06 UTC, **2 616 check-in'ов**: Oles 1 160, Dima 614, Alexmx 266,
Reutsky 260, Slipch 195, Koan 64, Andrew 57.
**Движок:** DirectX 9, `xrCore.dll`; `XR_3DA.exe` загружает `xrRender_R1.dll`, а с ключом `-r2` —
`xrRender_R2.dll`; `xrSound.dll`, `xrCDB.dll`, `ParticleDLL.dll`.
**Сверено с бинарниками:** `xrCore.dll` слинкована 2003-05-09 в 12:07 UTC (`__DATE__` "May 9 2003"),
`XR_3DA.exe` в 12:09, `xrGame.dll` в 12:11, обе DLL рендеров в 12:12. В бинарниках есть строки check-in'ов до
09:56, но нет строки лога, добавленной в 10:58 (только её старый вариант), и консольной команды из 11:34, значит,
исходники взяты между 10:06 и 10:58; исходная таблица указывала на последний check-in дня (19:46).

### Движок разделён на модули

- **`xrSound.dll`** (2003-03-24/25): новое звуковое ядро (`CSoundRender_Core`, эмиттеры, источники, цели) с
  окружениями (`sEnvironment.xr`, реверберация и эхо), окклюзией и геометрией окружения, приоритетами и
  перехватом голосов; движок больше не зависит от DirectSound напрямую.
- **`xrCDB.dll`** (2003-03-24): база коллизий на OPCODE становится отдельным модулем.
- **`xrRender_R1.dll`** (2003-03-27): статический рендер, детальные объекты, порталы, HOM, glow, wallmarks, база
  источников света и пул моделей уходят из `xr_3da.exe`; exe экспортирует пустой интерфейс `Render`, который
  заполняет DLL.
- **`xrRender_R2.dll`** (2003-04-01): создана рядом с R1 и выбирается ключом `-r2` (2003-04-07); консольные
  переменные у каждого рендера свои (`r1_*`, `r2_*`, `r__*`).
- **`xrParticles`** (2003-04-05): API частиц становится отдельным проектом; группы частиц с ограничением
  времени, статические частицы уровня (`level.ps_static`).
- Переделка файловой системы: псевдонимы путей (`$game_data$`, `$level$` и др.) вместо жёстких путей,
  `CInifile` и строковые функции перенесены в xrCore.

### R2, отложенный рендер

- G-буфер из позиции, нормали и цвета в 16-битных float-целях с несколькими render target (2003-04-04), первое
  видимое изображение 2003-04-07/08 (в том числе через референсное устройство D3D).
- Тени от солнца с картой теней 1024² R32F (2003-04-08…10) и анимированным солнцем; точечные источники с
  кубическими картами теней (2003-04-15/16), рисуемые объёмами-сферами с маской stencil; точечные источники без
  теней и прожекторы с проецируемыми текстурами (2003-04-30).
- Бамп-маппинг при наличии `<texture>_bump.dds`; модель материала через текстуру-таблицу; освещение полусферой
  из xrLC; bloom с раздельным гауссовым фильтром (2003-04-25/26); флаги неба и солнца; константы динамического
  диапазона.
- xrLC получает режим `-r2`: касательный базис через NVMeshMender, формат вершин R2, предрасчёт полусферы и
  источников вместо лайтмапов.

### Игра (`xrGame`)

- **AI сталкера** (Dima): конечный автомат с состояниями укрытия, преследования, поиска и исследования звуков,
  флаги условий A…M, видимость по освещённости и расстоянию, реакции на попадания по костям, шаги по игровым
  материалам, анимации торса по классу оружия.
- Оружие и предметы: РПГ-7 с физической ракетой и дымным следом, гранаты Ф-1 и РГД-5 со взрывами и
  динамическим светом, ВАЛ, Винторез, Walther, USP45, износ оружия; аномалии порождают частицы; детектор с
  физикой.
- Транспорт: актёр садится в машину через кости дверей и управляет ею; удар машиной наносит урон персонажам.
- Небоевой NPC-«идол» (`CAI_Idol`); подвесные лампы с библиотекой анимации света и физикой; настройки A-Life в
  `System.ltx` (игровой конфиг на 2 800 строк, впервые добавлен 2003-03-31).

---

## Links / Ссылки

- [blender-xray](https://github.com/shibisty/blender-xray): X-Ray renderer museum in Blender / музей рендеров X-Ray в Blender
- [claude-commit-changer](https://github.com/shibisty/claude-commit-changer): the tool used to rewrite the commit messages / инструмент, которым переписаны сообщения коммитов
- [museum-notes](https://github.com/shibisty/xray-vss-archive/tree/museum-notes): method, build table, per-build texts / методика, таблица билдов, тексты билдов
- Source archive / исходный архив: [ixray-team/xray-vss-archive](https://github.com/ixray-team/xray-vss-archive)

[![Patreon](https://c5.patreon.com/external/logo/become_a_patron_button.png)](https://www.patreon.com/cw/shibisty)

If this project helps you, consider supporting its development on Patreon ❤️
