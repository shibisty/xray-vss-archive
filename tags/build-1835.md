X-Ray 1.0 build 1835 (xrCore 2004-02-10)

[![Patreon](https://c5.patreon.com/external/logo/become_a_patron_button.png)](https://www.patreon.com/cw/shibisty)

Part of the X-Ray renderer museum / часть музея рендеров X-Ray:
[blender-xray](https://github.com/shibisty/blender-xray) — the original X-Ray renderers inside Blender
(оригинальные рендеры X-Ray внутри Blender). Commit messages and tags written with
[claude-commit-changer](https://github.com/shibisty/claude-commit-changer).

## English

The next day after build 1834. Frustum culling is optimised, the renderer gets an occluder hook, and R1 caches
projected shadows per receiver. ODE switches to a quad tree collision space. Searchlights become projectors
with a cone bone. Monster sounds move to the shared sound player.
**Segment:** build-1834 → 2004-02-10 13:11 UTC, **139 check-ins**: Oles 27, Dima 24, Dandy 21, Sidorovych 19,
Prof 14, Slipch 9, Mad Max 6, Koan 5, Jim 5, Alexmx 4, Rainbow 3, Zmey 2.
**Engine:** DirectX 9, `xrCore.dll`, `xrRender_R1.dll`, `xrRender_R2.dll`, `xrSound.dll`, `xrCDB.dll`,
`ParticleDLL.dll`, `xrCPU_Pipe.dll`, `xrLUA.dll`, `xrXMLParser.dll`, with the Ogg Vorbis DLLs.
**Binaries checked:** `xrCore.dll` and `xrLUA.dll` were linked on 2004-02-10 at 13:15 UTC. `xrCore.dll` has the
`__DATE__` "Feb 10 2004", which is build 1835. `xrCDB`, `xrSound` and `XR_3DA.exe` followed at 13:30–13:31, the
renderers at 14:03 and `xrGame.dll` at 14:04. Dandy's 12:15 silencer light keys are in the binaries, and Oles's
14:35 removal of debug strings is not. The original checkpoint (20:21 UTC) is after the link, so the tag was
moved to the last check-in before it (Sidorovych, 13:11 UTC).

### What appeared in this segment

- **Culling** (Oles): frustum planes cache their AABB overlap index, and boxes are tested as packed float arrays
  (`Fbox::data()`). The detail manager and scene graph builders in both renderers use the new tests.
  `IRender::add_Occluder` is added as a first hook for screen-space occluders.
- **R1 shadows:** the light projector caches projected shadows per receiver (`LightProjector_Cache.cpp`). A
  comment records the `tir2.xrdemo` benchmark going from 45.2 to 61.8.
- **Physics** (Slipch): the ODE collision space becomes a quad tree sized from the level bounds.
- **Game objects:** searchlights are renamed projectors (`CLSID_OBJECT_PROJECTOR`) and get a cone bone, and Lua
  can turn them on and off. Hanging lamps lose several properties (`SPAWN_VERSION` 49). The HUD cursor shares its
  ray query with the actor for picking up items. Wallmark size moves to the ammo.
- **AI and Lua** (Dima): sound types are split into category and action bits. Lua can read a monster's memory.
  Monster sounds move to the shared sound player, and stalkers in weak attack aim at the remembered enemy
  position. The script manual documents the memory info class and sound type masks.

## Русский

Следующий день после билда 1834. Отсечение по пирамиде видимости оптимизировано, у рендера появилась точка для
окклюдеров, R1 кэширует проецируемые тени по приёмникам. ODE переходит на пространство коллизий в виде
дерева квадрантов. Прожекторы становятся проекторами с костью конуса. Звуки монстров переходят на общий
проигрыватель звуков.
**Сегмент:** build-1834 → 2004-02-10 13:11 UTC, **139 check-in'ов**: Oles 27, Dima 24, Dandy 21, Sidorovych 19,
Prof 14, Slipch 9, Mad Max 6, Koan 5, Jim 5, Alexmx 4, Rainbow 3, Zmey 2.
**Движок:** DirectX 9, `xrCore.dll`, `xrRender_R1.dll`, `xrRender_R2.dll`, `xrSound.dll`, `xrCDB.dll`,
`ParticleDLL.dll`, `xrCPU_Pipe.dll`, `xrLUA.dll`, `xrXMLParser.dll` и DLL Ogg Vorbis.
**Сверено с бинарниками:** `xrCore.dll` и `xrLUA.dll` слинкованы 2004-02-10 в 13:15 UTC. `__DATE__` в `xrCore.dll` —
"Feb 10 2004", то есть билд 1835. `xrCDB`, `xrSound` и `XR_3DA.exe` собраны в 13:30–13:31, рендеры — в 14:03,
`xrGame.dll` — в 14:04. Ключи света глушителя от Dandy (12:15) в бинарниках есть, а удаление отладочных строк от
Oles (14:35) ещё не применено. Исходная контрольная точка (20:21 UTC) позже линковки, поэтому тег перенесён на
последний check-in перед ней (Sidorovych, 13:11 UTC).

### Что появилось в этом сегменте

- **Отсечение** (Oles): плоскости пирамиды видимости кэшируют индекс проверки AABB, а боксы проверяются как
  упакованные массивы float (`Fbox::data()`). Менеджер деталей и построение графа сцены в обоих рендерах
  используют новые проверки. Добавлен `IRender::add_Occluder` — первая точка для экранных окклюдеров.
- **Тени R1:** проектор света кэширует проецируемые тени по приёмникам (`LightProjector_Cache.cpp`). В
  комментарии записан рост бенчмарка `tir2.xrdemo` с 45.2 до 61.8.
- **Физика** (Slipch): пространство коллизий ODE стало деревом квадрантов по границам уровня.
- **Игровые объекты:** прожекторы переименованы в проекторы (`CLSID_OBJECT_PROJECTOR`) и получили кость конуса,
  Lua может их включать и выключать. Висячие лампы потеряли несколько свойств (`SPAWN_VERSION` 49). Курсор HUD
  делится своим лучом с актором для подбора предметов. Размер следа от попадания перенесён в патроны.
- **ИИ и Lua** (Dima): типы звуков разделены на биты категории и действия. Lua может читать память монстра.
  Звуки монстров перешли на общий проигрыватель, а сталкеры в слабой атаке целятся в запомненную позицию врага.
  В руководстве по скриптам описаны класс информации о памяти и маски типов звуков.

---

## Links / Ссылки

- [blender-xray](https://github.com/shibisty/blender-xray): X-Ray renderer museum in Blender / музей рендеров X-Ray в Blender
- [claude-commit-changer](https://github.com/shibisty/claude-commit-changer): the tool used to rewrite the commit messages / инструмент, которым переписаны сообщения коммитов
- [museum-notes](https://github.com/shibisty/xray-vss-archive/tree/museum-notes): method, build table, per-build texts / методика, таблица билдов, тексты билдов
- Source archive / исходный архив: [ixray-team/xray-vss-archive](https://github.com/ixray-team/xray-vss-archive)

[![Patreon](https://c5.patreon.com/external/logo/become_a_patron_button.png)](https://www.patreon.com/cw/shibisty)

If this project helps you, consider supporting its development on Patreon ❤️
