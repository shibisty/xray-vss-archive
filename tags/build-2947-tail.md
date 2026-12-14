X-Ray 1.0 after patch 1.0003: the last VSS check-ins (2007-05-08 .. 2007-06-28)

[![Patreon](https://c5.patreon.com/external/logo/become_a_patron_button.png)](https://www.patreon.com/cw/shibisty)

Part of the X-Ray renderer museum / часть музея рендеров X-Ray:
[blender-xray](https://github.com/shibisty/blender-xray) — the original X-Ray renderers inside Blender
(оригинальные рендеры X-Ray внутри Blender). Commit messages and tags written with
[claude-commit-changer](https://github.com/shibisty/claude-commit-changer).

## English

Not a build: the 23 check-ins the archive keeps after the content of patch 1.0003, from 8 May to the last check-in
of the whole VSS history on 28 June 2007 (the four April check-ins that 1.0003 left out are tagged with that patch,
see `build-2947-patch3`). No build of these months is in the collection, and none of the check-ins
touches C++: they change only configs (`.ltx`), scripts and XML, plus the project file. The content looks like work
on the next patch: a new flare device, binoculars, trader supplies, hit probabilities per difficulty and multiplayer
menu options.
**Segment:** build-2947-patch3 → 2007-06-28, **23 check-ins**: Andy 14, Dima 6, Stohe 2, Dk 1. By month: May 17,
June 6.
**Engine:** as in build 2947; no engine source changes in this segment.
**Binaries checked:** none; there is no build to check against. The tag marks the last VSS check-in of the archive
(Dima, 2007-06-28). Patch 1.0003 (8 May 2007 15:43 UTC) ends before this segment: its first check-in, `w_rg6.ltx`
of 8 May 13:26 UTC, is not in the patch. Patch 1.0004 (files of 15 August 2007) was built after the last check-in;
its `gamedata.dbb`, read with `tools/xrdb.py`, takes only part of this segment (see below and
`analysis/post_vss.md`). Build 3120 (August 2007) postdates the archive.

### What appeared in this segment

- **Items** (Andy, Dk, 05-08..13): eight check-ins tune the binoculars' HUD position and zoom offset (05-10); a new
  device `w_flare.ltx` (class `WP_FLARE`); the RG-6 duplet sound name is fixed; Barman and Duty traders check
  after-quest supplies first.
- **Project and identity** (Dima, 05-18..29): `xrstalker.vcproj` is converted from Visual Studio 2003 to 2005, and
  `[identity_immunities]` in `defines.ltx` gets hit probabilities per difficulty, 0.20–0.50.
- **Last check-ins**: on 06-11 Dima adds a third parameter to `add_animation` in all scripts; on 06-20 Andy removes an
  old HUD layout and a stray copy of the system configs and adds a multiplayer button, server filters and ping
  warnings to the main menu. The last two check-ins of the archive (Dima, 06-28 17:15 and 17:18 UTC) edit
  `keep_item()` in `death_manager.script`.

### What reached the later patches

Patch 1.0004 (August 2007) has, byte for byte, the hidden artefacts row in the actor statistics (05-12), the hit probabilities in
`defines.ltx` (05-29), the seven scripts with the third `add_animation` parameter (06-11) and the multiplayer menu
of 06-20; patches 1.0005 and 1.0006 rework that menu further. The trader supply order (05-13) and the net result of
the two `keep_item()` check-ins (06-28) are in 1.0004 too, inside files that were edited again outside VSS. Not in
any patch up to 1.0006: the RG-6 sound fix, the eight binocular check-ins (the patches keep the binoculars of 7 May)
and the flare device. The project-file check-ins and the removal of stray copies do not touch game data.

## Русский

Это не билд, а 23 чекина, которые архив хранит после контента патча 1.0003: с 8 мая до последнего чекина всей
истории VSS 28 июня 2007 года (четыре апрельских чекина, не вошедших в 1.0003, отмечены тегом этого патча, см.
`build-2947-patch3`). Билдов этих месяцев в коллекции нет, и ни один чекин не трогает C++: меняются только
конфиги (`.ltx`), скрипты и XML, плюс файл проекта. По содержанию это похоже на работу над следующим патчем: новое
устройство-фальшфейер, бинокль, поставки торговцев, вероятности попадания по уровням сложности и настройки
мультиплеерного меню.
**Сегмент:** build-2947-patch3 → 2007-06-28, **23 чекина**: Andy 14, Dima 6, Stohe 2, Dk 1. По месяцам: май 17,
июнь 6.
**Движок:** как в билде 2947, исходники движка в этом сегменте не меняются.
**Проверено по бинарникам:** нет, сверять не с чем. Тег стоит на последнем чекине VSS в архиве (Dima, 2007-06-28).
Патч 1.0003 (8 мая 2007, 15:43 UTC) заканчивается до этого сегмента: его первого чекина, `w_rg6.ltx` от 8 мая 13:26
UTC, в патче нет. Патч 1.0004 (файлы от 15 августа 2007) собран после последнего чекина; его `gamedata.dbb`,
прочитанный через `tools/xrdb.py`, берёт из этого сегмента только часть (см. ниже и `analysis/post_vss.md`). Билд
3120 (август 2007) вышел уже после конца архива.

### Что появилось в этом сегменте

- **Предметы** (Andy, Dk, 05-08..13): восемь чекинов настраивают положение бинокля в HUD и смещение при зуме (05-10);
  новое устройство `w_flare.ltx` (класс `WP_FLARE`); исправлено имя звука дуплета РГ-6; торговцы Бармен и Долг сначала
  проверяют поставки после квестов.
- **Проект и иммунитеты** (Dima, 05-18..29): `xrstalker.vcproj` переведён с Visual Studio 2003 на 2005, в
  `[identity_immunities]` файла `defines.ltx` появились вероятности попадания по уровням сложности, 0.20–0.50.
- **Последние чекины**: 06-11 Dima добавляет третий параметр `add_animation` во всех скриптах; 06-20 Andy удаляет
  старую раскладку HUD и лишнюю копию системных конфигов и добавляет в главное меню кнопку мультиплеера, фильтры
  серверов и предупреждения о пинге. Два последних чекина архива (Dima, 06-28 17:15 и 17:18 UTC) правят `keep_item()`
  в `death_manager.script`.

### Что дошло до следующих патчей

В патче 1.0004 (август 2007) байт в байт есть скрытая строка артефактов в статистике актора (05-12), вероятности попадания в
`defines.ltx` (05-29), семь скриптов с третьим параметром `add_animation` (06-11) и мультиплеерное меню от 06-20;
патчи 1.0005 и 1.0006 переделывают это меню дальше. Порядок поставок торговцев (05-13) и итог двух чекинов
`keep_item()` (06-28) в 1.0004 тоже есть, но внутри файлов, которые потом правили ещё раз вне VSS. Ни в один патч
до 1.0006 не попали исправление звука РГ-6, восемь чекинов бинокля (в патчах бинокль от 7 мая) и фальшфейер. Чекины
файла проекта и удаление лишних копий игровых данных не касаются.

---

## Links / Ссылки

- [blender-xray](https://github.com/shibisty/blender-xray): X-Ray renderer museum in Blender / музей рендеров X-Ray в Blender
- [claude-commit-changer](https://github.com/shibisty/claude-commit-changer): the tool used to rewrite the commit messages / инструмент, которым переписаны сообщения коммитов
- [museum-notes](https://github.com/shibisty/xray-vss-archive/tree/museum-notes): method, build table, per-build texts / методика, таблица билдов, тексты билдов
- Source archive / исходный архив: [ixray-team/xray-vss-archive](https://github.com/ixray-team/xray-vss-archive)

[![Patreon](https://c5.patreon.com/external/logo/become_a_patron_button.png)](https://www.patreon.com/cw/shibisty)

If this project helps you, consider supporting its development on Patreon ❤️
