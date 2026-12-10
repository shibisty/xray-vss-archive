X-Ray 1.0 build 1472 (xrCore 2003-05-12)

[![Patreon](https://c5.patreon.com/external/logo/become_a_patron_button.png)](https://www.patreon.com/cw/shibisty)

Part of the X-Ray renderer museum / часть музея рендеров X-Ray:
[blender-xray](https://github.com/shibisty/blender-xray) — the original X-Ray renderers inside Blender
(оригинальные рендеры X-Ray внутри Blender). Commit messages and tags written with
[claude-commit-changer](https://github.com/shibisty/claude-commit-changer).

## English

Three days after build 1469: the deferred renderer R2 gets lights tied to sectors and spot lights drawn as cone
volumes, and the game gets a working flashlight, hanging lamps with physics and a skeleton ragdoll object.
**Segment:** build-1469 → 2003-05-12 11:06 UTC, **198 check-ins**: Oles 69, Dima 67, Alexmx 26, Slipch 18,
Andrew 11, Koan 4, Reutsky 3.
**Engine:** DirectX 9, `xrCore.dll`, renderers in `xrRender_R1.dll` and `xrRender_R2.dll`, plus `xrSound.dll`,
`xrCDB.dll`, `ParticleDLL.dll`.
**Binaries checked:** two different builds carry the number 1472. Archives 1 and 3 hold the **day build of
12 May**: `xrCore.dll` 08:27 UTC, `xrRender_R1.dll` 08:43, `XR_3DA.exe` and `xrGame.dll` 09:27, `xrRender_R2.dll`
rebuilt at 12:04; the exe contains the `-noprefetch` switch of 08:26, the R2 DLL the console flags of 10:29.
Between 09:27 and 12:04 only renderer sources changed, so the tag is the last check-in before the R2 link
(11:06); the original table pointed to 14:24. Archive 2 holds a **night build** made on 11→12 May 21:19–23:02
UTC (its `__DATE__` is already "May 12": the build machine ran on UTC+3); its sources end at `e76bede`
(21:14 on 11 May).

### What appeared in this segment

- **R2 lighting:** dynamic lights are registered per sector and shadow maps walk sectors and portals
  (`render_smap_sector`, HOM test); spot lights are drawn as cone volumes with projected textures and stencil
  unmasking (`r2_spot_unmask`); new deferred blenders for models and alpha-tested bumped surfaces; alpha-tested
  shadows for trees; new console controls `r2_ls_spower`, `r2_ls_hemi`, `r2_bump_af`.
- **Game objects:** a switchable flashlight (`CTorch`, `kTORCH`) with a smoothed focus point, hanging lamps
  with optional physics and mass, a physics object with a full skeleton ragdoll (`epotSkeleton`), an RPG-7
  grenade with a state machine and explosion light, car physics parameters from `System.ltx`.
- **Spawn format** versions 10 → 16 (lamps, torches, physics objects and zones become A-Life objects);
  xrAI resolves spawn points through the cross table; particle state moves to `std::vector`.

## Русский

Через три дня после билда 1469: в отложенном рендере R2 источники света привязаны к секторам, а прожекторы
рисуются объёмами-конусами; в игре появляются работающий фонарик, подвесные лампы с физикой и объект с
рэгдоллом скелета.
**Сегмент:** build-1469 → 2003-05-12 11:06 UTC, **198 check-in'ов**: Oles 69, Dima 67, Alexmx 26, Slipch 18,
Andrew 11, Koan 4, Reutsky 3.
**Движок:** DirectX 9, `xrCore.dll`, рендеры в `xrRender_R1.dll` и `xrRender_R2.dll`, а также `xrSound.dll`,
`xrCDB.dll`, `ParticleDLL.dll`.
**Сверено с бинарниками:** номер 1472 носят две разные сборки. В архивах 1 и 3 — **дневная сборка 12 мая**:
`xrCore.dll` в 08:27 UTC, `xrRender_R1.dll` в 08:43, `XR_3DA.exe` и `xrGame.dll` в 09:27, `xrRender_R2.dll`
пересобрана в 12:04; в exe есть ключ `-noprefetch` от 08:26, в DLL R2 — консольные флаги от 10:29. Между 09:27 и
12:04 менялись только исходники рендеров, поэтому тег стоит на последнем check-in'е перед линковкой R2 (11:06);
исходная таблица указывала на 14:24. В архиве 2 — **ночная сборка** 11→12 мая в 21:19–23:02 UTC (её `__DATE__`
уже "May 12": сборочная машина работала в UTC+3); её исходники заканчиваются на `e76bede` (21:14 11 мая).

### Что появилось в этом сегменте

- **Освещение R2:** динамические источники регистрируются по секторам, карты теней обходят секторы и порталы
  (`render_smap_sector`, проверка HOM); прожекторы рисуются объёмами-конусами с проецируемыми текстурами и
  снятием маски stencil (`r2_spot_unmask`); новые отложенные блендеры для моделей и бамп-поверхностей с
  альфа-тестом; тени деревьев с альфа-тестом; новые консольные параметры `r2_ls_spower`, `r2_ls_hemi`,
  `r2_bump_af`.
- **Игровые объекты:** включаемый фонарик (`CTorch`, `kTORCH`) со сглаженной точкой фокуса, подвесные лампы с
  необязательной физикой и массой, физический объект с полным рэгдоллом скелета (`epotSkeleton`), граната РПГ-7
  с конечным автоматом и вспышкой взрыва, параметры физики машины из `System.ltx`.
- **Формат спауна** версии 10 → 16 (лампы, фонари, физические объекты и зоны становятся объектами A-Life);
  xrAI находит точки спауна через таблицу соответствия; состояние частиц переведено на `std::vector`.

---

## Links / Ссылки

- [blender-xray](https://github.com/shibisty/blender-xray): X-Ray renderer museum in Blender / музей рендеров X-Ray в Blender
- [claude-commit-changer](https://github.com/shibisty/claude-commit-changer): the tool used to rewrite the commit messages / инструмент, которым переписаны сообщения коммитов
- [museum-notes](https://github.com/shibisty/xray-vss-archive/tree/museum-notes): method, build table, per-build texts / методика, таблица билдов, тексты билдов
- Source archive / исходный архив: [ixray-team/xray-vss-archive](https://github.com/ixray-team/xray-vss-archive)

[![Patreon](https://c5.patreon.com/external/logo/become_a_patron_button.png)](https://www.patreon.com/cw/shibisty)

If this project helps you, consider supporting its development on Patreon ❤️
