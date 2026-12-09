X-Ray 1.0 build 1097 (xrCore 2002-02-02)

The first build covered by the GSC Visual SourceSafe archive. Segment: archive start (2002-01-15) to
2002-02-02 (end of the day, UTC+3), 739 check-ins: Oles 601, Alexmx 135, Admin 3 (initial import).
Engine state: DirectX 8, the renderer is part of XR_3DA.exe (FStaticRender), the game is xrGame.dll.

STARTING POINT (initial import, 2002-01-15)
- About 1 990 files in three bulk check-ins: tools, editors and 3ds Max plugins (895), the engine xr_3da (659),
  the level compilers and libraries xrLC, xrAI, xrOcclusion, xrSTRIPS and others (439).
- xr_3da already holds the full DX8 static renderer (FStaticRender*, HOM occlusion, portals and sectors,
  progressive meshes, SH_* shader classes, wallmarks, glows), DirectSound 2D/3D sound, a SeeR script VM,
  DirectPlay client/server networking, and xrGame (actor, monsters, weapons M134 and Rail, HUD, UI).
- VC6 .dsp projects next to VS.NET .vcproj files. Shared sources (FS, LzHuf, envelope, Fmesh) are copied
  into many modules, and xr_3da/Objects mirrors xr_3da/xrGame; many check-ins edit both copies.

WHAT APPEARED IN THIS SEGMENT
Renderer (xr_3da)
- Detail objects (grass, small props): a new subsystem from scratch. DetailFormat.h (header, palette,
  slots of 4 objects with 4-bit palette corners), CDetailManager with a slot cache, ordered-dither
  palette interpolation (prototyped in TestBed/DitherBW), snapping to level geometry by ray casts,
  distance fade, screen-space-area culling, wind sway, indexed meshes; loaded from a per-level
  level.details file (version 2: 2 m slots) instead of debug files; rs_detail_density console variable.
- Per-pixel dynamic lights CLightPPA: static triangles collected from the collision DB, drawn with a
  "$light" shader; the old per-visual light selection is removed. Used at once for muzzle flashes.
- Stencil overdraw visualiser (-overdraw), reworked cached-mesh path with raw D3D8 index/stream calls,
  wallmarks batched per shader (up to 1024 triangles), "portal 64" loader hack, new video modes
  512x384 and 1600x1200, startup logo splash.
Level compilers
- First multithreaded compilation: a CThread / CThreadManager helper runs xrLC implicit, direct and
  vertex lighting and xrAI cover and light calculation in 8 worker threads; hemisphere light tables
  (26 and 91 directions).
- New tool xrDO_Light (copied from xrAI): lights detail-object slots from the CFORM and build.prj lights.
- xrLC: lightmap packing with a 2-pixel border, half-texel offsets and rotated lightmaps; T-junction
  detection; build.light output.
Game (xrGame)
- Weapons: CWeaponGroza (from the EMS rifle) and CWeaponProtecta; hide/show weapon switching, keys 1-9;
  bullet tracers (CTracer); camera effectors for noise, recoil, per-shot kick and bobbing, data-driven
  from the weapon ini; muzzle-flash lights; optical zoom with a dynamic FOV.
- Multiplayer: weapon id carried in actor net_Export/net_Import; respawn points in spawn requests.
- Actor and monsters: jump and fall-damage rework, collision boxes and physics parameters from the
  entity ini, stand/crouch boxes, footstep and landing sounds, new monster animation set, AI pursuit
  selector.
Editor (Alexmx)
- The old C++Builder editor is replaced by a new tree (Editor/Edit, 145 VCL forms) with Editor/Shared;
  detail-object editing and level.details export, light objects, particle editor fixes, event objects
  with an execute-once flag (the last check-in of the segment), skeleton motion parts, OGF export fixes.

BINARIES
The leaked archive "XRay_Engine_build_1097 (Feb 2 2002)" holds game data (lev5_aztec level variants dated
up to 2002-02-03, test levels, textures, sounds, weapon models of Groza, FN2000, M134) and the program in
a self-extracting "!demo_only.exe" (2002-02-03 20:41). Some levels in the collection (l1_escape,
stairsai) are dated March-April 2002 and were added to it later.
The build number follows from the compile date: 2 + (2002-1999)*365 = 1097 (see the notes README).

---

X-Ray 1.0, билд 1097 (xrCore 2002-02-02)

Первый билд, попадающий в архив Visual SourceSafe GSC. Сегмент: от начала архива (2002-01-15) до конца дня
2002-02-02 (UTC+3), 739 check-in'ов: Oles 601, Alexmx 135, Admin 3 (начальный импорт).
Состояние движка: DirectX 8, рендер внутри XR_3DA.exe (FStaticRender), игра в xrGame.dll.

