X-Ray 1.0 unofficial render checkpoint no-1468-apr (2003-04-08)

[![Patreon](https://c5.patreon.com/external/logo/become_a_patron_button.png)](https://www.patreon.com/cw/shibisty)

Part of the X-Ray renderer museum / часть музея рендеров X-Ray:
[blender-xray](https://github.com/shibisty/blender-xray) — the original X-Ray renderers inside Blender
(оригинальные рендеры X-Ray внутри Blender). Commit messages and tags written with
[claude-commit-changer](https://github.com/shibisty/claude-commit-changer).

## English

**Not an official build.** An unofficial render checkpoint: the state of the source tree at the end of 2003-04-08
(UTC+3), when this renderer change was complete, as if a render programmer had built the engine that evening. The
number comes from the build number formula of `xr_3da/log.cpp` for that date. No binaries of this date are known.
**Milestone:** Deferred R2 renderer draws a G-buffer.
**Authors:** Oles. **Inside segment:** build-1469 (official builds are tagged `build-*`).
**Milestone commit:** original `f35aa224d9` (2003-04-08 15:47 UTC); the tag is on the last check-in of the day (UTC+3).

Between 2003-04-01 and 2003-04-08 the xrRender_R2 DLL was created next to R1, with its own scene graph, level loader, light database (CLight_DB) and blender set (deffer_flat, tree, detail). CRenderTarget creates the G-buffer position, normal and colour targets, phase_scene and phase_combine render into them, and a debug full-screen quad can show each buffer. The first sun shadow-map setup (CLight_Render_Direct) is in place but not yet used for lighting.

## Русский

**Не официальный билд.** Неофициальный чекпоинт рендера: состояние исходников на конец 2003-04-08 (UTC+3), когда это
изменение рендера было завершено, — как если бы программист рендера собрал движок в тот вечер. Номер получен по
формуле номера билда из `xr_3da/log.cpp` для этой даты. Бинарники этой даты неизвестны.
**Веха:** Отложенный рендер R2 выводит G-буфер.
**Авторы:** Oles. **Внутри сегмента:** build-1469 (официальные билды отмечены тегами `build-*`).
**Коммит вехи:** исходный `f35aa224d9` (2003-04-08 15:47 UTC); тег стоит на последнем чекине дня (UTC+3).

С 1 по 8 апреля 2003 рядом с R1 создана DLL xrRender_R2 со своим графом сцены, загрузчиком уровня, базой источников света CLight_DB и набором блендеров (deffer_flat, tree, detail). CRenderTarget создаёт G-буфер из позиции, нормали и цвета, фазы phase_scene и phase_combine рисуют в него, а отладочный полноэкранный квад показывает каждый буфер. Заготовка теневой карты солнца (CLight_Render_Direct) уже есть, но в освещении пока не участвует.

---

## Links / Ссылки

- [blender-xray](https://github.com/shibisty/blender-xray): X-Ray renderer museum in Blender / музей рендеров X-Ray в Blender
- [claude-commit-changer](https://github.com/shibisty/claude-commit-changer): the tool used to rewrite the commit messages / инструмент, которым переписаны сообщения коммитов
- [museum-notes](https://github.com/shibisty/xray-vss-archive/tree/museum-notes): method, build table, per-build texts / методика, таблица билдов, тексты билдов
- Source archive / исходный архив: [ixray-team/xray-vss-archive](https://github.com/ixray-team/xray-vss-archive)

[![Patreon](https://c5.patreon.com/external/logo/become_a_patron_button.png)](https://www.patreon.com/cw/shibisty)

If this project helps you, consider supporting its development on Patreon ❤️
