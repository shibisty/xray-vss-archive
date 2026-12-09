X-Ray 1.0 build 1096 (xrCore 2002-06-01)

[![Patreon](https://c5.patreon.com/external/logo/become_a_patron_button.png)](https://www.patreon.com/cw/shibisty)

Part of the X-Ray renderer museum / часть музея рендеров X-Ray:
[blender-xray](https://github.com/shibisty/blender-xray) — the original X-Ray renderers inside Blender
(оригинальные рендеры X-Ray внутри Blender). Commit messages and tags written with
[claude-commit-changer](https://github.com/shibisty/claude-commit-changer).

## English

Two weeks after build 1114. Despite the lower number this build is **later** than 1097, 1098 and 1114: the
engine counts build numbers from the compile date and, before July, only adds the day of the month
(1 + (2002−1999)·365 = 1096).
**Segment:** build-1114 → 2002-06-01, **311 check-ins**: Oles 272, Dima 23, Alexmx 16.
**Engine:** DirectX 8, the renderer is part of `XR_3DA.exe`, the game is `xrGame.dll`.
**Binaries checked:** `XR_3DA.exe` linked 2002-06-01 14:51 UTC (`__DATE__` "Jun 1 2002"), `xrCPU_Pipe.dll`
14:54, `xrGame.dll` 14:55; the last check-in of the day is at 13:39.

### What appeared in this segment

- **Grass on vertex shaders:** `CDetailManager` gets two paths, `DetailManager_soft.cpp` (CPU) and
  `DetailManager_VS.cpp`. The vertex-shader path draws detail objects as batched instances from one vertex
  buffer, with per-instance matrices and colour in shader constants (new `CVS_Constants`,
  `D3DXAssembleShaderFromFile("detail.vs")`, positions and UVs quantised to `SHORT2/SHORT4`). It is switched
  off and on again while being tuned and is used when the card has vertex shaders 1.1. The editors move from an
  LRU slot cache to a scrolling slot matrix.
- **Software occlusion culling** begins: `occRasterizer` (first in `TestBed/Occlusion`, mirrored into
  `xr_3da`) rasterises occluder triangles into a 64×64 depth buffer with a 64/32/16/8 depth pyramid, with
  edge "connectors" to close gaps between neighbouring triangles and a cycles-per-triangle benchmark.
- **Packed game data:** new tool **xrCompress** packs a folder into a `.xrp` archive (LZ-compressed, `level.*`
  stored uncompressed), and `CLocatorAPI` learns to index such archives; all loaders (textures, ini, motions,
  levels, AI map, shaders) go through `Engine.FS.Open`.
- **AI soldier** (Dima): crouching, weapon reload, friendly-fire checks, head turning, new states (defend,
  hurt, retreat, jump) and per-state selectors.
- Camera manager keeps separate unaffected / affected / render camera vectors; FOV-scaled mouse sensitivity;
  the HPSA pistol class is removed again; the editor gets skeleton bone parts (`EOBJ_CHUNK_BONEPARTS`) and an
  OGF format header for the Actor Editor.

## Русский

Через две недели после билда 1114. Несмотря на меньший номер, этот билд **позже** 1097, 1098 и 1114: движок
считает номер по дате компиляции и до июля прибавляет только день месяца (1 + (2002−1999)·365 = 1096).
**Сегмент:** build-1114 → 2002-06-01, **311 check-in'ов**: Oles 272, Dima 23, Alexmx 16.
**Движок:** DirectX 8, рендер внутри `XR_3DA.exe`, игра в `xrGame.dll`.
**Сверено с бинарниками:** `XR_3DA.exe` слинкован 2002-06-01 в 14:51 UTC (`__DATE__` "Jun 1 2002"),
`xrCPU_Pipe.dll` в 14:54, `xrGame.dll` в 14:55; последний check-in дня в 13:39.

### Что появилось в этом сегменте

- **Трава на вершинных шейдерах:** у `CDetailManager` два пути, `DetailManager_soft.cpp` (CPU) и
  `DetailManager_VS.cpp`. Вершинный путь рисует детальные объекты пакетами экземпляров из одного буфера,
  матрицы и цвет каждого экземпляра лежат в шейдерных константах (новый `CVS_Constants`,
  `D3DXAssembleShaderFromFile("detail.vs")`, позиции и UV квантованы в `SHORT2/SHORT4`). При настройке его
  выключали и включали снова; он используется на картах с вершинными шейдерами 1.1. Редакторы переходят с
  LRU-кэша слотов на скользящую матрицу слотов.
- **Программное отсечение невидимого (occlusion culling)** начинается: `occRasterizer` (сначала в
  `TestBed/Occlusion`, затем копия в `xr_3da`) растеризует треугольники-окклюдеры в буфер глубины 64×64 с
  пирамидой 64/32/16/8, с «коннекторами» рёбер, закрывающими щели между соседними треугольниками, и
  замером тактов на треугольник.
- **Упакованные игровые данные:** новый инструмент **xrCompress** упаковывает папку в архив `.xrp`
  (LZ-сжатие, `level.*` без сжатия), а `CLocatorAPI` умеет индексировать такие архивы; все загрузчики
  (текстуры, ini, анимации, уровни, AI-карта, шейдеры) работают через `Engine.FS.Open`.
- **AI солдата** (Dima): приседание, перезарядка, проверка огня по своим, поворот головы, новые состояния
  (оборона, ранение, отступление, прыжок) и селекторы для каждого состояния.
- Менеджер камеры хранит отдельные векторы для камеры без эффектов, с эффектами и для рендера;
  чувствительность мыши зависит от FOV; класс пистолета HPSA снова удалён; в редакторе части скелета
  (`EOBJ_CHUNK_BONEPARTS`) и заголовок формата OGF для Actor Editor.

---

## Links / Ссылки

- [blender-xray](https://github.com/shibisty/blender-xray): X-Ray renderer museum in Blender / музей рендеров X-Ray в Blender
- [claude-commit-changer](https://github.com/shibisty/claude-commit-changer): the tool used to rewrite the commit messages / инструмент, которым переписаны сообщения коммитов
- [museum-notes](https://github.com/shibisty/xray-vss-archive/tree/museum-notes): method, build table, per-build texts / методика, таблица билдов, тексты билдов
- Source archive / исходный архив: [ixray-team/xray-vss-archive](https://github.com/ixray-team/xray-vss-archive)

[![Patreon](https://c5.patreon.com/external/logo/become_a_patron_button.png)](https://www.patreon.com/cw/shibisty)

If this project helps you, consider supporting its development on Patreon ❤️
