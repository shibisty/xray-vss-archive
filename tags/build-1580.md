X-Ray 1.0 build 1580 (xrCore 2003-10-28)

[![Patreon](https://c5.patreon.com/external/logo/become_a_patron_button.png)](https://www.patreon.com/cw/shibisty)

Part of the X-Ray renderer museum / часть музея рендеров X-Ray:
[blender-xray](https://github.com/shibisty/blender-xray) — the original X-Ray renderers inside Blender
(оригинальные рендеры X-Ray внутри Blender). Commit messages and tags written with
[claude-commit-changer](https://github.com/shibisty/claude-commit-changer).

## English

Eleven days after build 1569: the weather gets thunderstorms and a full 24-hour cycle with dawns and nights,
designers start writing Lua scenes (guards, alarms, a trader, a state-machine library), physics shells can break,
the R1 renderer gets a light database and a new dynamic light manager, and the OGF format stores shaders by ID.
**Segment:** build-1569 → 2003-10-28 16:17 UTC, **867 check-ins**: Koan 197, Dandy 149, Rainbow 131,
Alexmx 109, Dima 96, Oles 95, Jim 55, Slipch 34, Andrew 1.
**Engine:** DirectX 9, `xrCore.dll`, `xrRender_R1.dll`, `xrSound.dll`, `xrCDB.dll`, `ParticleDLL.dll`,
`xrCPU_Pipe.dll`, `xrLUA.dll`, `xrXMLParser.dll`.
**Binaries checked:** `XR_3DA.exe` and all engine DLLs were linked on 2003-10-28 at 16:42 UTC (`xrCore.dll`
`__DATE__` "Oct 28 2003" = build 1580); a string removed by Oles' 15:13 bulk check-in is already gone. The
original checkpoint (19:37 UTC) is after the link, so the tag was moved to the last check-in before it
(16:17 UTC). The archive's `xrGame.dll` is a later relink (2003-10-30); there is no R2 DLL.

### What appeared in this segment

- **Weather:** lightning (`CEffect_Thunderbolt`) with thunder at the bolt position and a "groza" storm preset;
  a full 24-hour cycle of weather sections including sunrises and nights; lens flares with their own shaders and
  separate rise/fall blend times; the environment gets its own game time and time factor.
- **Lua scenes** (Koan, Dandy): zone callbacks, scripted stalker dialogues and alarm/fight reactions, an artefact
  merging script, a finite-state-machine library, a scripted trader (`CAI_Trader` now a `CScriptMonster`),
  patrol-path movement actions and monster action states exported to Lua; scripts can refer to their own
  namespace through `this`.
- **Renderer:** R1 gets `CLight_DB` with static lights from the level and a reworked dynamic light manager
  (`CLightR_Manager`, point and spot lights); lights are found through the spatial database; the normal pass is
  sorted by screen-space area; a fifth shader element and documented R1 element slots; R2 takes the sun from a
  light object; the PGO trace macro in the render backend.
- **Formats:** OGF stores a shader ID in its header instead of a texture chunk; xrLC format version 16 and
  fixed-point lightmap colours.
- **Physics and AI:** breakable physics shells (fractures and a shell splitter), monster jumps tuned in
  `monsters.ltx`; Dima's templated A* with interchangeable open-list storages (binary heaps, bucket lists) in
  xrAI; a game-time clock on the server.

## Русский

Через одиннадцать дней после билда 1569: в погоде появляются грозы и полный суточный цикл с рассветами и ночами,
дизайнеры начинают писать сцены на Lua (охрана, тревога, торговец, библиотека конечных автоматов), физические
оболочки научились ломаться, рендер R1 получает базу источников света и новый менеджер динамического света, а
формат OGF хранит шейдеры по ID.
**Сегмент:** build-1569 → 2003-10-28 16:17 UTC, **867 check-in'ов**: Koan 197, Dandy 149, Rainbow 131,
Alexmx 109, Dima 96, Oles 95, Jim 55, Slipch 34, Andrew 1.
**Движок:** DirectX 9, `xrCore.dll`, `xrRender_R1.dll`, `xrSound.dll`, `xrCDB.dll`, `ParticleDLL.dll`,
`xrCPU_Pipe.dll`, `xrLUA.dll`, `xrXMLParser.dll`.
**Сверено с бинарниками:** `XR_3DA.exe` и все DLL движка слинкованы 2003-10-28 в 16:42 UTC (`__DATE__` в
`xrCore.dll` "Oct 28 2003" = билд 1580); строки, удалённой большим check-in'ом Oles в 15:13, уже нет. Исходная
контрольная точка (19:37 UTC) позже линковки, поэтому тег перенесён на последний check-in перед ней
(16:17 UTC). `xrGame.dll` в архиве пересобран позже (2003-10-30), DLL R2 нет.

### Что появилось в этом сегменте

- **Погода:** молнии (`CEffect_Thunderbolt`) с громом в точке удара и пресет грозы «groza»; полный суточный цикл
  погодных секций с рассветами и ночами; блики со своими шейдерами и раздельным временем нарастания и затухания;
  у окружения своё игровое время и множитель времени.
- **Сцены на Lua** (Koan, Dandy): обратные вызовы зон, скриптовые диалоги сталкеров и реакции на тревогу и бой,
  скрипт объединения артефактов, библиотека конечных автоматов, скриптовый торговец (`CAI_Trader` теперь
  `CScriptMonster`), действия движения по патрульным путям и состояния действий монстров экспортированы в Lua;
  скрипт может обращаться к своему пространству имён через `this`.
- **Рендер:** R1 получает `CLight_DB` со статическими источниками из уровня и переработанный менеджер
  динамического света (`CLightR_Manager`, точечные и направленные источники); источники ищутся через
  пространственную базу; обычный проход сортируется по экранной площади; пятый элемент шейдера и описанные слоты
  элементов R1; R2 берёт солнце из объекта-источника; макрос трассировки PGO в бэкенде рендера.
- **Форматы:** OGF хранит ID шейдера в заголовке вместо чанка текстуры; версия формата xrLC 16 и лайтмапы с
  цветом в фиксированной точке.
- **Физика и ИИ:** разрушаемые физические оболочки (разломы и разделитель оболочек), параметры прыжков монстров в
  `monsters.ltx`; шаблонный A* Dima в xrAI со сменными хранилищами открытого списка (двоичные кучи, списки
  корзин); часы игрового времени на сервере.

---

## Links / Ссылки

- [blender-xray](https://github.com/shibisty/blender-xray): X-Ray renderer museum in Blender / музей рендеров X-Ray в Blender
- [claude-commit-changer](https://github.com/shibisty/claude-commit-changer): the tool used to rewrite the commit messages / инструмент, которым переписаны сообщения коммитов
- [museum-notes](https://github.com/shibisty/xray-vss-archive/tree/museum-notes): method, build table, per-build texts / методика, таблица билдов, тексты билдов
- Source archive / исходный архив: [ixray-team/xray-vss-archive](https://github.com/ixray-team/xray-vss-archive)

[![Patreon](https://c5.patreon.com/external/logo/become_a_patron_button.png)](https://www.patreon.com/cw/shibisty)

If this project helps you, consider supporting its development on Patreon ❤️
