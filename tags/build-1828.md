X-Ray 1.0 build 1828 (xrCore 2004-02-03)

[![Patreon](https://c5.patreon.com/external/logo/become_a_patron_button.png)](https://www.patreon.com/cw/shibisty)

Part of the X-Ray renderer museum / часть музея рендеров X-Ray:
[blender-xray](https://github.com/shibisty/blender-xray) — the original X-Ray renderers inside Blender
(оригинальные рендеры X-Ray внутри Blender). Commit messages and tags written with
[claude-commit-changer](https://github.com/shibisty/claude-commit-changer).

## English

One week after build 1851. Build numbers are not in date order here: 1828 is newer than build 1851. Much of
the week goes into the editors, which Alexmx rebuilds around a shared core (`ECore`). Texture loading moves
into the renderer DLLs. Post-processing gets base, gray and add colours that Lua can drive. Searchlights, bottles
and blood marks are added, and the monster configs go through several balance passes.
**Segment:** build-1851 → 2004-02-03 13:20 UTC, **799 check-ins**: Alexmx 177, Sidorovych 171, Dandy 96,
Dima 86, Oles 68, Jim 49, Koan 40, Prof 35, Slipch 28, Rainbow 24, Zmey 13, Mad Max 10, Sidorovich 1, Dk 1.
**Engine:** DirectX 9, `xrCore.dll`, `xrRender_R1.dll`, `xrRender_R2.dll`, `xrSound.dll`, `xrCDB.dll`,
`ParticleDLL.dll`, `xrCPU_Pipe.dll`, `xrLUA.dll`, `xrXMLParser.dll`, with the Ogg Vorbis DLLs.
**Binaries checked:** the core DLLs (`xrCore`, `xrCDB`, `xrLUA`, `ParticleDLL`, `xrSound`, `xrXMLParser`) were
linked on 2004-02-03 at 13:28 UTC, then `XR_3DA.exe`, both renderers and `xrCPU_Pipe` at 13:34 and `xrGame.dll`
at 13:35. `xrCore.dll` has the `__DATE__` "Feb 3 2004", which is build 1828. The original checkpoint (20:40 UTC)
is seven hours after the link, so the tag was moved to the last check-in before it (Sidorovych, 13:20 UTC). The
archive also holds the editors' C++Builder DLLs (01-27/28) and older `xrGame1/2/3` builds.

### What appeared in this segment

- **Renderers** (Oles): textures are loaded by the renderer (`IRender::texture_load`), so R1 and R2 each have
  their own texture loader. Post-processing gets base, gray and add colours (`set_color_base/gray/add`), and Lua
  post-process effectors use them. The R2 deferred blenders get a second bump sampler. A new 4x modulate blend
  mode is added. Bump maps are compressed to DXT5. Supersampling defaults to 1, and R1 shadow culling is tuned.
- **Sound:** sounds take flags instead of a loop switch, so they can play in 2D. HUD shots are 2D. Lua can read
  a sound's length.
- **Editors** (Alexmx): a shared `ECore` library holds the common editor code. Each editor gets its own UI classes
  (`UI_ShaderMain`, `UI_ActorTools`, `UI_LevelTools`…), and the global `UI` and `Tools` objects become pointers.
  The Actor Editor is rebuilt as a new project, and the old trees are kept in `ActorEditor_old` and `Editors/!old`.
  The Particle Editor is put back together file by file. The Level Editor gets copies of the engine network and
  A-Life headers and its own sound manager. Item pickers are unified.
- **Game objects:** searchlights (`O_SEARCH`) with Lua aiming, hanging lamps with health that switch off when
  broken (`SPAWN_VERSION` 45), food and breakable bottles (`CFoodItem`, `CBottleItem`), and an RPG-7 grenade split
  out. Anomalies track the objects inside them and get entrance sounds and particles. Blood marks are added.
  Torches hide their light cone when off. Bones can be marked as not pickable.
- **Monsters** (Jim, Koan, Prof): the Biting attack and explore states move to their own files. Monsters get
  threaten sounds and squad attack algorithms. Dog, pseudodog, flesh and boar are rebalanced many times
  (jumps, speeds, impulses, wound immunity).
- **Lua and levels** (Sidorovych, Zmey, Dima): Lua errors now stop the game with a message, and the core installs
  terminate handlers. Scripts include attack waves with defenders and monsters, cutscenes with a car, an
  exploding house, a barricade, NPC and searchlight classes, and a wounded stalker. A new "vibros" (emission)
  weather is added.
- **Tools:** the game graph merger sorts levels by id and checks them. Debug-only code is guarded by `DEBUG`
  across the engine. A new `CStatGraph` draws graphs.

## Русский

Неделя после билда 1851. Номера сборок здесь идут не по порядку дат: 1828 новее билда 1851. Большая часть
недели ушла на редакторы: Alexmx перестраивает их вокруг общего ядра (`ECore`). Загрузка текстур переезжает в
DLL рендеров. У постобработки появились базовый, серый и добавочный цвета, которыми может управлять Lua.
Добавлены прожекторы, бутылки и следы крови, а конфиги монстров прошли несколько раундов балансировки.
**Сегмент:** build-1851 → 2004-02-03 13:20 UTC, **799 check-in'ов**: Alexmx 177, Sidorovych 171, Dandy 96,
Dima 86, Oles 68, Jim 49, Koan 40, Prof 35, Slipch 28, Rainbow 24, Zmey 13, Mad Max 10, Sidorovich 1, Dk 1.
**Движок:** DirectX 9, `xrCore.dll`, `xrRender_R1.dll`, `xrRender_R2.dll`, `xrSound.dll`, `xrCDB.dll`,
`ParticleDLL.dll`, `xrCPU_Pipe.dll`, `xrLUA.dll`, `xrXMLParser.dll` и DLL Ogg Vorbis.
**Сверено с бинарниками:** базовые DLL (`xrCore`, `xrCDB`, `xrLUA`, `ParticleDLL`, `xrSound`, `xrXMLParser`)
слинкованы 2004-02-03 в 13:28 UTC, затем `XR_3DA.exe`, оба рендера и `xrCPU_Pipe` — в 13:34, `xrGame.dll` — в
13:35. `__DATE__` в `xrCore.dll` — "Feb 3 2004", то есть билд 1828. Исходная контрольная точка (20:40 UTC) на семь
часов позже линковки, поэтому тег перенесён на последний check-in перед ней (Sidorovych, 13:20 UTC). В архиве
также есть DLL редакторов на C++Builder (27–28.01) и более старые `xrGame1/2/3`.

### Что появилось в этом сегменте

- **Рендеры** (Oles): текстуры загружает рендер (`IRender::texture_load`), так что у R1 и R2 свой загрузчик
  текстур. У постобработки появились базовый, серый и добавочный цвета (`set_color_base/gray/add`), их используют
  эффекты постобработки на Lua. Блендеры отложенного рендера R2 получили второй сэмплер рельефа. Добавлен режим
  смешивания с умножением на 4. Карты рельефа сжимаются в DXT5. Суперсэмплинг по умолчанию равен 1, отсечение
  теней в R1 подстроено.
- **Звук:** звуки принимают флаги вместо признака зацикливания и могут играть в 2D. Выстрелы в HUD звучат в 2D.
  Lua может узнать длину звука.
- **Редакторы** (Alexmx): общий код редакторов собран в библиотеку `ECore`. У каждого редактора свои UI-классы
  (`UI_ShaderMain`, `UI_ActorTools`, `UI_LevelTools`…), а глобальные объекты `UI` и `Tools` стали указателями.
  Actor Editor пересобран как новый проект, старые деревья сохранены в `ActorEditor_old` и `Editors/!old`.
  Particle Editor собран заново файл за файлом. Level Editor получил копии сетевых заголовков и заголовков A-Life
  движка и свой менеджер звука. Окна выбора элементов унифицированы.
- **Игровые объекты:** прожекторы (`O_SEARCH`) с наведением из Lua, висячие лампы со здоровьем, которые гаснут
  при поломке (`SPAWN_VERSION` 45), еда и бьющиеся бутылки (`CFoodItem`, `CBottleItem`), граната РПГ-7 выделена в
  отдельный класс. Аномалии отслеживают объекты внутри себя и получили звуки и частицы входа. Добавлены следы
  крови. Фонарик прячет конус света, когда выключен. Кости можно пометить как невыбираемые.
- **Монстры** (Jim, Koan, Prof): состояния атаки и исследования кусающихся монстров вынесены в отдельные файлы.
  У монстров появились звуки угрозы и алгоритмы атаки отрядом. Собака, псевдособака, плоть и кабан много раз
  перебалансированы (прыжки, скорости, импульсы, иммунитет к ранениям).
- **Lua и уровни** (Sidorovych, Zmey, Dima): ошибки Lua теперь останавливают игру с сообщением, ядро ставит
  обработчики terminate. Среди скриптов — волны атаки с защитниками и монстрами, катсцены с машиной, взрыв дома,
  баррикада, классы NPC и прожектора, раненый сталкер. Добавлена новая погода «выброс» (vibros).
- **Инструменты:** сборщик игрового графа сортирует уровни по id и проверяет их. Отладочный код по всему движку
  закрыт `DEBUG`. Новый `CStatGraph` рисует графики.

---

## Links / Ссылки

- [blender-xray](https://github.com/shibisty/blender-xray): X-Ray renderer museum in Blender / музей рендеров X-Ray в Blender
- [claude-commit-changer](https://github.com/shibisty/claude-commit-changer): the tool used to rewrite the commit messages / инструмент, которым переписаны сообщения коммитов
- [museum-notes](https://github.com/shibisty/xray-vss-archive/tree/museum-notes): method, build table, per-build texts / методика, таблица билдов, тексты билдов
- Source archive / исходный архив: [ixray-team/xray-vss-archive](https://github.com/ixray-team/xray-vss-archive)

[![Patreon](https://c5.patreon.com/external/logo/become_a_patron_button.png)](https://www.patreon.com/cw/shibisty)

If this project helps you, consider supporting its development on Patreon ❤️
