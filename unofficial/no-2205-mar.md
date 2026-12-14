X-Ray 1.0 unofficial render checkpoint no-2205-mar (2005-03-15)

## English

**Not an official build.** An unofficial render checkpoint: the state of the source tree at the end of 2005-03-15
(UTC+3), when this renderer change was complete, as if a render programmer had built the engine that evening. The
number comes from the build number formula of `xr_3da/log.cpp` for that date. No binaries of this date are known.
**Milestone:** HOM triangle sorting, LOD tuning, dynamic light clip.
**Authors:** Oles, Alexmx. **Inside segment:** build-2205 (official builds are tagged `build-*`).
**Milestone commit:** original `96a327c867` (2005-03-15 16:31 UTC); the tag is on the last check-in of the day (UTC+3).

HOM occluder triangles are sorted by their centers (Mar 4-5) and the occluder skip test was inverted (Mar 15), with HOM statistics shown in debug. Screen-space-area LOD thresholds were rescaled (Mar 1), deferred models got an alpha-test path (Mar 2), models are prefetched (models_Prefetch, Mar 15) and R1 fades dynamic lights by distance with r1_dlights_clip.

## Русский

**Не официальный билд.** Неофициальный чекпоинт рендера: состояние исходников на конец 2005-03-15 (UTC+3), когда это
изменение рендера было завершено, — как если бы программист рендера собрал движок в тот вечер. Номер получен по
формуле номера билда из `xr_3da/log.cpp` для этой даты. Бинарники этой даты неизвестны.
**Веха:** Сортировка HOM, подстройка LOD, затухание динамики.
**Авторы:** Oles, Alexmx. **Внутри сегмента:** build-2205 (официальные билды отмечены тегами `build-*`).
**Коммит вехи:** исходный `96a327c867` (2005-03-15 16:31 UTC); тег стоит на последнем чекине дня (UTC+3).

Треугольники HOM-окклюдеров сортируются по центрам (4-5 марта), инвертирован тест пропуска окклюдера (15 марта), статистика HOM выводится в отладке. Пересчитаны пороги LOD по экранной площади (1 марта), у отложенных моделей появился alpha-test (2 марта), модели предзагружаются (models_Prefetch, 15 марта), а R1 плавно гасит динамические источники по дистанции через r1_dlights_clip.