ОТПРАВНАЯ ТОЧКА (начальный импорт, 2002-01-15)
- Около 1 990 файлов тремя крупными check-in'ами: инструменты, редакторы и плагины 3ds Max (895), движок
  xr_3da (659), компиляторы уровней и библиотеки xrLC, xrAI, xrOcclusion, xrSTRIPS и другие (439).
- В xr_3da уже есть полный статический рендер DX8 (FStaticRender*, HOM-окклюзия, порталы и секторы,
  прогрессивные меши, шейдерные классы SH_*, wallmarks, glows), звук DirectSound 2D/3D, скриптовая VM SeeR,
  сеть клиент/сервер на DirectPlay и xrGame (актёр, монстры, оружие M134 и Rail, HUD, UI).
- Проекты VC6 .dsp рядом с VS.NET .vcproj. Общие исходники (FS, LzHuf, envelope, Fmesh) скопированы во
  многие модули, xr_3da/Objects дублирует xr_3da/xrGame, и многие check-in'ы правят обе копии.

ЧТО ПОЯВИЛОСЬ В ЭТОМ СЕГМЕНТЕ
Рендер (xr_3da)
- Детальные объекты (трава, мелкие предметы): новая подсистема с нуля. DetailFormat.h (заголовок,
  палитра, слоты по 4 объекта с 4-битными углами палитры), CDetailManager с кэшем слотов, интерполяция
  палитры упорядоченным дизерингом (прототип в TestBed/DitherBW), посадка на геометрию уровня лучами,
  затухание по расстоянию, отсечение по экранной площади, качание от ветра, индексированные меши;
  загрузка из файла уровня level.details (версия 2: слоты 2 м) вместо отладочных файлов; консольная
  переменная rs_detail_density.
- Попиксельные динамические источники света CLightPPA: статические треугольники берутся из базы
  коллизий и рисуются шейдером "$light"; старый выбор света для каждого визуала удалён. Сразу
  использованы для вспышек выстрелов.
- Визуализация overdraw через stencil (-overdraw), переработанный путь кэшированных мешей с прямыми
  вызовами D3D8, wallmarks пакетами по шейдеру (до 1024 треугольников), обход «portal 64» в загрузчике,
  видеорежимы 512x384 и 1600x1200, заставка с логотипом при запуске.
Компиляторы уровней
- Первая многопоточная компиляция: вспомогательные CThread / CThreadManager запускают в 8 рабочих
  потоках неявное, прямое и вершинное освещение xrLC, расчёт укрытий и освещения xrAI; таблицы
  полусферы (26 и 91 направление).
- Новый инструмент xrDO_Light (скопирован из xrAI): освещает слоты детальных объектов по CFORM и
  источникам из build.prj.
- xrLC: упаковка лайтмапов с рамкой 2 пикселя, сдвигом на полтекселя и поворотом; поиск T-соединений;
  вывод build.light.
Игра (xrGame)
- Оружие: CWeaponGroza (из EMS rifle) и CWeaponProtecta; смена оружия через убирание/доставание,
  клавиши 1-9; трассеры пуль (CTracer); эффекторы камеры (шум, отдача, толчок от выстрела,
  покачивание), параметры из ini оружия; свет вспышки выстрела; оптический прицел с динамическим FOV.
- Сеть: номер оружия передаётся в net_Export/net_Import актёра; точки респауна в запросах спауна.
- Актёр и монстры: переделка прыжка и урона от падения, боксы коллизии и физические параметры из ini
  сущности, боксы стоя/присев, звуки шагов и приземления, новый набор анимаций монстров, селектор
  преследования в AI.
Редактор (Alexmx)
- Старый редактор на C++Builder заменён новым деревом (Editor/Edit, 145 форм VCL) с Editor/Shared;
  редактирование детальных объектов и экспорт level.details, объекты-источники света, исправления
  редактора частиц, объекты-события с флагом однократного срабатывания (последний check-in сегмента),
  части скелетной анимации, исправления экспорта OGF.

БИНАРНИКИ
Утёкший архив «XRay_Engine_build_1097 (Feb 2 2002)» содержит игровые данные (варианты уровня lev5_aztec
с датами до 2002-02-03, тестовые уровни, текстуры, звуки, модели оружия Groza, FN2000, M134) и программу в
самораспаковывающемся «!demo_only.exe» (2002-02-03 20:41). Часть уровней в сборке (l1_escape, stairsai)
датирована мартом-апрелем 2002 и попала в неё позже.
Номер билда вычислен из даты компиляции: 2 + (2002-1999)*365 = 1097 (см. README заметок).
