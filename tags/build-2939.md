X-Ray 1.0 build 2939 (xrCore 2007-02-19)

[![Patreon](https://c5.patreon.com/external/logo/become_a_patron_button.png)](https://www.patreon.com/cw/shibisty)

Part of the X-Ray renderer museum / часть музея рендеров X-Ray:
[blender-xray](https://github.com/shibisty/blender-xray) — the original X-Ray renderers inside Blender
(оригинальные рендеры X-Ray внутри Blender). Commit messages and tags written with
[claude-commit-changer](https://github.com/shibisty/claude-commit-changer).

## English

Three and a half weeks after build 2945. The number is lower than 2945 although the build is later: the build number
formula counts days only from July, so from January to June it is the day of month plus (year − 1999)·365, and 19 +
8·365 = 2939 against 25 + 2920 = 2945. The segment is release preparation in configs and scripts: Aidhz, Horn and Tgm
rebalance stashes, task rewards and NPC loadouts and give NPCs and monsters named portrait icons, Stohe tunes
monsters, A-Life, tasks and dialogs and moves the string tables into `localization.ltx`, and Horn writes the end
credits. Mad Max and Andy prepare multiplayer with CD-key checks, a patch check and download, GameSpy error boxes and
extra-content packs, while Andy restyles the menus, the talk window and the save and load dialogs.
**Segment:** build-2945 → 2007-02-19 21:18 UTC, **450 check-ins**: Stohe 191, Andy 69, Mad Max 54, Aidhz 39, Tgm 30,
Yuriy 23, Horn 14, Dk 11, Storm 9, Dima 7, Gray_wolf 2, Koan 1.
**Engine:** DirectX 9, `xrCore.dll`, `xrRender_R1.dll`, `xrRender_R2.dll`, `xrSound.dll`, `xrCDB.dll`,
`xrParticles.dll`, `xrNetServer.dll`, `xrLUA.dll`, `xrXMLParser.dll`, `xrSE_Factory.dll`, `xrCPU_Pipe.dll`, `ode.dll`,
`xrGameSpy.dll`, `theora.dll` (Ogg Theora video), the null device `D3D9-Null.dll`, the dedicated server
`Stalker_net.exe` and `xrStatisticConvert.exe`, with the Ogg Vorbis and OpenAL DLLs.
**Binaries checked:** the archive is an Inno Setup installer; its LZMA stream (`zlb\x1a` chunk) was decompressed and
the PE files carved out of it. `xrCore`, `xrSound` and `DXT` were linked on 2007-02-19 at 21:38 UTC, `ODE`,
`xrNetServer` and `xrD3D9-Null` at 21:40, `xrCPU_Pipe` and `xrXMLParser` at 21:48, `xrGame` at 21:54, and two
`XR_3DA.exe` at 22:04 and 22:11. The tag was moved from Andy's 18:03 check-in to his 21:18 check-in, the last one
before the core link; his 22:12 and 22:15 check-ins come after it.

### What appeared in this segment

- **Stashes, task rewards and loadouts** (Aidhz, Horn, Tgm, Stohe): Aidhz and Horn rework the `treasure_manager.ltx`
  stashes level by level (Escape, Garbage, Agroprom, Dark Valley, Bar and Rostok, Radar, Pripyat, X16 and X18) with
  fewer artefacts and medkits, narrower communities and lower weights, and put `wpn_vintorez` into several of them;
  Tgm raises the ammo counts. Aidhz replaces many money rewards in `task_manager.ltx` with artefacts and weapons and
  lengthens the task time limits (Stohe cuts them back to one day on 02-11), retunes artefact immunities and restore
  speeds, the Walther and the unique weapons, re-arms the simulation NPCs and edits the barman, Freedom, Duty and
  ecolog trade lists. Stohe gives `task_manager.script` per-task `prior` and `idle_time` with a saved
  `last_task_time`, pays a reward only while the actor still holds the artefact or item, and lets each stash be given
  only once (a saved `done` flag, spawn gate 90 → 65).
- **Portraits, monsters and NPC configs** (Tgm, Stohe, Dima, Dk, Gray_wolf): Tgm moves NPC portraits from x/y grid
  coordinates to named textures (`ui_npc_u_soldier_bandana_1..4`, `ui_npc_u_actor`, `ui_npc_u_izgoy`,
  `ui_npc_u_zombie_fresh_N`), adds task icons to `ui_iconsTotal.xml`, gives the Sarcophagus Monolith new bios and
  `character_items.xml` supplies, puts `icon = ui_npc_monster_*` into the `M_*.ltx` configs and sets mutant ranks to
  401 and 801 instead of 255. Stohe raises the fire-wound immunity of dogs, pseudodogs and tushkanos, gives monsters
  separate `*_dead` corpse models in 36 files, retunes the offline `going_speed` of stalkers several times (100;7;2 →
  7;2 → 3;2) and of ten mutants, and raises the actor's `max_item_mass` 40 → 50 and `max_walk_weight` 50 → 60; Dima
  adds `stay_after_death_time_interval = 48` to `monsters.ltx`. Dk renames the stalker panic sounds and gives the
  Monolith its own voice folders, and Gray_wolf adds `need_osoznanie_mode` to `m_person.ltx` and
  `idle_particles_dont_stop` to the campfire and heat zones.
- **Scripts and A-Life** (Stohe, Dima, Andy): `dialog_manager.script` fills its phrase table once at game start and
  keys phrases by `phr_id`, and `issue_event` passes the NPC to the scheme callbacks. Stohe reworks `se_smart_terrain`
  (`suitable()`, a "none" exclusive, `smart_terrains_by_name`, a `gulag:update()` call), adds script server classes
  `O_PHYS_S`, `SPC_RS_S`, `C_HLCP_S` and `AI_TRD_S` with `keep_saved_data_anyway()`, sends all news through
  `send_tip`, adds an `autojump` chain through all levels to `level_tasks.script` as a test aid and comments out the
  A-Life debug map spots. Dima makes the game-over effects open the main menu instead of disconnecting and adds
  `aes_final_movie`, and Andy adds `after_credits()`, which disconnects after the final credits.
- **Localization, credits and movies** (Stohe, Horn, Andy): the string-table language is switched back to eng from esp
  and ger, Stohe's 418-file bulk check-in brings Italian string tables, and `font_prefix` arrives with `_west` and
  `_cent` fonts; on 02-14 Stohe moves `[string_table]` and its file list out of `System.ltx` into `localization.ltx`,
  and on 02-15 tries German there for three hours. Horn writes the full GSC staff roll into `ui_credits.xml`, switches
  it to string ids, adds the 648-line `stable_game_credits.xml` and on 02-16 a THQ QA block of about 960 lines; Stohe
  sets `Music\credits` as credits music and moves the video sound tracks to `characters_voice\scenario\video`. Andy
  adds the THQ logo audio, `ui_asus_intro` and 512x288 rectangles for the Theora videos.
- **Multiplayer** (Mad Max, Andy, Stohe, Aidhz): Mad Max adds CD-key error boxes, a `cdkey` console command and
  `ValidateCDKey()` before a server is created, an update check (`check_for_updates`, new-patch dialogs, a version
  column, a "different version" connection error) and patch-download message boxes, for which Andy builds a progress
  panel with a GameSpy logo. Mad Max also adds `extracontent.ltx` with BonusPack1 and BonusPack2 and four
  `stalker_killer_mask` skins, moves the voice messages to `characters_voice\multiplayer`, adds a Default preset (F5)
  to the buy menu and GameSpy and master-server error boxes, hides the PunkBuster filter, drops `fog_net` from the map
  lists and retunes start money, prices and rank unlocks, Aidhz adding weapons to the ranks; Stohe adds 14 map
  description files under `map_desc`.
- **Menus and UI** (Andy, Mad Max): the HUD and multiplayer texts move to the `graffiti19` font, `talk.xml` gets
  `ui_talk_dialogue` frames, and the save and load dialogs are restyled with new textures and a delete button that
  removes the `.sav` and `.dds` files. The main menu creates its dialogs only once, `complex_mode="1"` spreads over
  talk, news, PDA, map, spawn, hint and message-box texts, the scroll bars get new textures, the options menu gets a
  key-binding scroll view and `r2_slight_fade` and `r2_ls_squality` sliders, and Mad Max adds a `kb_crouch_toggle`
  binding.

## Русский

Через три с половиной недели после билда 2945. Номер меньше 2945, хотя билд более поздний: формула номера билда
считает дни только с июля, поэтому с января по июнь это день месяца плюс (год − 1999)·365, и 19 + 8·365 = 2939 против
25 + 2920 = 2945. Сегмент — подготовка к релизу в конфигах и скриптах: Aidhz, Horn и Tgm перебалансируют тайники,
награды за задания и снаряжение NPC и дают NPC и монстрам именованные портреты, Stohe настраивает монстров, A-Life,
задания и диалоги и переносит таблицы строк в `localization.ltx`, а Horn пишет финальные титры. Mad Max и Andy готовят
мультиплеер: проверка CD-ключа, проверка и загрузка патчей, окна ошибок GameSpy и пакеты дополнительного контента, а
Andy переоформляет меню, окно разговора и диалоги сохранения и загрузки.
**Сегмент:** build-2945 → 2007-02-19 21:18 UTC, **450 check-in'ов**: Stohe 191, Andy 69, Mad Max 54, Aidhz 39, Tgm 30,
Yuriy 23, Horn 14, Dk 11, Storm 9, Dima 7, Gray_wolf 2, Koan 1.
**Движок:** DirectX 9, `xrCore.dll`, `xrRender_R1.dll`, `xrRender_R2.dll`, `xrSound.dll`, `xrCDB.dll`,
`xrParticles.dll`, `xrNetServer.dll`, `xrLUA.dll`, `xrXMLParser.dll`, `xrSE_Factory.dll`, `xrCPU_Pipe.dll`, `ode.dll`,
`xrGameSpy.dll`, `theora.dll` (видео Ogg Theora), пустое устройство `D3D9-Null.dll`, выделенный сервер
`Stalker_net.exe` и `xrStatisticConvert.exe`, DLL Ogg Vorbis и OpenAL.
**Сверено с бинарниками:** архив — установщик Inno Setup; его поток LZMA (блок `zlb\x1a`) распакован, и из него
вырезаны PE-файлы. `xrCore`, `xrSound` и `DXT` слинкованы 2007-02-19 в 21:38 UTC, `ODE`, `xrNetServer` и `xrD3D9-Null`
— в 21:40, `xrCPU_Pipe` и `xrXMLParser` — в 21:48, `xrGame` — в 21:54, и два `XR_3DA.exe` — в 22:04 и 22:11. Тег
перенесён с check-in'а Andy в 18:03 на его check-in в 21:18 — последний до линковки ядра; его check-in'ы в 22:12 и
22:15 идут уже после неё.

### Что появилось в этом сегменте

- **Тайники, награды и снаряжение** (Aidhz, Horn, Tgm, Stohe): Aidhz и Horn переделывают тайники
  `treasure_manager.ltx` уровень за уровнем (Кордон, Свалка, Агропром, Тёмная долина, Бар и Росток, Радар, Припять,
  X16 и X18): меньше артефактов и аптечек, уже списки группировок, ниже веса, а `wpn_vintorez` попадает в несколько
  тайников; Tgm увеличивает количество патронов. Aidhz заменяет многие денежные награды в `task_manager.ltx`
  артефактами и оружием и удлиняет сроки заданий (02-11 Stohe сокращает их обратно до одних суток), перенастраивает
  иммунитеты и скорости восстановления артефактов, Walther и уникальное оружие, перевооружает NPC симуляции и правит
  торговые списки бармена, «Свободы», «Долга» и учёных. Stohe дал `task_manager.script` поля `prior` и `idle_time` для
  каждого задания с сохраняемым `last_task_time`, выдаёт награду, только пока актёр ещё держит артефакт или предмет, и
  каждый тайник выдаётся только один раз (сохраняемый флаг `done`, порог появления 90 → 65).
- **Портреты, монстры и конфиги NPC** (Tgm, Stohe, Dima, Dk, Gray_wolf): Tgm переводит портреты NPC с координат x/y в
  сетке на именованные текстуры (`ui_npc_u_soldier_bandana_1..4`, `ui_npc_u_actor`, `ui_npc_u_izgoy`,
  `ui_npc_u_zombie_fresh_N`), добавляет иконки заданий в `ui_iconsTotal.xml`, даёт Монолиту в Саркофаге новые
  биографии и снаряжение из `character_items.xml`, прописывает `icon = ui_npc_monster_*` в конфиги `M_*.ltx` и ставит
  мутантам ранги 401 и 801 вместо 255. Stohe поднимает иммунитет к пулевым ранениям у собак, псевдособак и тушканов,
  даёт монстрам отдельные модели трупов `*_dead` в 36 файлах, несколько раз перенастраивает офлайновую `going_speed`
  сталкеров (100;7;2 → 7;2 → 3;2) и десяти мутантов и поднимает у актёра `max_item_mass` 40 → 50 и `max_walk_weight`
  50 → 60; Dima добавил в `monsters.ltx` `stay_after_death_time_interval = 48`. Dk переименовывает звуки паники
  сталкеров и даёт Монолиту собственные папки голосов, а Gray_wolf добавил `need_osoznanie_mode` в `m_person.ltx` и
  `idle_particles_dont_stop` в зоны костров и жарок.
- **Скрипты и A-Life** (Stohe, Dima, Andy): `dialog_manager.script` заполняет таблицу фраз один раз при старте игры и
  хранит фразы по `phr_id`, а `issue_event` передаёт NPC в callback'и схем. Stohe переделывает `se_smart_terrain`
  (`suitable()`, исключительность «none», `smart_terrains_by_name`, вызов `gulag:update()`), добавляет скриптовые
  серверные классы `O_PHYS_S`, `SPC_RS_S`, `C_HLCP_S` и `AI_TRD_S` с `keep_saved_data_anyway()`, пускает все новости
  через `send_tip`, добавляет в `level_tasks.script` цепочку `autojump` по всем уровням как средство тестирования и
  комментирует отладочные метки A-Life на карте. Dima заставил эффекты конца игры открывать главное меню вместо
  отключения и добавил `aes_final_movie`, а Andy — `after_credits()`, который отключается после финальных титров.
- **Локализация, титры и ролики** (Stohe, Horn, Andy): язык таблицы строк возвращается на eng с esp и ger, массовый
  check-in Stohe на 418 файлов приносит итальянские таблицы строк, появляется `font_prefix` со шрифтами `_west` и
  `_cent`; 02-14 Stohe выносит `[string_table]` и список её файлов из `System.ltx` в `localization.ltx`, а 02-15 на
  три часа пробует там немецкий. Horn пишет в `ui_credits.xml` полный список сотрудников GSC, переводит его на
  строковые id, добавляет `stable_game_credits.xml` на 648 строк, а 02-16 — блок THQ QA примерно на 960 строк; Stohe
  ставит музыкой титров `Music\credits` и переносит звуковые дорожки роликов в `characters_voice\scenario\video`. Andy
  добавил звук логотипа THQ, `ui_asus_intro` и прямоугольники 512x288 для видео Theora.
- **Мультиплеер** (Mad Max, Andy, Stohe, Aidhz): Mad Max добавил окна ошибок CD-ключа, консольную команду `cdkey` и
  вызов `ValidateCDKey()` перед созданием сервера, проверку обновлений (`check_for_updates`, диалоги о новом патче,
  колонку версии, ошибку подключения «different version») и окна сообщений о загрузке патча, для которой Andy строит
  панель прогресса с логотипом GameSpy. Mad Max также добавил `extracontent.ltx` с BonusPack1 и BonusPack2 и четырьмя
  скинами `stalker_killer_mask`, перенёс голосовые сообщения в `characters_voice\multiplayer`, добавил в меню покупки
  пресет Default (F5) и окна ошибок GameSpy и мастер-сервера, скрыл фильтр PunkBuster, убрал `fog_net` из списков карт
  и перенастраивает стартовые деньги, цены и открытие предметов по рангам, причём Aidhz добавляет оружие в ранги;
  Stohe добавил 14 файлов описаний карт в `map_desc`.
- **Меню и интерфейс** (Andy, Mad Max): тексты HUD и мультиплеера переходят на шрифт `graffiti19`, `talk.xml` получает
  рамки `ui_talk_dialogue`, а диалоги сохранения и загрузки переоформлены новыми текстурами и получили кнопку
  удаления, стирающую файлы `.sav` и `.dds`. Главное меню создаёт свои диалоги только один раз, `complex_mode="1"`
  распространяется на тексты разговора, новостей, КПК, карты, спавна, подсказок и окон сообщений, полосы прокрутки
  получают новые текстуры, меню настроек — прокручиваемый список клавиш и ползунки `r2_slight_fade` и
  `r2_ls_squality`, а Mad Max добавил привязку `kb_crouch_toggle`.

---

## Links / Ссылки

- [blender-xray](https://github.com/shibisty/blender-xray): X-Ray renderer museum in Blender / музей рендеров X-Ray в Blender
- [claude-commit-changer](https://github.com/shibisty/claude-commit-changer): the tool used to rewrite the commit messages / инструмент, которым переписаны сообщения коммитов
- [museum-notes](https://github.com/shibisty/xray-vss-archive/tree/museum-notes): method, build table, per-build texts / методика, таблица билдов, тексты билдов
- Source archive / исходный архив: [ixray-team/xray-vss-archive](https://github.com/ixray-team/xray-vss-archive)

[![Patreon](https://c5.patreon.com/external/logo/become_a_patron_button.png)](https://www.patreon.com/cw/shibisty)

If this project helps you, consider supporting its development on Patreon ❤️
