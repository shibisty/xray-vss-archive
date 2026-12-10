X-Ray 1.0 build 1629 (xrCore 2003-12-16)

[![Patreon](https://c5.patreon.com/external/logo/become_a_patron_button.png)](https://www.patreon.com/cw/shibisty)

Part of the X-Ray renderer museum / часть музея рендеров X-Ray:
[blender-xray](https://github.com/shibisty/blender-xray) — the original X-Ray renderers inside Blender
(оригинальные рендеры X-Ray внутри Blender). Commit messages and tags written with
[claude-commit-changer](https://github.com/shibisty/claude-commit-changer).

## English

Six days after build 1623. Oles reworks R2's light accumulation (render state caches, an FP16 colour target,
point and spot lights back on). Multiplayer gets inventory actions as network events. Patrol path links get
probabilities, and Dima starts a smooth-trajectory builder for the level graph. Game materials are checked and
stored as 16-bit ids.
**Segment:** build-1623 → 2003-12-16 14:38 UTC, **171 check-ins**: Dima 50, Oles 41, Alexmx 20, Dandy 15,
Mad Max 12, Slipch 11, Rainbow 8, Jim 7, Sidorovich 5, Koan 2.
**Engine:** DirectX 9, `xrCore.dll`, `xrRender_R1.dll`, `xrSound.dll`, `xrCDB.dll`, `ParticleDLL.dll`,
`xrCPU_Pipe.dll`, `xrLUA.dll`, `xrXMLParser.dll`, with the Ogg Vorbis DLLs.
**Binaries checked:** the core DLLs (`xrCore`, `xrCDB`, `xrSound`, `ParticleDLL`, `xrLUA`, `xrXMLParser`) were
linked on 2003-12-16 at 14:48 UTC, `XR_3DA.exe` at 14:52 and `xrRender_R1.dll`/`xrCPU_Pipe.dll` at 14:53.
`xrCore.dll` has the `__DATE__` "Dec 16 2003", which is build 1629. The original checkpoint (20:06 UTC) is after
the links, so the tag was moved to the last check-in before the core link (Oles, 14:38 UTC). No string change
between 14:38 and 14:48 can be checked in these binaries. `xrGame.dll` is a relink from the next day (12-17
13:23) and contains Dima's 12-16 18:39 string. There is no R2 DLL in the archive.

### What appeared in this segment

- **R2 renderer** (Oles): the render backend caches colour-write and cull-mode states, and the light
  accumulation passes use them. The G-buffer colour target becomes `A16B16G16R16F`. Light shader constants are
  renamed (`Ldynamic_pos`, `J_point`, `J_spot`). Directional, point and spot accumulation are re-enabled after a
  few days of experiments with bloom, the skybox and anti-aliasing switched off. Static point lights cast shadows
  in R2.
- **Textures and foliage** (Oles): textures load lazily on first use. Tree and grass wave constants are divided
  by 2π.
- **Sound:** a hardware-acceleration mode (`snd_acceleration`) that skips software-only buffer flags and the
  reverb/echo effects.
- **Multiplayer** (Mad Max): the `GE_INV_ACTION` event sends inventory actions (use, drop, fire) to other
  clients. Actor input carries the camera direction. Remote weapons apply the newest update directly, and entity
  migration is stubbed out. The deathmatch UI opens the inventory on the I key.
- **AI** (Dima, Jim): patrol path links have probabilities, so patrols pick the next point at random by weight.
  Work starts on a smooth-trajectory builder over the level graph in 2D (travel points, circles, tangents, a
  benchmark in `smooth_test.cpp`). The bloodsucker's state selection is reworked.
- **Game materials** (Alexmx): material indices became `u16`. Bones without a material get `default_object`, and
  the level builder rejects dynamic or undefined materials on static geometry. The `CSE_LevelPoint` spawn entity
  was removed.

## Русский

Через шесть дней после билда 1623. Oles переделывает накопление света в R2 (кэши состояний рендера, цветовая
цель FP16, точечные и прожекторные источники снова включены). В сетевой игре действия с инвентарём передаются
сетевыми событиями. Связи патрульных путей получили вероятности, а Dima начинает построитель плавных траекторий
по графу уровня. Игровые материалы проверяются и хранятся как 16-битные идентификаторы.
**Сегмент:** build-1623 → 2003-12-16 14:38 UTC, **171 check-in**: Dima 50, Oles 41, Alexmx 20, Dandy 15,
Mad Max 12, Slipch 11, Rainbow 8, Jim 7, Sidorovich 5, Koan 2.
**Движок:** DirectX 9, `xrCore.dll`, `xrRender_R1.dll`, `xrSound.dll`, `xrCDB.dll`, `ParticleDLL.dll`,
`xrCPU_Pipe.dll`, `xrLUA.dll`, `xrXMLParser.dll` и DLL Ogg Vorbis.
**Сверено с бинарниками:** базовые DLL (`xrCore`, `xrCDB`, `xrSound`, `ParticleDLL`, `xrLUA`, `xrXMLParser`)
слинкованы 2003-12-16 в 14:48 UTC, `XR_3DA.exe` — в 14:52, `xrRender_R1.dll`/`xrCPU_Pipe.dll` — в 14:53.
`__DATE__` в `xrCore.dll` — "Dec 16 2003", то есть билд 1629. Исходная контрольная точка (20:06 UTC) позже
линковки, поэтому тег перенесён на последний check-in перед линковкой ядра (Oles, 14:38 UTC). Изменения строк
между 14:38 и 14:48 по этим бинарникам проверить нельзя. `xrGame.dll` пересобран на следующий день (17.12,
13:23) и содержит строку Dima от 16.12, 18:39. DLL R2 в архиве нет.

### Что появилось в этом сегменте

- **Рендер R2** (Oles): бэкенд рендера кэширует состояния записи цвета и отсечения граней, их используют проходы
  накопления света. Цветовая цель G-буфера стала `A16B16G16R16F`. Константы шейдеров света переименованы
  (`Ldynamic_pos`, `J_point`, `J_spot`). Накопление направленного, точечного и прожекторного света снова
  включено после нескольких дней опытов с отключёнными bloom, небом и сглаживанием. Статические точечные
  источники в R2 отбрасывают тени.
- **Текстуры и растительность** (Oles): текстуры загружаются лениво, при первом использовании. Константы
  колыхания деревьев и травы делятся на 2π.
- **Звук:** режим аппаратного ускорения (`snd_acceleration`), в котором не используются программные флаги
  буферов и эффекты реверберации и эха.
- **Сетевая игра** (Mad Max): событие `GE_INV_ACTION` передаёт действия с инвентарём (использовать, выбросить,
  стрелять) другим клиентам. Ввод игрока передаёт направление камеры. Чужое оружие применяет последнее
  обновление напрямую, а миграция сущностей временно отключена. Интерфейс deathmatch открывает инвентарь по
  клавише I.
- **ИИ** (Dima, Jim): связи патрульных путей имеют вероятности, и патруль выбирает следующую точку случайно с
  учётом веса. Начата работа над построителем плавных траекторий по графу уровня в 2D (точки пути, окружности,
  касательные, замер скорости в `smooth_test.cpp`). Переделан выбор состояний кровососа.
- **Игровые материалы** (Alexmx): индексы материалов стали `u16`. Кости без материала получают
  `default_object`, а сборщик уровня отклоняет динамические и неопределённые материалы на статической
  геометрии. Сущность `CSE_LevelPoint` удалена.

---

## Links / Ссылки

- [blender-xray](https://github.com/shibisty/blender-xray): X-Ray renderer museum in Blender / музей рендеров X-Ray в Blender
- [claude-commit-changer](https://github.com/shibisty/claude-commit-changer): the tool used to rewrite the commit messages / инструмент, которым переписаны сообщения коммитов
- [museum-notes](https://github.com/shibisty/xray-vss-archive/tree/museum-notes): method, build table, per-build texts / методика, таблица билдов, тексты билдов
- Source archive / исходный архив: [ixray-team/xray-vss-archive](https://github.com/ixray-team/xray-vss-archive)

[![Patreon](https://c5.patreon.com/external/logo/become_a_patron_button.png)](https://www.patreon.com/cw/shibisty)

If this project helps you, consider supporting its development on Patreon ❤️
