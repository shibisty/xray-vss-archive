X-Ray 1.0 unofficial render checkpoint no-1490-may (2003-05-30)

[![Patreon](https://c5.patreon.com/external/logo/become_a_patron_button.png)](https://www.patreon.com/cw/shibisty)

Part of the X-Ray renderer museum / часть музея рендеров X-Ray:
[blender-xray](https://github.com/shibisty/blender-xray) — the original X-Ray renderers inside Blender
(оригинальные рендеры X-Ray внутри Blender). Commit messages and tags written with
[claude-commit-changer](https://github.com/shibisty/claude-commit-changer).

## English

**Not an official build.** An unofficial render checkpoint: the state of the source tree at the end of 2003-05-30
(UTC+3), when this renderer change was complete, as if a render programmer had built the engine that evening. The
number comes from the build number formula of `xr_3da/log.cpp` for that date. No binaries of this date are known.
**Milestone:** R2: post-process anti-aliasing in the combine phase.
**Authors:** Oles. **Inside segment:** build-1475 (official builds are tagged `build-*`).
**Milestone commit:** original `322e1ce26a` (2003-05-30 08:04 UTC); the tag is on the last check-in of the day (UTC+3).

From 2003-05-19 to 2003-05-30 the R2 combine phase received an edge-detecting antialiasing pass. It first renders from the generic target into the backbuffer, then was split into a blur pass and an edge-detection pass, with console commands r2_aa_break, r2_aa_weight and r2_aa_kernel. On 2003-05-30 the r2_aa flag was added and the combine phase reworked around it.

## Русский

**Не официальный билд.** Неофициальный чекпоинт рендера: состояние исходников на конец 2003-05-30 (UTC+3), когда это
изменение рендера было завершено, — как если бы программист рендера собрал движок в тот вечер. Номер получен по
формуле номера билда из `xr_3da/log.cpp` для этой даты. Бинарники этой даты неизвестны.
**Веха:** R2: постобработочное сглаживание в фазе combine.
**Авторы:** Oles. **Внутри сегмента:** build-1475 (официальные билды отмечены тегами `build-*`).
**Коммит вехи:** исходный `322e1ce26a` (2003-05-30 08:04 UTC); тег стоит на последнем чекине дня (UTC+3).

С 19 по 30 мая 2003 в фазу combine рендера R2 добавлен проход сглаживания с поиском границ. Сначала он рисует из generic-таргета в бэкбуфер, затем разделён на проходы размытия и поиска краёв, добавлены консольные команды r2_aa_break, r2_aa_weight и r2_aa_kernel. 30 мая введён флаг r2_aa и переработана фаза combine.

---

## Links / Ссылки

- [blender-xray](https://github.com/shibisty/blender-xray): X-Ray renderer museum in Blender / музей рендеров X-Ray в Blender
- [claude-commit-changer](https://github.com/shibisty/claude-commit-changer): the tool used to rewrite the commit messages / инструмент, которым переписаны сообщения коммитов
- [museum-notes](https://github.com/shibisty/xray-vss-archive/tree/museum-notes): method, build table, per-build texts / методика, таблица билдов, тексты билдов
- Source archive / исходный архив: [ixray-team/xray-vss-archive](https://github.com/ixray-team/xray-vss-archive)

[![Patreon](https://c5.patreon.com/external/logo/become_a_patron_button.png)](https://www.patreon.com/cw/shibisty)

If this project helps you, consider supporting its development on Patreon ❤️
