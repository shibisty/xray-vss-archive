X-Ray 1.0 unofficial render checkpoint no-1490-apr (2003-04-30)

[![Patreon](https://c5.patreon.com/external/logo/become_a_patron_button.png)](https://www.patreon.com/cw/shibisty)

Part of the X-Ray renderer museum / часть музея рендеров X-Ray:
[blender-xray](https://github.com/shibisty/blender-xray) — the original X-Ray renderers inside Blender
(оригинальные рендеры X-Ray внутри Blender). Commit messages and tags written with
[claude-commit-changer](https://github.com/shibisty/claude-commit-changer).

## English

**Not an official build.** An unofficial render checkpoint: the state of the source tree at the end of 2003-04-30
(UTC+3), when this renderer change was complete, as if a render programmer had built the engine that evening. The
number comes from the build number formula of `xr_3da/log.cpp` for that date. No binaries of this date are known.
**Milestone:** R2: bloom, sky pass, spot and unshadowed lights.
**Authors:** Oles. **Inside segment:** build-1469 (official builds are tagged `build-*`).
**Milestone commit:** original `a28d792590` (2003-04-30 16:00 UTC); the tag is on the last check-in of the day (UTC+3).

Between 2003-04-21 and 2003-04-30 R2 got bump-mapped materials (_bump textures, tangent basis from NVMeshMender in xrLC), a material lookup texture for specular and a separate bloom pipeline with Gaussian filter passes and a bloom threshold. The sky is rendered in its own phase and composed in a second combine pass. On 2003-04-30 unshadowed point lights (CBlender_accum_point_uns) and spot lights with their own shadow-map phase and CBlender_accum_spot were added.

## Русский

**Не официальный билд.** Неофициальный чекпоинт рендера: состояние исходников на конец 2003-04-30 (UTC+3), когда это
изменение рендера было завершено, — как если бы программист рендера собрал движок в тот вечер. Номер получен по
формуле номера билда из `xr_3da/log.cpp` для этой даты. Бинарники этой даты неизвестны.
**Веха:** R2: bloom, небо отдельным проходом, прожекторы.
**Авторы:** Oles. **Внутри сегмента:** build-1469 (официальные билды отмечены тегами `build-*`).
**Коммит вехи:** исходный `a28d792590` (2003-04-30 16:00 UTC); тег стоит на последнем чекине дня (UTC+3).

С 21 по 30 апреля 2003 в R2 появились материалы с bump-картами (текстуры _bump, касательный базис из NVMeshMender в xrLC), текстура-таблица материалов для бликов и отдельный конвейер bloom с гауссовыми проходами и порогом. Небо рисуется отдельной фазой и накладывается вторым проходом combine. 30 апреля добавлены точечные источники без теней (CBlender_accum_point_uns) и прожекторы со своей фазой теневой карты и блендером CBlender_accum_spot.

---

## Links / Ссылки

- [blender-xray](https://github.com/shibisty/blender-xray): X-Ray renderer museum in Blender / музей рендеров X-Ray в Blender
- [claude-commit-changer](https://github.com/shibisty/claude-commit-changer): the tool used to rewrite the commit messages / инструмент, которым переписаны сообщения коммитов
- [museum-notes](https://github.com/shibisty/xray-vss-archive/tree/museum-notes): method, build table, per-build texts / методика, таблица билдов, тексты билдов
- Source archive / исходный архив: [ixray-team/xray-vss-archive](https://github.com/ixray-team/xray-vss-archive)

[![Patreon](https://c5.patreon.com/external/logo/become_a_patron_button.png)](https://www.patreon.com/cw/shibisty)

If this project helps you, consider supporting its development on Patreon ❤️
