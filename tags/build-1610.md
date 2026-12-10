X-Ray 1.0 build 1610 (xrCore 2003-11-27)

[![Patreon](https://c5.patreon.com/external/logo/become_a_patron_button.png)](https://www.patreon.com/cw/shibisty)

Part of the X-Ray renderer museum / часть музея рендеров X-Ray:
[blender-xray](https://github.com/shibisty/blender-xray) — the original X-Ray renderers inside Blender
(оригинальные рендеры X-Ray внутри Blender). Commit messages and tags written with
[claude-commit-changer](https://github.com/shibisty/claude-commit-changer).

## English

A month after build 1580 and the busiest segment so far. Shaders start being described in Lua, sounds move to
Ogg Vorbis with a streaming cache, and R1 gets dynamic point and spot lights. The renderers share a common scene
graph. The AI moves to a new compact level graph with a generic A* engine. Weapons get attachable addons,
artefacts become objects, and physics objects can break apart.
**Segment:** build-1580 → 2003-11-27 10:42 UTC, **1517 check-ins**: Oles 387, Dima 318, Koan 250, Jim 149,
Dandy 137, Slipch 106, Alexmx 73, Rainbow 46, Mad Max 32, Sidorovich 15, Andrew 4.
**Engine:** DirectX 9, `xrCore.dll`, `xrRender_R1.dll`, `xrSound.dll`, `xrCDB.dll`, `ParticleDLL.dll`,
`xrCPU_Pipe.dll`, `xrLUA.dll`, `xrXMLParser.dll`; luabind now also lives in `XR_3DA.exe`.
**Binaries checked:** the core DLLs (`xrCore`, `xrCDB`, `xrSound`, `ParticleDLL`, `xrLUA`, `xrXMLParser`) were
linked on 2003-11-27 at 12:20–12:21 UTC. `XR_3DA.exe`, `xrGame.dll`, `xrRender_R1.dll` and `xrCPU_Pipe.dll` were
linked at 13:46 UTC. `xrCore.dll` has the `__DATE__` "Nov 27 2003", which is build 1610.
- Oles' 09:56 `-netsim` switch is in the executable.
- His 10:54 debug message in R1 `LightShadows.cpp` is not in `xrRender_R1.dll`, although it was still in the
  source at 13:46.
- Dandy's 11:45 grenade-launcher strings are not in `xrGame.dll`.

So the sources were fetched before 10:54. The tag was moved from the original checkpoint (19:59 UTC) to the last
check-in before 10:54 (Oles, 10:42 UTC). There is no R2 DLL in the archive.

### What appeared in this segment

- **Lua shaders** (Oles): `ResourceManager_Scripting.cpp` exports the shader compiler and samplers to Lua through
  luabind. Every file in `$game_shaders$` becomes a Lua namespace. Shader elements (`normal`, `normal_hq`,
  `l_point`, `l_spot`, `l_special`) are compiled by Lua functions next to the C++ blenders. Shader constants
  can be bound globally (`RegisterConstantSetup`) and looked up by name. A debug heap checker in xrCore
  (an overrun footer, `dbg_check`, `HeapValidate`) was used to chase heap corruption in this code.
- **Renderer:** the R1 scene graph is split into a shared `R_dsgraph_structure` (`r__dsgraph_*`, `r__sector*`).
  R2 builds on it too. R1 gets render phases (normal, point, spot) with dynamic point and spot lights and
  projective spot shadows, and a four-tap blur for shadows and projections. A PERF ALERT overlay was added to
  the statistics screen. The view distance became a 0.1–1.0 scale of the weather's far plane. Rain is tinted by
  the weather.
- **Sound:** xrSound switches to Ogg Vorbis, and all game sound lookups now load `.ogg`. An LRU sound cache
  decompresses per cache line; its size is set by the `snd_cache_size` console command, 16 MB by default. The
  statistics screen shows cache hits and misses.
- **Animation formats:** `SkeletonAnimated` / `SkeletonRigid` / `SkeletonCustom` replace the old body-instance
  code. The `OGF_MOTIONS2` format has quantized rotation and optional translation keys with a CRC per bone.
  Bone parts are stored in the editors. The ActorEditor gets a clip editor, and the editors get new thumbnail
  classes and a sound library.
- **AI and navigation** (Dima): there is a new `CLevelGraph` / `CGameGraph` and a generic graph engine. Path and
  location managers are built on templates, and evaluators weigh light, cover and enemy. `level.ai` uses compact
  nodes (packed positions, 21-bit links, cover values palettized with NeuQuant; `XRAI_CURRENT_VERSION` 4) and is
  loaded without copying. Many open-list storages were benchmarked for A*.
- **Monsters** (Jim): jumps, a motion manager with shared animation data, morale, a damaged state, the
  pseudodog, monster groups, per-bone hit effects, and eating corpses.
- **Gameplay** (Dandy, Slipch): an artefact merger and about ten artefact classes; weapon addons (scope,
  silencer, grenade launcher) that can be disabled, permanent or attachable, synced over the network.
  Breakable physics objects split into pieces; their fracture limits come from bone break force and torque in
  the OGF. A single `jtWheel` joint replaces the six per-axis wheel joints.
- **Lua scenes** (Koan, Jim): guards, veterans, angry stalkers and monster scenes; `see()` by section,
  `who_hit_name`; the engine gets its own Lua layer.
- **Network:** the `-netsim` switch uses the DirectPlay 8 network simulator. Client and server update rates can
  go down to 1.
- **Weather** (Rainbow): a "sarkofag" weather preset, hourly weather presets for the whole day, and rain density
  tuning.

## Русский

Через месяц после билда 1580, и это самый насыщенный сегмент на данный момент. Шейдеры начинают описываться на
Lua, звук переходит на Ogg Vorbis с потоковым кэшем, а R1 получает динамические точечные и прожекторные
источники света. У рендеров теперь общий граф сцены. ИИ переходит на новый компактный граф уровня с обобщённым
движком A*. У оружия появляются навесные аддоны, артефакты становятся отдельными объектами, а физические
объекты научились разламываться.
**Сегмент:** build-1580 → 2003-11-27 10:42 UTC, **1517 check-in'ов**: Oles 387, Dima 318, Koan 250, Jim 149,
Dandy 137, Slipch 106, Alexmx 73, Rainbow 46, Mad Max 32, Sidorovich 15, Andrew 4.
**Движок:** DirectX 9, `xrCore.dll`, `xrRender_R1.dll`, `xrSound.dll`, `xrCDB.dll`, `ParticleDLL.dll`,
`xrCPU_Pipe.dll`, `xrLUA.dll`, `xrXMLParser.dll`; luabind теперь есть и в `XR_3DA.exe`.
**Сверено с бинарниками:** базовые DLL (`xrCore`, `xrCDB`, `xrSound`, `ParticleDLL`, `xrLUA`, `xrXMLParser`)
слинкованы 2003-11-27 в 12:20–12:21 UTC. `XR_3DA.exe`, `xrGame.dll`, `xrRender_R1.dll` и `xrCPU_Pipe.dll`
слинкованы в 13:46 UTC. `__DATE__` в `xrCore.dll` — "Nov 27 2003", то есть билд 1610.
- Ключ `-netsim`, добавленный Oles в 09:56, в exe есть.
- Его отладочного сообщения в `LightShadows.cpp` R1 от 10:54 в `xrRender_R1.dll` нет, хотя в 13:46 оно ещё было
  в исходниках.
- Строк подствольного гранатомёта, добавленных Dandy в 11:45, в `xrGame.dll` нет.

Значит, исходники были взяты до 10:54. Тег перенесён с исходной контрольной точки (19:59 UTC) на последний
check-in перед 10:54 (Oles, 10:42 UTC). DLL R2 в архиве нет.

### Что появилось в этом сегменте

- **Шейдеры на Lua** (Oles): `ResourceManager_Scripting.cpp` экспортирует компилятор шейдеров и сэмплеры в Lua
  через luabind. Каждый файл в `$game_shaders$` становится пространством имён Lua. Элементы шейдера (`normal`,
  `normal_hq`, `l_point`, `l_spot`, `l_special`) компилируются функциями Lua наряду с C++-блендерами. Константы
  шейдеров можно привязывать глобально (`RegisterConstantSetup`) и искать по имени. Отладочная проверка кучи в
  xrCore (контрольный хвост от переполнения, `dbg_check`, `HeapValidate`) понадобилась, чтобы найти порчу памяти
  в этом коде.
- **Рендер:** граф сцены R1 вынесен в общий `R_dsgraph_structure` (`r__dsgraph_*`, `r__sector*`), на нём же
  строится R2. R1 получает фазы рендера (обычная, точечная, прожекторная) с динамическими точечными и
  прожекторными источниками и проективными тенями от прожекторов, а также четырёхточечное размытие теней и
  проекций. На экран статистики добавлено предупреждение PERF ALERT. Дальность видимости стала множителем
  0.1–1.0 к дальней плоскости погоды. Цвет дождя теперь задаётся погодой.
- **Звук:** xrSound переходит на Ogg Vorbis, и все звуки игры теперь загружаются из `.ogg`. LRU-кэш звука
  распаковывает данные построчно; его размер задаёт консольная команда `snd_cache_size`, по умолчанию 16 МБ. На
  экране статистики видны попадания и промахи кэша.
- **Форматы анимации:** `SkeletonAnimated` / `SkeletonRigid` / `SkeletonCustom` заменяют старый код
  body-instance. В формате `OGF_MOTIONS2` ключи вращения квантованы, ключи перемещения необязательны, у каждой
  кости есть CRC. Редакторы сохраняют части тела. В ActorEditor появился редактор клипов, в редакторах — новые
  классы миниатюр и библиотека звуков.
- **ИИ и навигация** (Dima): новые `CLevelGraph` / `CGameGraph` и обобщённый движок графов. Менеджеры путей и
  выбора позиций построены на шаблонах, а оценщики учитывают свет, укрытия и врага. `level.ai` хранится в
  компактных узлах (упакованные позиции, 21-битные связи, значения укрытий сведены в палитру NeuQuant;
  `XRAI_CURRENT_VERSION` 4) и загружается без копирования. Для A* сравнили множество вариантов хранения открытого
  списка.
- **Монстры** (Jim): прыжки, менеджер анимаций с общими данными, мораль, состояние «ранен», псевдособака, группы
  монстров, эффекты попаданий по костям, поедание трупов.
- **Геймплей** (Dandy, Slipch): объединение артефактов и около десяти классов артефактов. Аддоны оружия (прицел,
  глушитель, подствольный гранатомёт) могут быть отключены, встроены или навесными и синхронизируются по сети.
  Разрушаемые физические объекты разламываются на части; пределы разлома берутся из силы и момента разрыва
  костей в OGF. Шесть отдельных колёсных шарниров по осям заменены одним `jtWheel`.
- **Сцены на Lua** (Koan, Jim): охрана, ветераны, злые сталкеры, сцены с монстрами; `see()` по секции,
  `who_hit_name`; у движка появился собственный слой Lua.
- **Сеть:** ключ `-netsim` включает сетевой симулятор DirectPlay 8. Частоту обновлений клиента и сервера можно
  снизить до 1.
- **Погода** (Rainbow): пресет «sarkofag», почасовые пресеты погоды на все сутки, настройка плотности дождя.

---

## Links / Ссылки

- [blender-xray](https://github.com/shibisty/blender-xray): X-Ray renderer museum in Blender / музей рендеров X-Ray в Blender
- [claude-commit-changer](https://github.com/shibisty/claude-commit-changer): the tool used to rewrite the commit messages / инструмент, которым переписаны сообщения коммитов
- [museum-notes](https://github.com/shibisty/xray-vss-archive/tree/museum-notes): method, build table, per-build texts / методика, таблица билдов, тексты билдов
- Source archive / исходный архив: [ixray-team/xray-vss-archive](https://github.com/ixray-team/xray-vss-archive)

[![Patreon](https://c5.patreon.com/external/logo/become_a_patron_button.png)](https://www.patreon.com/cw/shibisty)

If this project helps you, consider supporting its development on Patreon ❤️
