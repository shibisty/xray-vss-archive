X-Ray 1.0 build 1510 (xrCore 2003-08-19)

[![Patreon](https://c5.patreon.com/external/logo/become_a_patron_button.png)](https://www.patreon.com/cw/shibisty)

Part of the X-Ray renderer museum / часть музея рендеров X-Ray:
[blender-xray](https://github.com/shibisty/blender-xray) — the original X-Ray renderers inside Blender
(оригинальные рендеры X-Ray внутри Blender). Commit messages and tags written with
[claude-commit-changer](https://github.com/shibisty/claude-commit-changer).

## English

Five weeks after build 1475: the engine's shader and resource system is rebuilt around reference-counted handles
(`CResourceManager`), the renderer gets an explicit create/destroy lifecycle, and the game grows survival needs,
grid inventory, trade, car doors, new anomalies and character physics support for ragdolls.
**Segment:** build-1475 → 2003-08-19 15:43 UTC (upper bound), **1 039 check-ins**: Dima 246, Oles 177, Alexmx 162,
Jim 144, Dandy 130, Slipch 121, Koan 52, Reutsky 5, Andrew 2.
**Engine:** DirectX 9, `xrCore.dll`, `xrRender_R1.dll` / `xrRender_R2.dll`, `xrSound.dll`, `xrCDB.dll`,
`ParticleDLL.dll`; new `xrLUA.dll` and `xrXMLParser.dll`.
**Binaries checked:** the archive does **not** contain the binaries of build 1510. Its DLLs and exe were linked
on 2003-08-20 (`xrCore.dll` 14:06 UTC, `__DATE__` "Aug 20 2003", i.e. build 1511 by the engine's formula), an
`update.rar` adds `xrGame`/`xrRender_R1` relinked later that day and the old `xrRender_R2.dll` of 11 July. Build
1510 itself survives only as `logs\xray_oles.log` (`'xrCore' build 1510, Aug 19 2003`), written at 17:08 UTC.
The original checkpoint (19:30 UTC) is after that run, so the tag is the last check-in before it (15:43 UTC), an
upper bound for the real source snapshot.

### What appeared in this segment

- **Resources:** `CShaderManager` becomes `CResourceManager` (2003-07-22); shaders, textures, constants, render
  targets and geometry are reference-counted handles (`ref_shader`, `ref_geom`, `ref_rt`, `ref_texture` …); the
  render interface gets `create()`/`destroy()` and R1's subsystems become heap objects; glows join the spatial
  database; `CStatTimer` moves to xrCore.
- **Particles:** `IParticleCustom` as a common visual for particle effects and groups, particle-group editing in
  the editor, time limits in seconds.
- **Game:** survival parameters (satiety, radiation, bleeding, sleep, medkits, antirad), a grid inventory with
  item icons and sizes, trade events and a trader storage, car doors with ODE hinges, engine power and RPM from
  the car definition, `CCharacterPhysicsSupport` for stalker and monster ragdolls, `ph_fps`/`ph_iterations`
  console commands.
- **Monsters and A-Life:** the flesh gets its own class (`CAI_Flesh`), a red dog, six new anomaly classes
  (radiation, acid fog, "galantine", burning fuzz, rusty hair, dead zone); A-Life tasks and human state machines
  reworked, online distance raised to 170 m.
- **UI** (Dandy): 3D item models inside UI rectangles, edit boxes, the in-game main window and the trade window;
  an XML parser DLL (Chilkat) for UI descriptions.

## Русский

Через пять недель после билда 1475: система шейдеров и ресурсов движка перестроена на дескрипторах со счётчиком
ссылок (`CResourceManager`), у рендера появился явный цикл create/destroy, а в игре — потребности выживания,
инвентарь-сетка, торговля, двери машины, новые аномалии и поддержка физики персонажей для рэгдоллов.
**Сегмент:** build-1475 → 2003-08-19 15:43 UTC (верхняя граница), **1 039 check-in'ов**: Dima 246, Oles 177,
Alexmx 162, Jim 144, Dandy 130, Slipch 121, Koan 52, Reutsky 5, Andrew 2.
**Движок:** DirectX 9, `xrCore.dll`, `xrRender_R1.dll` / `xrRender_R2.dll`, `xrSound.dll`, `xrCDB.dll`,
`ParticleDLL.dll`; новые `xrLUA.dll` и `xrXMLParser.dll`.
**Сверено с бинарниками:** бинарников самого билда 1510 в архиве **нет**. Его DLL и exe слинкованы 2003-08-20
(`xrCore.dll` в 14:06 UTC, `__DATE__` "Aug 20 2003", то есть по формуле движка это билд 1511), `update.rar`
добавляет пересобранные позже в тот же день `xrGame`/`xrRender_R1` и старую `xrRender_R2.dll` от 11 июля. Сам
билд 1510 сохранился только в `logs\xray_oles.log` (`'xrCore' build 1510, Aug 19 2003`), записанном в 17:08 UTC.
Исходная контрольная точка (19:30 UTC) позже этого запуска, поэтому тег стоит на последнем check-in'е перед ним
(15:43 UTC) — это верхняя граница настоящего снимка исходников.

### Что появилось в этом сегменте

- **Ресурсы:** `CShaderManager` становится `CResourceManager` (2003-07-22); шейдеры, текстуры, константы, render
  target'ы и геометрия — дескрипторы со счётчиком ссылок (`ref_shader`, `ref_geom`, `ref_rt`, `ref_texture` и
  др.); интерфейс рендера получает `create()`/`destroy()`, подсистемы R1 создаются в куче; glow входят в
  пространственную базу; `CStatTimer` переезжает в xrCore.
- **Частицы:** `IParticleCustom` — общий визуал для эффектов и групп частиц, редактирование групп частиц в
  редакторе, ограничения по времени в секундах.
- **Игра:** параметры выживания (сытость, радиация, кровотечение, сон, аптечки, антирад), инвентарь-сетка с
  иконками и размерами предметов, события торговли и склад торговца, двери машины на шарнирах ODE, мощность и
  обороты двигателя из описания машины, `CCharacterPhysicsSupport` для рэгдоллов сталкеров и монстров, консольные
  команды `ph_fps`/`ph_iterations`.
- **Монстры и A-Life:** у плоти свой класс (`CAI_Flesh`), рыжая собака, шесть новых классов аномалий (радиация,
  кислотный туман, «холодец», жгучий пух, ржавые волосы, мёртвая зона); переработаны задания A-Life и автоматы
  людей, дальность онлайна увеличена до 170 м.
- **Интерфейс** (Dandy): 3D-модели предметов внутри элементов UI, поля ввода, главное игровое окно и окно
  торговли; DLL разбора XML (Chilkat) для описаний интерфейса.

---

## Links / Ссылки

- [blender-xray](https://github.com/shibisty/blender-xray): X-Ray renderer museum in Blender / музей рендеров X-Ray в Blender
- [claude-commit-changer](https://github.com/shibisty/claude-commit-changer): the tool used to rewrite the commit messages / инструмент, которым переписаны сообщения коммитов
- [museum-notes](https://github.com/shibisty/xray-vss-archive/tree/museum-notes): method, build table, per-build texts / методика, таблица билдов, тексты билдов
- Source archive / исходный архив: [ixray-team/xray-vss-archive](https://github.com/ixray-team/xray-vss-archive)

[![Patreon](https://c5.patreon.com/external/logo/become_a_patron_button.png)](https://www.patreon.com/cw/shibisty)

If this project helps you, consider supporting its development on Patreon ❤️
