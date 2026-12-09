X-Ray 1.0 build 1233 (xrCore 2002-11-15)

[![Patreon](https://c5.patreon.com/external/logo/become_a_patron_button.png)](https://www.patreon.com/cw/shibisty)

Part of the X-Ray renderer museum / часть музея рендеров X-Ray:
[blender-xray](https://github.com/shibisty/blender-xray) — the original X-Ray renderers inside Blender
(оригинальные рендеры X-Ray внутри Blender). Commit messages and tags written with
[claude-commit-changer](https://github.com/shibisty/claude-commit-changer).

## English

Three days after build 1230.
**Segment:** build-1230 → 2002-11-15 11:57 UTC, **134 check-ins**: Oles 51, Dima 24, Alexmx 24, Slipch 23,
Reutsky 10 (new), Manowar 2.
**Engine:** DirectX 8, the renderer is part of `XR_3DA.exe`.
**Binaries checked:** `XR_3DA.exe` linked 2002-11-15 12:08 UTC (`__DATE__` "Nov 15 2002"), `xrCPU_Pipe.dll`
12:09, `xrGame.dll` 12:10; `engine.log` says *"XRay Engine" build 1233*. The checkpoint of the original table
(the last check-in of the day, 17:50) was about 30 check-ins **after** the build and is moved to the last
check-in before it; see `binaries.md` in museum-notes for the evidence and the time-zone question.

### What appeared in this segment

- **First artifact:** `CMercuryBall` ("mercury ball") with its server entity `xrSE_MercuryBall` and the class
  id `AF_MBALL` (2002-11-14, Reutsky).
- **Renderer:** a depth pre-pass that "warms" the Z-buffer with the visible occluder triangles of the HOM
  (`CHOM::Render_ZB`, `rsWarmHZB`, `zfill` shader); a scene debug mode replacing the overdraw switch (stencil
  overdraw or Z-buffer access view); 24-bit depth with stencil preferred; console switches for details, sun
  glare and glows (`rs_detail`, `eff_sun_glare`, `eff_glow`).
- **Loading:** a precache pass that renders frames while turning the camera before the level starts, then
  compacts memory; a second loading-screen logo (`CUILogo`); the render device code split into
  `Device_create.cpp`, `Device_destroy.cpp`, `Device_wndproc.cpp`; objects receive device create/destroy
  events through the object list.
- **Car and physics** (Slipch): three car cameras (first-person, chase, free), a custom box-box collider for
  ODE, a fixed 0.02 s physics step, retuned jeep with wheel steering limits.
- **AI:** rat groups switch between active and passive scheduling by the share of active members.

## Русский

Через три дня после билда 1230.
**Сегмент:** build-1230 → 2002-11-15 11:57 UTC, **134 check-in'а**: Oles 51, Dima 24, Alexmx 24, Slipch 23,
Reutsky 10 (новый автор), Manowar 2.
**Движок:** DirectX 8, рендер внутри `XR_3DA.exe`.
**Сверено с бинарниками:** `XR_3DA.exe` слинкован 2002-11-15 в 12:08 UTC (`__DATE__` "Nov 15 2002"),
`xrCPU_Pipe.dll` в 12:09, `xrGame.dll` в 12:10; `engine.log`: *"XRay Engine" build 1233*. Контрольная точка
исходной таблицы (последний check-in дня, 17:50) была примерно на 30 check-in'ов **позже** сборки и перенесена
на последний check-in перед ней; доводы и вопрос часового пояса — в `binaries.md` ветки museum-notes.

### Что появилось в этом сегменте

- **Первый артефакт:** `CMercuryBall` («ртутный шар») с серверной сущностью `xrSE_MercuryBall` и
  идентификатором класса `AF_MBALL` (2002-11-14, Reutsky).
- **Рендер:** предварительный проход, «прогревающий» Z-буфер видимыми треугольниками-окклюдерами HOM
  (`CHOM::Render_ZB`, `rsWarmHZB`, шейдер `zfill`); отладочный режим сцены вместо ключа overdraw (overdraw
  через stencil или обращения к Z-буферу); предпочтение 24-битной глубины со stencil; консольные ключи
  деталей, бликов солнца и glow (`rs_detail`, `eff_sun_glare`, `eff_glow`).
- **Загрузка:** прогрев (precache): перед стартом уровня рисуются кадры с поворотом камеры, затем память
  уплотняется; второй логотип экрана загрузки (`CUILogo`); код устройства разделён на `Device_create.cpp`,
  `Device_destroy.cpp`, `Device_wndproc.cpp`; объекты получают события создания и удаления устройства через
  список объектов.
- **Машина и физика** (Slipch): три камеры машины (от первого лица, преследующая, свободная), собственный
  коллайдер бокс-бокс для ODE, фиксированный шаг физики 0,02 с, перенастроенный джип с ограничением поворота
  колёс.
- **AI:** группы крыс переключают активное и пассивное расписание обновления по доле активных членов.

---

## Links / Ссылки

- [blender-xray](https://github.com/shibisty/blender-xray): X-Ray renderer museum in Blender / музей рендеров X-Ray в Blender
- [claude-commit-changer](https://github.com/shibisty/claude-commit-changer): the tool used to rewrite the commit messages / инструмент, которым переписаны сообщения коммитов
- [museum-notes](https://github.com/shibisty/xray-vss-archive/tree/museum-notes): method, build table, per-build texts / методика, таблица билдов, тексты билдов
- Source archive / исходный архив: [ixray-team/xray-vss-archive](https://github.com/ixray-team/xray-vss-archive)

[![Patreon](https://c5.patreon.com/external/logo/become_a_patron_button.png)](https://www.patreon.com/cw/shibisty)

If this project helps you, consider supporting its development on Patreon ❤️
