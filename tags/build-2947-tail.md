X-Ray 1.0 after patch 1.0001: the last VSS check-ins (2007-04-02 .. 2007-06-28)

[![Patreon](https://c5.patreon.com/external/logo/become_a_patron_button.png)](https://www.patreon.com/cw/shibisty)

Part of the X-Ray renderer museum / часть музея рендеров X-Ray:
[blender-xray](https://github.com/shibisty/blender-xray) — the original X-Ray renderers inside Blender
(оригинальные рендеры X-Ray внутри Blender). Commit messages and tags written with
[claude-commit-changer](https://github.com/shibisty/claude-commit-changer).

## English

Not a build: the 37 check-ins the archive keeps after the content of patch 1.0001, from 2 April to the last check-in
of the whole VSS history on 28 June 2007. No build of these months is in the collection, and none of the check-ins
touches C++: they change only configs (`.ltx`), scripts and XML, plus the project file. The content looks like work
on the next patches: monster speed and respawn balance, a cleanup of weapon and item configs, a new flare device, hit
probabilities per difficulty and multiplayer menu options.
**Segment:** build-2947-patch1 → 2007-06-28, **37 check-ins**: Andy 18, Stohe 9, Dima 7, Gray_wolf 1, Fangahra 1,
Dk 1. By month: April 13, May 18, June 6.
**Engine:** as in build 2947; no engine source changes in this segment.
**Binaries checked:** none; there is no build to check against. The tag marks the last VSS check-in of the archive
(Dima, 2007-06-28). Two check-ins of 7 April (`se_zones.script`, `xr_logic.script`) are already in patch 1.0001 in
these versions. Patch 1.0003 (8 May 2007) carries only compressed diffs and cannot be compared; patch 1.0004
(xrCore of 15 August 2007) was built after the last check-in and holds the versions of this segment up to 20 June.
Build 3120 (August 2007) postdates the archive.

### What appeared in this segment

- **Balance** (Stohe, Gray_wolf, 04-02..05): monster `going_speed` falls from 5.0 to 2.0 in the creature configs,
  respawn delays (`idle_spawn_preset`) grow to an hour, the grass swing in `[details]` of `System.ltx` is retuned and
  a malformed price in `trade_freedom.ltx` is fixed.
- **Fixes of 7 April** (Stohe): `se_zones.script` checks `_G.alife` and `_G.IsGameTypeSingle`, and `kamp` sections
  take their sound group from `center_point` in `xr_logic.script`; both are in patch 1.0001 already.
- **Configs** (Stohe, Andy, Fangahra, Dima, 04-13..24): `r1_dlights` on in `rspec_minimum.ltx`, a changed spawn
  condition for the Yantar guide, a smaller font in the new-patch message box and a bulk cleanup of weapon and item
  configs (04-24).
- **Items** (Andy, Dk, 05-07..13): nine check-ins tune the binoculars' HUD position and zoom offset (05-10); a new
  device `w_flare.ltx` (class `WP_FLARE`); the RG-6 duplet sound name is fixed; Barman and Duty traders check
  after-quest supplies first.
- **Project and identity** (Dima, 05-18..29): `xrstalker.vcproj` is converted from Visual Studio 2003 to 2005, and
  `[identity_immunities]` in `defines.ltx` gets hit probabilities per difficulty, 0.20–0.50.
- **Last check-ins**: on 06-11 Dima adds a third parameter to `add_animation` in all scripts; on 06-20 Andy removes an
  old HUD layout and a stray copy of the system configs and adds a multiplayer button, server filters and ping
  warnings to the main menu. The last two check-ins of the archive (Dima, 06-28 17:15 and 17:18 UTC) edit
  `keep_item()` in `death_manager.script`.

## Русский

Это не билд, а 37 чекинов, которые архив хранит после контента патча 1.0001: со 2 апреля до последнего чекина всей
истории VSS 28 июня 2007 года. Билдов этих месяцев в коллекции нет, и ни один чекин не трогает C++: меняются только
конфиги (`.ltx`), скрипты и XML, плюс файл проекта. По содержанию это похоже на работу над следующими патчами: баланс
скорости монстров и респавна, чистка конфигов оружия и предметов, новое устройство-фальшфейер, вероятности попадания
по уровням сложности и настройки мультиплеерного меню.
**Сегмент:** build-2947-patch1 → 2007-06-28, **37 чекинов**: Andy 18, Stohe 9, Dima 7, Gray_wolf 1, Fangahra 1,
Dk 1. По месяцам: апрель 13, май 18, июнь 6.
**Движок:** как в билде 2947, исходники движка в этом сегменте не меняются.
**Проверено по бинарникам:** нет, сверять не с чем. Тег стоит на последнем чекине VSS в архиве (Dima, 2007-06-28).
Два чекина 7 апреля (`se_zones.script`, `xr_logic.script`) в этих версиях уже есть в патче 1.0001. Патч 1.0003
(8 мая 2007) несёт только сжатые диффы и сверить его нельзя; патч 1.0004 (xrCore от 15 августа 2007) собран после
последнего чекина и содержит версии этого сегмента вплоть до 20 июня. Билд 3120 (август 2007) вышел уже после конца
архива.

### Что появилось в этом сегменте

- **Баланс** (Stohe, Gray_wolf, 04-02..05): `going_speed` монстров снижен с 5.0 до 2.0, задержки респавна
  (`idle_spawn_preset`) выросли до часа, перенастроено качание травы в `[details]` файла `System.ltx`, исправлена
  испорченная цена в `trade_freedom.ltx`.
- **Исправления 7 апреля** (Stohe): `se_zones.script` проверяет `_G.alife` и `_G.IsGameTypeSingle`, а секции `kamp`
  в `xr_logic.script` берут звуковую группу из `center_point`; оба уже есть в патче 1.0001.
- **Конфиги** (Stohe, Andy, Fangahra, Dima, 04-13..24): включены `r1_dlights` в `rspec_minimum.ltx`, изменено условие
  появления проводника на Янтаре, уменьшен шрифт в окне о новом патче, большая чистка конфигов оружия и предметов
  (04-24).
- **Предметы** (Andy, Dk, 05-07..13): девять чекинов настраивают положение бинокля в HUD и смещение при зуме (05-10);
  новое устройство `w_flare.ltx` (класс `WP_FLARE`); исправлено имя звука дуплета РГ-6; торговцы Бармен и Долг сначала
  проверяют поставки после квестов.
- **Проект и иммунитеты** (Dima, 05-18..29): `xrstalker.vcproj` переведён с Visual Studio 2003 на 2005, в
  `[identity_immunities]` файла `defines.ltx` появились вероятности попадания по уровням сложности, 0.20–0.50.
- **Последние чекины**: 06-11 Dima добавляет третий параметр `add_animation` во всех скриптах; 06-20 Andy удаляет
  старую раскладку HUD и лишнюю копию системных конфигов и добавляет в главное меню кнопку мультиплеера, фильтры
  серверов и предупреждения о пинге. Два последних чекина архива (Dima, 06-28 17:15 и 17:18 UTC) правят `keep_item()`
  в `death_manager.script`.

---

## Links / Ссылки

- [blender-xray](https://github.com/shibisty/blender-xray): X-Ray renderer museum in Blender / музей рендеров X-Ray в Blender
- [claude-commit-changer](https://github.com/shibisty/claude-commit-changer): the tool used to rewrite the commit messages / инструмент, которым переписаны сообщения коммитов
- [museum-notes](https://github.com/shibisty/xray-vss-archive/tree/museum-notes): method, build table, per-build texts / методика, таблица билдов, тексты билдов
- Source archive / исходный архив: [ixray-team/xray-vss-archive](https://github.com/ixray-team/xray-vss-archive)

[![Patreon](https://c5.patreon.com/external/logo/become_a_patron_button.png)](https://www.patreon.com/cw/shibisty)

If this project helps you, consider supporting its development on Patreon ❤️
