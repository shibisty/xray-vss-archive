X-Ray 1.0 build 1558 (xrCore 2003-10-06)

[![Patreon](https://c5.patreon.com/external/logo/become_a_patron_button.png)](https://www.patreon.com/cw/shibisty)

Part of the X-Ray renderer museum / часть музея рендеров X-Ray:
[blender-xray](https://github.com/shibisty/blender-xray) — the original X-Ray renderers inside Blender
(оригинальные рендеры X-Ray внутри Blender). Commit messages and tags written with
[claude-commit-changer](https://github.com/shibisty/claude-commit-changer).

## English

Three weeks after build 1537: Lua scripting enters the game, weather moves into its own `environment.ltx` with
lens flares, wind, moon and night presets, particles move into the renderer DLLs, and xrLC gets an adaptive
tesselation phase for hemisphere lighting.
**Segment:** build-1537 → 2003-10-06 09:02 UTC, **886 check-ins**: Rainbow 288, Dima 157, Oles 154, Jim 89,
Alexmx 86, Dandy 53, Slipch 44, Koan 14, Andrew 1.
**Engine:** DirectX 9, `xrCore.dll`, `xrRender_R1.dll`, `xrSound.dll`, `xrCDB.dll`, `ParticleDLL.dll`,
`xrCPU_Pipe.dll`, `xrLUA.dll`, `xrXMLParser.dll`.
**Binaries checked:** the engine DLLs and `XR_3DA.exe` were linked on 2003-10-06 07:07–07:14 UTC (`xrCore.dll`
`__DATE__` "Oct 6 2003" = build 1558), `xrGame.dll` at 09:37. `xrGame.dll` has the strings of Jim's 08:21
check-in (the boar) but not those of Dima's 09:27 one, and between them there are only Visual SourceSafe probe
files, so the tag was moved from 19:02 to the last check-in before 09:27 (09:02 UTC). The archive's
`xrLUA.dll` is still the one from 31 July; `xrXMLParser.dll` was relinked at 13:10; there is no R2 DLL.

### What appeared in this segment

- **Lua scripting** (Dima, Oles): the Lua library in the repository, script loading per game type, error
  reporting into the engine log, exported vectors, matrices, game time, particles, sounds and hits; stalkers can
  be driven by scripts through a queue of entity actions.
- **Weather** (Rainbow, Oles, Alexmx): `environment.ltx` with hourly presets, sky cubes, fog, rain density, wind,
  sun and moon lens flares and night settings — tuned in hundreds of check-ins; `IGame_Persistent` drives the
  environment every frame.
- **Renderer:** particle effects and groups live in `xrRender_R1` and `xrRender_R2`; R1 drops the D3D
  fixed-function lighting path, the projector and detail-bump blenders use shaders; engine globals (spatial
  database, console) become heap objects; interned strings (`str_container`) appear in xrCore; engine threads
  get names in the debugger.
- **xrLC:** an adaptive hemisphere tesselation phase, a separate lightmap for implicitly lit faces, a shared
  vertex lighting task counter, a reorganised build sequence.
- **Monsters:** motion manager with transitions and position states, day/night rest logic, monster bones and
  invisibility modules, a hear-sound selector; the boar (`CAI_Boar`, `[m_boar_e]`) arrives on the build day.
- **Physics and items:** cylinder bone masses, jumps along a trajectory, hardened physics capture; split armour
  immunity and protection values, weapon dispersion keys.

## Русский

Через три недели после билда 1537: в игру приходит скриптинг на Lua, погода переезжает в свой `environment.ltx`
с бликами, ветром, луной и ночными пресетами, частицы переходят в DLL рендеров, а в xrLC появляется фаза
адаптивной тесселяции для освещения от полусферы.
**Сегмент:** build-1537 → 2003-10-06 09:02 UTC, **886 check-in'ов**: Rainbow 288, Dima 157, Oles 154, Jim 89,
Alexmx 86, Dandy 53, Slipch 44, Koan 14, Andrew 1.
**Движок:** DirectX 9, `xrCore.dll`, `xrRender_R1.dll`, `xrSound.dll`, `xrCDB.dll`, `ParticleDLL.dll`,
`xrCPU_Pipe.dll`, `xrLUA.dll`, `xrXMLParser.dll`.
**Сверено с бинарниками:** DLL движка и `XR_3DA.exe` слинкованы 2003-10-06 в 07:07–07:14 UTC (`__DATE__` в
`xrCore.dll` "Oct 6 2003" = билд 1558), `xrGame.dll` — в 09:37. В `xrGame.dll` есть строки check-in'а Jim в 08:21
(кабан), но нет строк check-in'а Dima в 09:27, а между ними — только служебные файлы Visual SourceSafe, поэтому тег
перенесён с 19:02 на последний check-in перед 09:27 (09:02 UTC). `xrLUA.dll` в архиве всё ещё от 31 июля,
`xrXMLParser.dll` пересобран в 13:10, DLL R2 нет.

### Что появилось в этом сегменте

- **Скриптинг на Lua** (Dima, Oles): библиотека Lua в репозитории, загрузка скриптов по типу игры, вывод ошибок в
  лог движка, экспорт векторов, матриц, игрового времени, частиц, звуков и хитов; сталкерами можно управлять из
  скриптов через очередь действий.
- **Погода** (Rainbow, Oles, Alexmx): `environment.ltx` с пресетами по часам, кубами неба, туманом, плотностью
  дождя, ветром, бликами солнца и луны и ночными настройками — подстраивался в сотнях check-in'ов;
  `IGame_Persistent` обновляет окружение каждый кадр.
- **Рендер:** эффекты и группы частиц живут в `xrRender_R1` и `xrRender_R2`; R1 отказывается от фиксированного
  освещения D3D, блендеры проектора и detail-bump переходят на шейдеры; глобальные объекты движка
  (пространственная база, консоль) создаются в куче; в xrCore появляются интернированные строки
  (`str_container`); потоки движка получают имена в отладчике.
- **xrLC:** фаза адаптивной тесселяции по полусфере, отдельная лайтмапа для неявно освещённых граней, общий
  счётчик задач вершинного освещения, перестроенный порядок сборки.
- **Монстры:** менеджер анимаций с переходами и состояниями позы, логика отдыха днём и ночью, модули костей и
  невидимости монстров, селектор услышанных звуков; в день сборки появляется кабан (`CAI_Boar`, `[m_boar_e]`).
- **Физика и предметы:** масса цилиндрических костей, прыжки по траектории, более надёжный физический захват;
  иммунитет и защита брони разделены, ключи разброса оружия.

---

## Links / Ссылки

- [blender-xray](https://github.com/shibisty/blender-xray): X-Ray renderer museum in Blender / музей рендеров X-Ray в Blender
- [claude-commit-changer](https://github.com/shibisty/claude-commit-changer): the tool used to rewrite the commit messages / инструмент, которым переписаны сообщения коммитов
- [museum-notes](https://github.com/shibisty/xray-vss-archive/tree/museum-notes): method, build table, per-build texts / методика, таблица билдов, тексты билдов
- Source archive / исходный архив: [ixray-team/xray-vss-archive](https://github.com/ixray-team/xray-vss-archive)

[![Patreon](https://c5.patreon.com/external/logo/become_a_patron_button.png)](https://www.patreon.com/cw/shibisty)

If this project helps you, consider supporting its development on Patreon ❤️
