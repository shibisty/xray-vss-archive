X-Ray 1.0 after build 2947: the last VSS check-ins (2007-02-28 .. 2007-06-28)

[![Patreon](https://c5.patreon.com/external/logo/become_a_patron_button.png)](https://www.patreon.com/cw/shibisty)

Part of the X-Ray renderer museum / часть музея рендеров X-Ray:
[blender-xray](https://github.com/shibisty/blender-xray) — the original X-Ray renderers inside Blender
(оригинальные рендеры X-Ray внутри Blender). Commit messages and tags written with
[claude-commit-changer](https://github.com/shibisty/claude-commit-changer).

## English

Not a build: the 109 check-ins the archive keeps after build 2947, from the day after it to the last check-in of the
whole VSS history on 28 June 2007. No build of these months is in the collection, and none of them touches C++:
the check-ins change only configs (`.ltx`), scripts and XML, plus the project file. The content fits work on the
first patches of the retail game: an in-game patch download, a version label in the menus, save-file checks, a new
save field and save-format version, difficulty-dependent balance and multiplayer menu options.
**Segment:** build-2947 → 2007-06-28, **109 check-ins**: Andy 40, Stohe 30, Dima 21, Mad Max 4, Horn 4, Fangahra 4,
Dk 3, Storm 1, Gray_wolf 1, Aidhz 1. By month: February 7, March 65, April 13, May 18, June 6.
**Engine:** as in build 2947; no engine source changes in this segment.
**Binaries checked:** none; there is no build to check against. The tag marks the last VSS check-in of the archive
(Dima, 2007-06-28). Build 3120 (August 2007) postdates the archive.

### What appeared in this segment

- **Patch download in the game** (Andy, 02-28): the options dialog gets a patch download page,
  `ui_mm_opt_main.script` polls `main_menu:GetPatchProgress()` and `ui_mm_opt.xml` shows a progress bar and a
  cancel button. On 03-22 the main and multiplayer menus show `"ver. " .. GetGSVer()`.
- **Saves** (Andy): a main menu variant for a dead player (`menu_main_single_dead`), a "last save" button and the
  console command `load_last_save` instead of scanning `*.sav` files in the script (03-07), and a check of saved games
  in `ui_load_dialog.script` with a message box for an invalid save (03-22).
- **Save format** (Stohe, Dima): `actor_binder` stores the game difficulty and restores it on load (03-14);
  `se_stalker` gets a `death_droped` field with `script_version` 6, and `current_server_entity_version` in
  `System.ltx` goes from 5 to 6 (03-19..21). `se_zones.script` stops reading and writing anomaly state in
  multiplayer (03-01..07).
- **Balance and content** (Stohe, Andy, Horn): the Bar dialogs are rewritten (`dialogs_bar.xml`, about 4500 lines)
  and the Pripyat tasks reworked (03-15/16); outfit immunities are raised; full Russian credits are added (03-02);
  monster `going_speed` falls from 5.0 to 2.0 in 37 creature configs (04-02); respawn delays grow to an hour;
  `[identity_immunities]` gets hit probabilities per difficulty, 0.20–0.50 (05-29).
- **Items and multiplayer** (Andy, Mad Max): a new device `w_flare.ltx` (class `WP_FLARE`, 05-10); nine check-ins
  tune the binoculars; the main menu gets a multiplayer button, server filter options and ping warnings (06-20).
- **Project and last check-ins**: `xrstalker.vcproj` is converted from Visual Studio 2003 to 2005 (05-18). On 06-11
  Dima adds a third parameter to `add_animation` in all scripts; on 06-20 Andy removes an old HUD layout and a stray
  copy of the system configs. The last two check-ins of the archive (Dima, 06-28 20:15 and 20:18 UTC+3) edit
  `keep_item()` in `death_manager.script`.

## Русский

Это не билд, а 109 чекинов, которые архив хранит после билда 2947: со следующего за ним дня до последнего чекина
всей истории VSS 28 июня 2007 года. Билдов этих месяцев в коллекции нет, и ни один чекин не трогает C++: меняются
только конфиги (`.ltx`), скрипты и XML, плюс файл проекта. По содержанию это похоже на работу над первыми патчами
вышедшей игры: загрузка патча из игры, номер версии в меню, проверка сохранений, новое поле и новая версия формата
сохранений, баланс по уровням сложности и настройки мультиплеерного меню.
**Сегмент:** build-2947 → 2007-06-28, **109 чекинов**: Andy 40, Stohe 30, Dima 21, Mad Max 4, Horn 4, Fangahra 4,
Dk 3, Storm 1, Gray_wolf 1, Aidhz 1. По месяцам: февраль 7, март 65, апрель 13, май 18, июнь 6.
**Движок:** как в билде 2947, исходники движка в этом сегменте не меняются.
**Проверено по бинарникам:** нет, сверять не с чем. Тег стоит на последнем чекине VSS в архиве (Dima, 2007-06-28).
Билд 3120 (август 2007) вышел уже после конца архива.

### Что появилось в этом сегменте

- **Загрузка патча из игры** (Andy, 02-28): в настройках появляется страница загрузки патча,
  `ui_mm_opt_main.script` опрашивает `main_menu:GetPatchProgress()`, а `ui_mm_opt.xml` показывает полосу прогресса и
  кнопку отмены. С 03-22 в главном и мультиплеерном меню выводится `"ver. " .. GetGSVer()`.
- **Сохранения** (Andy): вариант главного меню для погибшего игрока (`menu_main_single_dead`), кнопка «последнее
  сохранение» и консольная команда `load_last_save` вместо перебора файлов `*.sav` в скрипте (03-07), проверка
  сохранений в `ui_load_dialog.script` с сообщением о повреждённом файле (03-22).
- **Формат сохранений** (Stohe, Dima): `actor_binder` записывает уровень сложности и восстанавливает его при загрузке
  (03-14); у `se_stalker` появляется поле `death_droped` с `script_version` 6, а `current_server_entity_version` в
  `System.ltx` растёт с 5 до 6 (03-19..21). `se_zones.script` перестаёт сохранять состояние аномалий в мультиплеере
  (03-01..07).
- **Баланс и контент** (Stohe, Andy, Horn): переписаны диалоги Бара (`dialogs_bar.xml`, около 4500 строк) и задания
  Припяти (03-15/16); подняты иммунитеты костюмов; добавлены полные русские титры (03-02); `going_speed` монстров
  снижен с 5.0 до 2.0 в 37 конфигах (04-02); задержки респавна выросли до часа; в `[identity_immunities]` появились
  вероятности попадания по уровням сложности, 0.20–0.50 (05-29).
- **Предметы и мультиплеер** (Andy, Mad Max): новое устройство `w_flare.ltx` (класс `WP_FLARE`, 05-10); девять
  чекинов настраивают бинокль; в главном меню появляются кнопка мультиплеера, фильтры серверов и предупреждения о
  пинге (06-20).
- **Проект и последние чекины**: `xrstalker.vcproj` переведён с Visual Studio 2003 на 2005 (05-18). 06-11 Dima
  добавляет третий параметр `add_animation` во всех скриптах; 06-20 Andy удаляет старую раскладку HUD и лишнюю копию
  системных конфигов. Два последних чекина архива (Dima, 06-28 20:15 и 20:18 UTC+3) правят `keep_item()` в
  `death_manager.script`.

---

## Links / Ссылки

- [blender-xray](https://github.com/shibisty/blender-xray): X-Ray renderer museum in Blender / музей рендеров X-Ray в Blender
- [claude-commit-changer](https://github.com/shibisty/claude-commit-changer): the tool used to rewrite the commit messages / инструмент, которым переписаны сообщения коммитов
- [museum-notes](https://github.com/shibisty/xray-vss-archive/tree/museum-notes): method, build table, per-build texts / методика, таблица билдов, тексты билдов
- Source archive / исходный архив: [ixray-team/xray-vss-archive](https://github.com/ixray-team/xray-vss-archive)

[![Patreon](https://c5.patreon.com/external/logo/become_a_patron_button.png)](https://www.patreon.com/cw/shibisty)

If this project helps you, consider supporting its development on Patreon ❤️
