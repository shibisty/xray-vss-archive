X-Ray 1.0 build 1829 (xrCore 2004-02-04)

[![Patreon](https://c5.patreon.com/external/logo/become_a_patron_button.png)](https://www.patreon.com/cw/shibisty)

Part of the X-Ray renderer museum / часть музея рендеров X-Ray:
[blender-xray](https://github.com/shibisty/blender-xray) — the original X-Ray renderers inside Blender
(оригинальные рендеры X-Ray внутри Blender). Commit messages and tags written with
[claude-commit-changer](https://github.com/shibisty/claude-commit-changer).

## English

The next day after build 1828. The core gets its own string comparison and an engine-wide switch to it.
Particle sprites briefly move to world space and back. Searchlights aim from editor-chosen bones. Stalker
weapon actions run through the object handler state machine.
**Segment:** build-1828 → 2004-02-04 16:51 UTC, **110 check-ins**: Dima 25, Jim 17, Oles 16, Dandy 11,
Alexmx 10, Dk 9, Sidorovych 6, Prof 5, Mad Max 5, Koan 4, Zmey 2.
**Engine:** DirectX 9, `xrCore.dll`, `xrRender_R1.dll`, `xrRender_R2.dll`, `xrSound.dll`, `xrCDB.dll`,
`ParticleDLL.dll`, `xrCPU_Pipe.dll`, `xrLUA.dll`, `xrXMLParser.dll`, `ode.dll`, with the Ogg Vorbis DLLs.
**Binaries checked:** the core DLLs (`xrCore`, `xrCDB`, `xrLUA`, `ParticleDLL`, `xrSound`, `xrXMLParser`) were
linked on 2004-02-04 at 17:11 UTC. `xrCore.dll` has the `__DATE__` "Feb 4 2004", which is build 1829. The
original checkpoint (19:42 UTC) is after the core link, so the tag was moved to the last check-in before it
(Jim, 16:51 UTC). `XR_3DA.exe` and both renderers were relinked on 02-05 at 09:12, and `xrGame.dll` at 14:30
that day. That `xrGame.dll` already has Dima's evening script changes from 02-04. `ode.dll` was rebuilt on
02-04 at 12:32.

### What appeared in this segment

- **Core** (Oles): `xr_strcmp` replaces `strcmp` across the engine, Lua and the XML parser. It and `timestamp()`
  move into the new `xrCore/_std_extensions.cpp` and are exported from `xrCore.dll`.
- **Physics:** ODE switches to the fast stepper (`dWorldStepFast1`) with automatic disabling. Skeleton collision
  is sized by visible bones (`LL_VisibleBoneCount`).
- **Particles** (Alexmx): effect sprites are switched from screen-space to world-space quads in the engine,
  both renderers and the editors, and then switched back the same day. The Particle Editor statistics graph
  gets sub-graphs.
- **AI and Lua** (Dima, Jim, Zmey): stalker weapon actions from Lua go through the object handler state machine.
  Script actions get `initialize()`. NPCs can talk with an animation. Look actions can follow a game object,
  which is used for searchlights. Biting monsters explore sounds differently and keep sounds in memory longer.
- **Searchlights** (Jim): the spawn data gets a guide bone and a rotation bone (`SPAWN_VERSION` 46), so the light
  and glow follow bones chosen in the editor.
- **Inventory** (Dandy): members are renamed, slot activation is checked, and food, missiles and grenades report
  whether they are hidden.

## Русский

Следующий день после билда 1828. Ядро получает своё сравнение строк, и движок целиком переходит на него. Спрайты
частиц ненадолго переводятся в мировые координаты и обратно. Прожекторы наводятся по костям, выбранным в
редакторе. Действия сталкеров с оружием идут через автомат состояний обработчика объектов.
**Сегмент:** build-1828 → 2004-02-04 16:51 UTC, **110 check-in'ов**: Dima 25, Jim 17, Oles 16, Dandy 11,
Alexmx 10, Dk 9, Sidorovych 6, Prof 5, Mad Max 5, Koan 4, Zmey 2.
**Движок:** DirectX 9, `xrCore.dll`, `xrRender_R1.dll`, `xrRender_R2.dll`, `xrSound.dll`, `xrCDB.dll`,
`ParticleDLL.dll`, `xrCPU_Pipe.dll`, `xrLUA.dll`, `xrXMLParser.dll`, `ode.dll` и DLL Ogg Vorbis.
**Сверено с бинарниками:** базовые DLL (`xrCore`, `xrCDB`, `xrLUA`, `ParticleDLL`, `xrSound`, `xrXMLParser`)
слинкованы 2004-02-04 в 17:11 UTC. `__DATE__` в `xrCore.dll` — "Feb 4 2004", то есть билд 1829. Исходная
контрольная точка (19:42 UTC) позже линковки ядра, поэтому тег перенесён на последний check-in перед ней (Jim,
16:51 UTC). `XR_3DA.exe` и оба рендера пересобраны 05.02 в 09:12, `xrGame.dll` — в 14:30 того же дня, и в нём
уже есть вечерние правки скриптов Dima от 04.02. `ode.dll` пересобран 04.02 в 12:32.

### Что появилось в этом сегменте

- **Ядро** (Oles): `xr_strcmp` заменяет `strcmp` во всём движке, в Lua и в XML-парсере. Эта функция и
  `timestamp()` переезжают в новый `xrCore/_std_extensions.cpp` и экспортируются из `xrCore.dll`.
- **Физика:** ODE переходит на быстрый шаг (`dWorldStepFast1`) с автоматическим отключением объектов. Коллизия
  скелета считается по видимым костям (`LL_VisibleBoneCount`).
- **Частицы** (Alexmx): спрайты эффектов переводятся из экранных координат в мировые в движке, обоих рендерах и
  редакторах, а в тот же день возвращаются обратно. График статистики в Particle Editor получил подграфики.
- **ИИ и Lua** (Dima, Jim, Zmey): действия сталкеров с оружием из Lua идут через автомат состояний обработчика
  объектов. У скриптовых действий появился `initialize()`. NPC могут говорить с анимацией. Действие взгляда
  может следить за игровым объектом — это используется для прожекторов. Кусающиеся монстры иначе исследуют
  звуки и дольше их помнят.
- **Прожекторы** (Jim): в данных спавна появились кость наведения и кость поворота (`SPAWN_VERSION` 46), так что
  свет и ореол следуют за костями, выбранными в редакторе.
- **Инвентарь** (Dandy): поля переименованы, активация слота проверяется, еда, метательные предметы и гранаты
  сообщают, спрятаны ли они.

---

## Links / Ссылки

- [blender-xray](https://github.com/shibisty/blender-xray): X-Ray renderer museum in Blender / музей рендеров X-Ray в Blender
- [claude-commit-changer](https://github.com/shibisty/claude-commit-changer): the tool used to rewrite the commit messages / инструмент, которым переписаны сообщения коммитов
- [museum-notes](https://github.com/shibisty/xray-vss-archive/tree/museum-notes): method, build table, per-build texts / методика, таблица билдов, тексты билдов
- Source archive / исходный архив: [ixray-team/xray-vss-archive](https://github.com/ixray-team/xray-vss-archive)

[![Patreon](https://c5.patreon.com/external/logo/become_a_patron_button.png)](https://www.patreon.com/cw/shibisty)

If this project helps you, consider supporting its development on Patreon ❤️
