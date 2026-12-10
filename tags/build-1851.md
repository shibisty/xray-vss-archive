X-Ray 1.0 build 1851 (xrCore 2004-01-26)

[![Patreon](https://c5.patreon.com/external/logo/become_a_patron_button.png)](https://www.patreon.com/cw/shibisty)

Part of the X-Ray renderer museum / часть музея рендеров X-Ray:
[blender-xray](https://github.com/shibisty/blender-xray) — the original X-Ray renderers inside Blender
(оригинальные рендеры X-Ray внутри Blender). Commit messages and tags written with
[claude-commit-changer](https://github.com/shibisty/claude-commit-changer).

## English

Five weeks after build 1632, over the New Year. This is the first build after a change in how the engine counts
build numbers, so 1851 comes before 1828 in time. R2's deferred pipeline gets shadowed point and spot lights,
an encoded G-buffer and new decompression paths. R1 gets per-pixel point lights and glows. Stalker AI is
rebuilt on manager classes and a templated state machine. Physics objects can sleep and are synced over the
network. Weapons get shell ejection, smoke and a shared shooting/explosion code path.
**Segment:** build-1632 → 2004-01-26 17:25 UTC, **1648 check-ins**: Dima 348, Jim 257, Dandy 232, Oles 192,
Alexmx 172, Slipch 134, Andrew 88, Mad Max 76, Koan 63, Sidorovych 37, Prof 15, Sidorovich 13, Rainbow 12,
Zmey 5, Dk 4.
**Engine:** DirectX 9, `xrCore.dll`, `xrRender_R1.dll`, `xrRender_R2.dll`, `xrSound.dll`, `xrCDB.dll`,
`ParticleDLL.dll`, `xrCPU_Pipe.dll`, `xrLUA.dll`, `xrXMLParser.dll`, with the Ogg Vorbis DLLs.
**Binaries checked:** the core DLLs (`xrCore`, `xrCDB`, `xrLUA`, `ParticleDLL`, `xrXMLParser`) were linked on
2004-01-26 at 17:43–17:44 UTC. `xrCore.dll` has the `__DATE__` "Jan 26 2004", which is build 1851, and it already
contains Alexmx's 13:16 "Duplicate section" check. The original checkpoint (17:45 UTC) is two minutes after the
core link, so the tag was moved to the last check-in before it (Dandy, 17:25 UTC). `xrSound.dll` was relinked on
01-27 at 14:45, `XR_3DA.exe` and both renderers at 16:10 that day, and `xrGame.dll` on 01-28 at 11:43. The
archive also holds the editors' C++Builder DLLs (01-27) and older `xrGame1/2/3/_old` builds.

### What appeared in this segment

- **R2 renderer** (Oles): lights are sorted into shadowed and unshadowed point and spot lists, and each frame
  renders shadow maps and then accumulates light. Point-light cube faces are clipped against the view frustum,
  and a fixed light coordinate system reduces flicker. The G-buffer uses encoding tables (`float2RG`,
  `float2B`) and a normalization cube map, and depth is encoded into three channels. Decompression has a path for
  non-NV3x cards. Shaders are compiled through the renderer (`IRender::CompileShader`), and the shader folder
  comes from `IRender::getShaderPath()`.
- **R1 renderer** (Oles): per-pixel point lights (`LightPPA`) work again, with point-light passes in the
  blenders. Glows (`IRender_Glow`) are used by torches and hanging lamps. The HUD is lit by light volumes.
  `CHWCaps` is reworked, and the backend supports user clip planes.
- **Textures and formats:** bump maps are packed as DXT5 normal maps with gloss, built per mip level. The OGF
  format gets a description chunk (source file, author, build time), and single-bone meshes use a hardware path.
  Sound files store their minimum and maximum distance and game type in the Ogg comment. `level.ai` stores cover
  in 4 bits per direction (`XRAI_CURRENT_VERSION` 5).
- **Particles** (Alexmx): `ParticleAction` becomes an exported class with virtual methods, effects gain editor
  data and single-size sources, and the Particle Editor gets a domain editor.
- **AI** (Dima, Jim): stalkers are rebuilt on manager classes (memory, sound, material, damage, location,
  selectors). A templated state manager gets ALife, combat and death states, and an object handler drives
  weapon actions including grenade throwing. Detail paths support reverse motion. Biting monsters get velocity
  masks, motion statistics, squad attack algorithms, step sounds and corpse approach. `monsters.ltx` is split
  into one file per monster.
- **Physics and network** (Slipch, Mad Max): physics objects can freeze and go to sleep below velocity thresholds.
  Physics state is synced in inventory item and grenade updates with correction and prediction hooks. Ragdolls
  inherit the character's velocity, and hits on corpses can push them upward. Car headlights work. The network
  packet limit doubles to 16 KB.
- **Weapons** (Dandy, Andrew, Koan): firing code moves into `CShootingObject`, shared with explosives. Damage
  depends on material and bullet piercing. Weapons get shell ejection, smoke and a second fire point. A PB pistol
  is added. Missiles are thrown from the HUD bone. `CHudItem` is shared by weapons and missiles. Many balance and
  HUD position tuning passes.
- **Lua and gameplay:** callbacks can be Lua functions, traders have trade callbacks, NPCs can carry a torch on a
  bone, and info portions can be sent through the PDA and placed on the map with fog of war. Weather and
  post-process effectors are exported to Lua. A `run_script` console command loads scripts at runtime. New
  scripts: attack waves, gameplay demos, a flesh eating a corpse, patrols with random phrases.
- **Editors** (Alexmx): preferences became an object, folder expansion is remembered, and the C++Builder core
  DLL group builds in release mode. `CInifile` now stops on duplicate sections.

## Русский

Пять недель после билда 1632, через Новый год. Это первый билд после смены способа подсчёта номеров сборок,
поэтому по времени 1851 идёт раньше 1828. Отложенный конвейер R2 получает точечные и прожекторные источники с
тенями, закодированный G-буфер и новые пути распаковки. R1 получает попиксельные точечные источники и ореолы
(glow). ИИ сталкеров перестроен на классах-менеджерах и шаблонном автомате состояний. Физические объекты умеют
«засыпать» и синхронизируются по сети. У оружия появились выброс гильз, дым и общий код стрельбы и взрывов.
**Сегмент:** build-1632 → 2004-01-26 17:25 UTC, **1648 check-in'ов**: Dima 348, Jim 257, Dandy 232, Oles 192,
Alexmx 172, Slipch 134, Andrew 88, Mad Max 76, Koan 63, Sidorovych 37, Prof 15, Sidorovich 13, Rainbow 12,
Zmey 5, Dk 4.
**Движок:** DirectX 9, `xrCore.dll`, `xrRender_R1.dll`, `xrRender_R2.dll`, `xrSound.dll`, `xrCDB.dll`,
`ParticleDLL.dll`, `xrCPU_Pipe.dll`, `xrLUA.dll`, `xrXMLParser.dll` и DLL Ogg Vorbis.
**Сверено с бинарниками:** базовые DLL (`xrCore`, `xrCDB`, `xrLUA`, `ParticleDLL`, `xrXMLParser`) слинкованы
2004-01-26 в 17:43–17:44 UTC. `__DATE__` в `xrCore.dll` — "Jan 26 2004", то есть билд 1851, и в нём уже есть
проверка «Duplicate section» от Alexmx (13:16). Исходная контрольная точка (17:45 UTC) на две минуты позже
линковки ядра, поэтому тег перенесён на последний check-in перед ней (Dandy, 17:25 UTC). `xrSound.dll` пересобран
27.01 в 14:45, `XR_3DA.exe` и оба рендера — в 16:10 того же дня, `xrGame.dll` — 28.01 в 11:43. В архиве также
есть DLL редакторов на C++Builder (27.01) и более старые `xrGame1/2/3/_old`.

### Что появилось в этом сегменте

- **Рендер R2** (Oles): источники света делятся на списки точечных и прожекторных с тенями и без, и каждый кадр
  сначала строит карты теней, затем накапливает свет. Грани кубической карты точечного источника отсекаются по
  пирамиде видимости, а фиксированная система координат источника уменьшает мерцание. G-буфер использует таблицы
  кодирования (`float2RG`, `float2B`) и кубическую карту нормализации, глубина кодируется в три канала. У
  распаковки появился путь для карт не NV3x. Шейдеры компилируются через рендер (`IRender::CompileShader`), а
  папку шейдеров задаёт `IRender::getShaderPath()`.
- **Рендер R1** (Oles): снова работают попиксельные точечные источники (`LightPPA`), в блендерах есть проходы
  для них. Ореолы (`IRender_Glow`) используют фонарики и висячие лампы. HUD освещается объёмами света.
  Переработан `CHWCaps`, бэкенд поддерживает пользовательские плоскости отсечения.
- **Текстуры и форматы:** карты рельефа упаковываются в DXT5-карты нормалей с бликом и строятся по уровням мипов.
  В OGF появился блок описания (исходный файл, автор, время сборки), меши с одной костью идут по аппаратному
  пути. Звуковые файлы хранят минимальную и максимальную дистанцию и тип звука в комментарии Ogg. `level.ai`
  хранит укрытие по 4 бита на направление (`XRAI_CURRENT_VERSION` 5).
- **Частицы** (Alexmx): `ParticleAction` стал экспортируемым классом с виртуальными методами, эффекты получили
  данные редактора и источники одного размера, в Particle Editor появился редактор областей.
- **ИИ** (Dima, Jim): сталкеры перестроены на классах-менеджерах (память, звук, материал, повреждения,
  местоположение, селекторы). Шаблонный менеджер состояний получил состояния A-Life, боя и смерти, а обработчик
  объектов управляет действиями с оружием, включая бросок гранаты. Детальные пути поддерживают движение задом.
  Кусающиеся монстры получили маски скоростей, статистику анимаций, алгоритмы атаки отрядом, звуки шагов и
  подход к трупу. `monsters.ltx` разделён на отдельный файл для каждого монстра.
- **Физика и сеть** (Slipch, Mad Max): физические объекты замораживаются и засыпают ниже порогов скорости.
  Состояние физики передаётся в обновлениях предметов инвентаря и гранат с поправкой и предсказанием. Рэгдолл
  наследует скорость персонажа, попадания могут подбрасывать трупы вверх. Работают фары машин. Предел сетевого
  пакета удвоен до 16 КБ.
- **Оружие** (Dandy, Andrew, Koan): код стрельбы вынесен в `CShootingObject`, общий с взрывчаткой. Урон зависит
  от материала и пробивной способности патрона. У оружия появились выброс гильз, дым и вторая точка выстрела.
  Добавлен пистолет ПБ. Гранаты бросаются из кости HUD. `CHudItem` общий для оружия и метательных предметов.
  Много проходов балансировки и настройки положения оружия в HUD.
- **Lua и геймплей:** обратными вызовами могут быть функции Lua, у торговцев есть обратный вызов торговли, NPC
  носят фонарик на кости, информация передаётся через КПК и отмечается на карте с туманом войны. Погода и
  эффекты постобработки экспортированы в Lua. Консольная команда `run_script` загружает скрипты на лету. Новые
  скрипты: волны атаки, демо-геймплей, плоть, поедающая труп, патрули со случайными фразами.
- **Редакторы** (Alexmx): настройки стали объектом, раскрытые папки запоминаются, группа базовых DLL на
  C++Builder собирается в релизном режиме. `CInifile` теперь останавливается на повторяющихся секциях.

---

## Links / Ссылки

- [blender-xray](https://github.com/shibisty/blender-xray): X-Ray renderer museum in Blender / музей рендеров X-Ray в Blender
- [claude-commit-changer](https://github.com/shibisty/claude-commit-changer): the tool used to rewrite the commit messages / инструмент, которым переписаны сообщения коммитов
- [museum-notes](https://github.com/shibisty/xray-vss-archive/tree/museum-notes): method, build table, per-build texts / методика, таблица билдов, тексты билдов
- Source archive / исходный архив: [ixray-team/xray-vss-archive](https://github.com/ixray-team/xray-vss-archive)

[![Patreon](https://c5.patreon.com/external/logo/become_a_patron_button.png)](https://www.patreon.com/cw/shibisty)

If this project helps you, consider supporting its development on Patreon ❤️
