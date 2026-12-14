X-Ray 1.0 unofficial render checkpoint no-1468-jul (2003-07-08)

[![Patreon](https://c5.patreon.com/external/logo/become_a_patron_button.png)](https://www.patreon.com/cw/shibisty)

Part of the X-Ray renderer museum / часть музея рендеров X-Ray:
[blender-xray](https://github.com/shibisty/blender-xray) — the original X-Ray renderers inside Blender
(оригинальные рендеры X-Ray внутри Blender). Commit messages and tags written with
[claude-commit-changer](https://github.com/shibisty/claude-commit-changer).

## English

**Not an official build.** An unofficial render checkpoint: the state of the source tree at the end of 2003-07-08
(UTC+3), when this renderer change was complete, as if a render programmer had built the engine that evening. The
number comes from the build number formula of `xr_3da/log.cpp` for that date. No binaries of this date are known.
**Milestone:** Lights and renderables managed by spatial database.
**Authors:** Oles. **Inside segment:** build-1475 (official builds are tagged `build-*`).
**Milestone commit:** original `820fb04957` (2003-07-08 13:54 UTC); the tag is on the last check-in of the day (UTC+3).

From 2003-07-01 to 2003-07-08 the renderers were switched to the new spatial database: renderables (IRenderable) feed the light tracker, R1 lights became spatial objects (R1_light) with a separate directional light, and R1 gets a sorted list of dynamic renderables. On 2003-07-08 R2 followed: lights are spatial objects, dynamic lights and shadow-map casters come from spatial queries in Render, and CPortalTraverser was added. Visible light selection no longer depends on per-sector lists.

## Русский

**Не официальный билд.** Неофициальный чекпоинт рендера: состояние исходников на конец 2003-07-08 (UTC+3), когда это
изменение рендера было завершено, — как если бы программист рендера собрал движок в тот вечер. Номер получен по
формуле номера билда из `xr_3da/log.cpp` для этой даты. Бинарники этой даты неизвестны.
**Веха:** Источники света и объекты через пространственную базу.
**Авторы:** Oles. **Внутри сегмента:** build-1475 (официальные билды отмечены тегами `build-*`).
**Коммит вехи:** исходный `820fb04957` (2003-07-08 13:54 UTC); тег стоит на последнем чекине дня (UTC+3).

С 1 по 8 июля 2003 рендеры переведены на новую пространственную базу: IRenderable питают трекер света, в R1 источники стали пространственными объектами (R1_light) с отдельным направленным светом и списком отсортированных динамических объектов. 8 июля то же сделано в R2: источники — пространственные объекты, динамические лампы и кастеры теней берутся пространственными запросами в Render, добавлен CPortalTraverser. Выбор видимого света больше не зависит от списков по секторам.

---

## Links / Ссылки

- [blender-xray](https://github.com/shibisty/blender-xray): X-Ray renderer museum in Blender / музей рендеров X-Ray в Blender
- [claude-commit-changer](https://github.com/shibisty/claude-commit-changer): the tool used to rewrite the commit messages / инструмент, которым переписаны сообщения коммитов
- [museum-notes](https://github.com/shibisty/xray-vss-archive/tree/museum-notes): method, build table, per-build texts / методика, таблица билдов, тексты билдов
- Source archive / исходный архив: [ixray-team/xray-vss-archive](https://github.com/ixray-team/xray-vss-archive)

[![Patreon](https://c5.patreon.com/external/logo/become_a_patron_button.png)](https://www.patreon.com/cw/shibisty)

If this project helps you, consider supporting its development on Patreon ❤️
