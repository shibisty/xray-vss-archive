X-Ray 1.0 patch 1.0001 (content as of 2007-03-22)

[![Patreon](https://c5.patreon.com/external/logo/become_a_patron_button.png)](https://www.patreon.com/cw/shibisty)

Part of the X-Ray renderer museum / часть музея рендеров X-Ray:
[blender-xray](https://github.com/shibisty/blender-xray) — the original X-Ray renderers inside Blender
(оригинальные рендеры X-Ray внутри Blender). Commit messages and tags written with
[claude-commit-changer](https://github.com/shibisty/claude-commit-changer).

## English

The first patch of the retail game, 1.0001. It is not a build of the collection but a patch installer
(`stkww10001.exe`, Inno Setup 5.1.10): `gamedata.dbb` with configs and scripts, binary diffs (`*.bdd`, applied by
`patchtool.dll`) for `XR_3DA.exe`, the dedicated server and 14 engine DLLs, and a list of fixed bugs (27 and more), most of them
multiplayer crashes, friendly fire and buy-menu errors, plus inverted look, the `*` time speed-up in single player and
Kruglov's door. The segment covers the 72 check-ins after build 2947 that went into the patch: work on saves and the
main menu, an in-game patch download, a new save format version, rewritten Bar dialogs and balance. None of them
changes C++, so the engine fixes of the patch are not in this archive.
**Segment:** build-2947 → 2007-03-22 19:26 UTC, **72 check-ins**: Andy 22, Stohe 21, Dima 14, Mad Max 4, Horn 4,
Fangahra 3, Dk 2, Storm 1, Aidhz 1. By month: February 7, March 65.
**Engine:** as in build 2947, patched by binary diffs whose sources are not in the archive.
**Binaries checked:** the installer, unpacked without running it. The file entries date the patch files to 20–24 March
2007, the DLL diffs to 23 March 01:53 UTC. `gamedata.dbb` stores configs and scripts uncompressed; a byte-exact search
of every version of the files changed after build 2947 finds them up to Andy's check-in of 22 March 19:26 UTC
(`message_box.xml`, `ui_load_dialog.script`; the 15:59 version of `message_box.xml` is not there), while the changes
of 2 and 5 April (monster speed, respawn delays, grass swing) and everything after 7 April are in their earlier
versions. The tag is that 19:26 check-in. Two files are newer than the tag: `se_zones.script` and `xr_logic.script`
are in the patch in the versions Stohe checked in on 7 April (`_G.alife` checks for multiplayer, sound groups of
`kamp` sections), so these fixes were apparently made for the patch and checked into VSS later.

### What appeared in this segment

- **Patch download in the game** (Andy, 02-28): the options dialog gets a patch download page,
  `ui_mm_opt_main.script` polls `main_menu:GetPatchProgress()` and `ui_mm_opt.xml` shows a progress bar and a
  cancel button. On 03-22 the main and multiplayer menus show `"ver. " .. GetGSVer()`.
- **Saves** (Andy): a main menu variant for a dead player (`menu_main_single_dead`), a "last save" button and the
  console command `load_last_save` instead of scanning `*.sav` files in the script (03-07), and a check of saved games
  in `ui_load_dialog.script` with a message box for an invalid save (03-22).
- **Save format** (Stohe, Dima): `actor_binder` stores the game difficulty and restores it on load (03-14);
  `se_stalker` gets a `death_droped` field with `script_version` 6, and `current_server_entity_version` in
  `System.ltx` goes from 5 to 6 (03-19..21); the patch notes warn that saves of earlier versions will not work. `se_zones.script`
  stops reading and writing anomaly state in multiplayer (03-01..07).
- **Content** (Stohe, Andy, Horn, Fangahra): the Bar dialogs are rewritten (`dialogs_bar.xml`, about 4500 lines) and
  the tasks of the Radar, Yantar, Army Warehouses and Cordon reworked (03-15..20); outfit immunities are raised; full Russian
  credits are added (03-02); multiplayer ranks, outfits, weapons and key bindings are tuned (03-13/14).

## Русский

Первый патч розничной игры, 1.0001. Это не билд из коллекции, а установщик патча (`stkww10001.exe`, Inno Setup
5.1.10): `gamedata.dbb` с конфигами и скриптами, бинарные диффы (`*.bdd`, их применяет `patchtool.dll`) для
`XR_3DA.exe`, выделенного сервера и 14 DLL движка и список исправленных багов (27 и больше) — в основном вылеты
мультиплеера, огонь по своим и ошибки меню покупки, а также инвертированный обзор, ускорение времени клавишей `*` в
одиночной игре и дверь Круглова. Сегмент — 72 чекина после билда 2947, вошедшие в патч: сохранения и главное меню,
загрузка патча из игры, новая версия формата сохранений, переписанные диалоги Бара и баланс. Ни один не меняет C++,
так что исправлений движка из патча в архиве нет.
**Сегмент:** build-2947 → 2007-03-22 19:26 UTC, **72 чекина**: Andy 22, Stohe 21, Dima 14, Mad Max 4, Horn 4,
Fangahra 3, Dk 2, Storm 1, Aidhz 1. По месяцам: февраль 7, март 65.
**Движок:** как в билде 2947, с бинарными диффами, исходников которых в архиве нет.
**Проверено по бинарникам:** установщик, распакованный без запуска. По записям файлов файлы патча датированы
20–24 марта 2007 года, диффы DLL — 23 марта 01:53 UTC. `gamedata.dbb` хранит конфиги и скрипты без сжатия;
побайтовый поиск всех версий файлов, изменённых после билда 2947, находит их вплоть до чекина Andy 22 марта 19:26 UTC
(`message_box.xml`, `ui_load_dialog.script`; версии `message_box.xml` от 15:59 там нет), а правки 2 и 5 апреля
(скорость монстров, задержки респавна, качание травы) и всё после 7 апреля лежат в прежних версиях. Тег стоит на этом
чекине 19:26. Два файла новее тега: `se_zones.script` и `xr_logic.script` лежат в патче в версиях, которые Stohe
зачекинил 7 апреля (проверки `_G.alife` для мультиплеера, звуковые группы секций `kamp`), — видимо, эти исправления
делались для патча, а в VSS попали позже.

### Что появилось в этом сегменте

- **Загрузка патча из игры** (Andy, 02-28): в настройках появляется страница загрузки патча,
  `ui_mm_opt_main.script` опрашивает `main_menu:GetPatchProgress()`, а `ui_mm_opt.xml` показывает полосу прогресса и
  кнопку отмены. С 03-22 в главном и мультиплеерном меню выводится `"ver. " .. GetGSVer()`.
- **Сохранения** (Andy): вариант главного меню для погибшего игрока (`menu_main_single_dead`), кнопка «последнее
  сохранение» и консольная команда `load_last_save` вместо перебора файлов `*.sav` в скрипте (03-07), проверка
  сохранений в `ui_load_dialog.script` с сообщением о повреждённом файле (03-22).
- **Формат сохранений** (Stohe, Dima): `actor_binder` записывает уровень сложности и восстанавливает его при загрузке
  (03-14); у `se_stalker` появляется поле `death_droped` с `script_version` 6, а `current_server_entity_version` в
  `System.ltx` растёт с 5 до 6 (03-19..21); в описании патча сказано, что сохранения прежних версий работать не будут. `se_zones.script`
  перестаёт сохранять состояние аномалий в мультиплеере (03-01..07).
- **Контент** (Stohe, Andy, Horn, Fangahra): переписаны диалоги Бара (`dialogs_bar.xml`, около 4500 строк) и задания
  Радара, Янтаря, Армейских складов и Кордона (03-15..20); подняты иммунитеты костюмов; добавлены полные русские титры (03-02);
  настроены ранги, костюмы, оружие и раскладка клавиш мультиплеера (03-13/14).

---

## Links / Ссылки

- [blender-xray](https://github.com/shibisty/blender-xray): X-Ray renderer museum in Blender / музей рендеров X-Ray в Blender
- [claude-commit-changer](https://github.com/shibisty/claude-commit-changer): the tool used to rewrite the commit messages / инструмент, которым переписаны сообщения коммитов
- [museum-notes](https://github.com/shibisty/xray-vss-archive/tree/museum-notes): method, build table, per-build texts / методика, таблица билдов, тексты билдов
- Source archive / исходный архив: [ixray-team/xray-vss-archive](https://github.com/ixray-team/xray-vss-archive)

[![Patreon](https://c5.patreon.com/external/logo/become_a_patron_button.png)](https://www.patreon.com/cw/shibisty)

If this project helps you, consider supporting its development on Patreon ❤️
