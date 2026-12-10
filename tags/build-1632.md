X-Ray 1.0 build 1632 (xrCore 2003-12-19)

[![Patreon](https://c5.patreon.com/external/logo/become_a_patron_button.png)](https://www.patreon.com/cw/shibisty)

Part of the X-Ray renderer museum / часть музея рендеров X-Ray:
[blender-xray](https://github.com/shibisty/blender-xray) — the original X-Ray renderers inside Blender
(оригинальные рендеры X-Ray внутри Blender). Commit messages and tags written with
[claude-commit-changer](https://github.com/shibisty/claude-commit-changer).

## English

Three days after build 1629 and the last build of 2003 in the table. Rain is rewritten around the camera, R2 gets
light attenuation textures and normal maps generated from base textures, and Dima's smooth detail paths grow
into movement parameters for stalkers. The editors get their own C++Builder builds of the core DLLs.
**Segment:** build-1629 → 2003-12-19 12:19 UTC, **126 check-ins**: Dima 63, Oles 19, Alexmx 17, Jim 12,
Dandy 6, Slipch 5, Sidorovich 3, Rainbow 1.
**Engine:** DirectX 9, `xrCore.dll`, `xrRender_R1.dll`, `xrRender_R2.dll`, `xrSound.dll`, `xrCDB.dll`,
`ParticleDLL.dll`, `xrCPU_Pipe.dll`, `xrLUA.dll`, `xrXMLParser.dll`, with the Ogg Vorbis DLLs.
**Binaries checked:** the core DLLs (`xrCore`, `xrCDB`, `xrSound`, `ParticleDLL`, `xrLUA`, `xrXMLParser`) were
linked on 2003-12-19 at 12:29 UTC, and `XR_3DA.exe`, `xrRender_R1.dll` and `xrCPU_Pipe.dll` at 12:32 UTC.
`xrCore.dll` has the `__DATE__` "Dec 19 2003", which is build 1632. `xrGame.dll` was relinked at 16:52, and
`xrRender_R2.dll` is from 12-18 17:37. The original checkpoint (20:16 UTC) is after the links, so the tag was
moved to the last check-in before the core link (Alexmx, 12:19 UTC). The four archives of this build (`_-_1` …
`_-_4`) contain byte-identical engine binaries and differ only in game data.

### What appeared in this segment

- **Rain** (Alexmx): `CEffect_Rain` is rewritten with idle and working states. Drops wrap around the camera in a
  cylinder and are ray-picked against the level.
- **Renderer** (Oles): R2 light accumulation uses an attenuation texture (`internal_light_attclip`), and its
  `r_Pass` takes fog and blend arguments. When there is no `_bump` texture, the texture loader builds a normal
  map from the base texture with `D3DXComputeNormalMap`, and R2's deferred blenders always use the bump pass.
  R1's environment-mapped model shader uses named shaders. Lua shader names are decoded correctly.
- **AI** (Dima): smooth detail paths are reworked, and a 2D straight-path walk over level-graph cells replaces
  the contour version. Stalkers get a table of movement parameters (walk, run, danger, damaged), with only
  free walking enabled so far.
- **Formats and editors** (Alexmx): OGF export checks game materials and writes a material chunk. Particles get
  velocity scale and elliptical sprites, and the particle struct is packed tighter. A `core.bpg` project group
  builds C++Builder versions of the core DLLs for the editors (`xrCoreB`, `xrCDBB`, `xrSoundB`, `ParticleDLLB`,
  `xrLuaB`).
- **Physics and scripts:** physics material ids became `u16`, and characters ignore passable materials. Lua
  sounds get `playing()`. Sidorovich writes a military scene script with a `Checker` class driven by callbacks.

## Русский

Через три дня после билда 1629; это последний билд 2003 года в таблице. Дождь переписан вокруг камеры, R2
получает текстуры затухания света и карты нормалей из базовых текстур, а плавные детальные пути Dima выросли в
параметры движения сталкеров. Редакторы получают собственные сборки базовых DLL на C++Builder.
**Сегмент:** build-1629 → 2003-12-19 12:19 UTC, **126 check-in'ов**: Dima 63, Oles 19, Alexmx 17, Jim 12,
Dandy 6, Slipch 5, Sidorovich 3, Rainbow 1.
**Движок:** DirectX 9, `xrCore.dll`, `xrRender_R1.dll`, `xrRender_R2.dll`, `xrSound.dll`, `xrCDB.dll`,
`ParticleDLL.dll`, `xrCPU_Pipe.dll`, `xrLUA.dll`, `xrXMLParser.dll` и DLL Ogg Vorbis.
**Сверено с бинарниками:** базовые DLL (`xrCore`, `xrCDB`, `xrSound`, `ParticleDLL`, `xrLUA`, `xrXMLParser`)
слинкованы 2003-12-19 в 12:29 UTC, а `XR_3DA.exe`, `xrRender_R1.dll` и `xrCPU_Pipe.dll` — в 12:32 UTC.
`__DATE__` в `xrCore.dll` — "Dec 19 2003", то есть билд 1632. `xrGame.dll` пересобран в 16:52, а
`xrRender_R2.dll` — от 18.12, 17:37. Исходная контрольная точка (20:16 UTC) позже линковки, поэтому тег перенесён
на последний check-in перед линковкой ядра (Alexmx, 12:19 UTC). Четыре архива этого билда (`_-_1` … `_-_4`)
содержат побайтно одинаковые бинарники движка и отличаются только игровыми данными.

### Что появилось в этом сегменте

- **Дождь** (Alexmx): `CEffect_Rain` переписан с состояниями ожидания и работы. Капли заполняют цилиндр вокруг
  камеры и проверяются лучом на столкновение с уровнем.
- **Рендер** (Oles): накопление света в R2 использует текстуру затухания (`internal_light_attclip`), а `r_Pass`
  принимает параметры тумана и смешивания. Если текстуры `_bump` нет, загрузчик строит карту нормалей из
  базовой текстуры через `D3DXComputeNormalMap`, и отложенные блендеры R2 всегда используют проход с рельефом.
  Шейдер моделей с картой окружения в R1 перешёл на именованные шейдеры. Имена шейдеров на Lua теперь
  разбираются правильно.
- **ИИ** (Dima): плавные детальные пути переработаны, а прямой 2D-путь по ячейкам графа уровня заменил версию на
  контурах. У сталкеров появилась таблица параметров движения (шаг, бег, опасность, ранение), пока включён
  только свободный шаг.
- **Форматы и редакторы** (Alexmx): экспорт OGF проверяет игровые материалы и пишет блок материала. Частицы
  получили масштаб по скорости и эллиптические спрайты, структура частицы упакована плотнее. Группа проектов
  `core.bpg` собирает версии базовых DLL на C++Builder для редакторов (`xrCoreB`, `xrCDBB`, `xrSoundB`,
  `ParticleDLLB`, `xrLuaB`).
- **Физика и скрипты:** идентификаторы физических материалов стали `u16`, персонажи игнорируют проходимые
  материалы. У звуков в Lua появился `playing()`. Sidorovich пишет скрипт военной сцены с классом `Checker` на
  обратных вызовах.

---

## Links / Ссылки

- [blender-xray](https://github.com/shibisty/blender-xray): X-Ray renderer museum in Blender / музей рендеров X-Ray в Blender
- [claude-commit-changer](https://github.com/shibisty/claude-commit-changer): the tool used to rewrite the commit messages / инструмент, которым переписаны сообщения коммитов
- [museum-notes](https://github.com/shibisty/xray-vss-archive/tree/museum-notes): method, build table, per-build texts / методика, таблица билдов, тексты билдов
- Source archive / исходный архив: [ixray-team/xray-vss-archive](https://github.com/ixray-team/xray-vss-archive)

[![Patreon](https://c5.patreon.com/external/logo/become_a_patron_button.png)](https://www.patreon.com/cw/shibisty)

If this project helps you, consider supporting its development on Patreon ❤️
