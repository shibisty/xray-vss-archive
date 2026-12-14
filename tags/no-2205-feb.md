X-Ray 1.0 unofficial render checkpoint no-2205-feb (2005-02-15)

[![Patreon](https://c5.patreon.com/external/logo/become_a_patron_button.png)](https://www.patreon.com/cw/shibisty)

Part of the X-Ray renderer museum / часть музея рендеров X-Ray:
[blender-xray](https://github.com/shibisty/blender-xray) — the original X-Ray renderers inside Blender
(оригинальные рендеры X-Ray внутри Blender). Commit messages and tags written with
[claude-commit-changer](https://github.com/shibisty/claude-commit-changer).

## English

**Not an official build.** An unofficial render checkpoint: the state of the source tree at the end of 2005-02-15
(UTC+3), when this renderer change was complete, as if a render programmer had built the engine that evening. The
number comes from the build number formula of `xr_3da/log.cpp` for that date. No binaries of this date are known.
**Milestone:** R2 Z-prefill and fast-path shadow geometry.
**Authors:** Oles. **Inside segment:** build-2205 (official builds are tagged `build-*`).
**Milestone commit:** original `f8fb5355b2` (2005-02-15 10:12 UTC); the tag is on the last check-in of the day (UTC+3).

R2 got an optional Z-fill pass (r2_zfill flag and distance, Feb 8) with merged shadow-map phases and SE_R2_* shader elements, plus CBackend::set_Scissor. On Feb 14-15 it began loading alternative geometry from level.geomx and rendering the OGF_FASTPATH fast mesh in the shadow-map phase, including FProgressive.

## Русский

**Не официальный билд.** Неофициальный чекпоинт рендера: состояние исходников на конец 2005-02-15 (UTC+3), когда это
изменение рендера было завершено, — как если бы программист рендера собрал движок в тот вечер. Номер получен по
формуле номера билда из `xr_3da/log.cpp` для этой даты. Бинарники этой даты неизвестны.
**Веха:** R2: Z-prefill и быстрая геометрия для теней.
**Авторы:** Oles. **Внутри сегмента:** build-2205 (официальные билды отмечены тегами `build-*`).
**Коммит вехи:** исходный `f8fb5355b2` (2005-02-15 10:12 UTC); тег стоит на последнем чекине дня (UTC+3).

В R2 добавлен необязательный проход Z-fill (флаг и дистанция r2_zfill, 8 февраля), слиты фазы теневых карт и введены элементы шейдеров SE_R2_*, а в CBackend появился set_Scissor. 14-15 февраля R2 начал грузить альтернативную геометрию из level.geomx и рисовать быструю сетку OGF_FASTPATH в фазе теневых карт, в том числе для FProgressive.

---

## Links / Ссылки

- [blender-xray](https://github.com/shibisty/blender-xray): X-Ray renderer museum in Blender / музей рендеров X-Ray в Blender
- [claude-commit-changer](https://github.com/shibisty/claude-commit-changer): the tool used to rewrite the commit messages / инструмент, которым переписаны сообщения коммитов
- [museum-notes](https://github.com/shibisty/xray-vss-archive/tree/museum-notes): method, build table, per-build texts / методика, таблица билдов, тексты билдов
- Source archive / исходный архив: [ixray-team/xray-vss-archive](https://github.com/ixray-team/xray-vss-archive)

[![Patreon](https://c5.patreon.com/external/logo/become_a_patron_button.png)](https://www.patreon.com/cw/shibisty)

If this project helps you, consider supporting its development on Patreon ❤️
