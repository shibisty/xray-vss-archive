# Bugs of the retail 1.0000 / Баги розничной 1.0000

The 109 check-ins after build 2947 (72 in patch 1.0001, 37 later) are fixes in scripts, configs and texts: the engine C++ did not change after build 2939. Each was read from its diff; for bug fixes the commit that brought the bug in was found with `git blame` of the changed lines (`tools/release_bugs.py`, raw data in `release_bugs_raw.json`) and checked by hand. / 109 чекинов после 2947 — правки скриптов, конфигов и текстов; для каждого бага найден коммит, который его внёс.

| Kind / Вид | Groups / Групп | Check-ins / Чекинов |
|---|---:|---:|
| bug fixes / исправления багов | 30 | 47 |
| balance / баланс | 7 | 9 |
| texts / тексты | 1 | 1 |
| multiplayer / мультиплеер | 7 | 7 |
| content / контент | 6 | 17 |
| other / прочее | 18 | 28 |

Of the 30 bug fixes, 28 fix bugs present in 1.0000. / Из 30 исправлений 28 относятся к багам, которые были в 1.0000.

## Where the bugs came from / Откуда баги

Build in which the buggy code first shipped / Билд, в котором ошибочный код вышел впервые: 2945 — 10, 2571 — 6, 2939 — 2, 2947 — 2, ? — 2, 2307 — 2, 2588 — 2, 2559 — 1, 2212 — 1.

Lifetime until the fix / Сколько жил баг до исправления: median 156 days, from 20 to 846 / медиана 156 дн.

Authors of the origin commits / Авторы коммитов-источников: Stohe — 12, Andy — 5, Mad Max — 3, Fangahra — 2, Krondor — 1, Sidorovych — 1, Koan — 1, Horn — 1, Aidhz — 1, Gray_wolf — 1.

## Bug fixes / Исправления багов

### Garbage bandit sniper job without out-restrictor / Работа снайпера-бандита на Свалке без ограничителя

**Fixed / Исправлено:** 2007-02-28 (patch 1.0001), `0e212fe708`  
**Came in / Появилось:** 2005-11-23 in build 2571, `d47b353ac1` (Krondor)

The gar_psevdowounded_2 job in gulag_garbage.script (the bandit sniper gar_sniper_bandit) had an empty out_rest, so nothing kept the sniper inside his position. The fix sets out_rest = gar_sniper_in_restrictor.

У работы gar_psevdowounded_2 в gulag_garbage.script (снайпер-бандит gar_sniper_bandit) out_rest был пустым, и ничто не удерживало снайпера на позиции. Исправление задаёт out_rest = gar_sniper_in_restrictor.

*The job was written with in_rest = "", out_rest = "" in the Escape/Garbage/X18 gulag rework of 2005.* / *Работа была описана с in_rest = "", out_rest = "" при переделке гулагов Кордона, Свалки и X18 в 2005 году.*

### Duty camp jobs on Military Warehouses had no sound group / Лагерные работы Долга на Армейских складах без звуковой группы

**Fixed / Исправлено:** 2007-03-01 (patch 1.0001), `18349ca6f3`  
**Came in / Появилось:** 2005-12-06 in build 2571, `66ab8f4aac`, `25cff6130f` (Sidorovych)

The camp and kamp jobs in gulag_mil_dolg.ltx had no soundgroup line, so the Duty stalkers at the base did not share one camp conversation. The fix adds soundgroup = mil_dolg_kamp to 13 job sections.

В лагерных работах gulag_mil_dolg.ltx не было строки soundgroup, поэтому сталкеры Долга на базе не объединялись в общий лагерный разговор. Исправление добавляет soundgroup = mil_dolg_kamp в 13 секций работ.

*Missing from the start: the job sections were written without soundgroup when the Duty military gulag was split out and reworked in December 2005.* / *Строки не было с самого начала: секции работ написаны без soundgroup при выделении и переделке гулага Долга в декабре 2005 года.*

### Russian game credits were empty / Пустые титры в русской версии

**Fixed / Исправлено:** 2007-03-02 (patch 1.0001), `b5ba1b03c5`, `94969ac5e9`, `2dda61b3ed`, `802ab5d7cb`  
**Came in / Появилось:** 2007-01-30 in build 2939, `e153b794c5` (Stohe)

In 1.0000 text/rus/stable_game_credits.xml was an empty string table, while ui_credits.xml uses hundreds of st_* ids, so the Russian credits had no texts (the English table was full). The fix adds the Russian strings; three follow-ups correct a name, the Merregnon line and the QA department string.

В 1.0000 text/rus/stable_game_credits.xml был пустой таблицей строк, а ui_credits.xml использует сотни идентификаторов st_*, так что в русских титрах не было текстов (английская таблица была заполнена). Исправление добавляет русские строки; три следующие правки исправляют имя, строку Merregnon и строку отдела тестирования.

*The stable_game_credits tables were created empty in build 2939 and the Russian one was never filled before release.* / *Таблицы stable_game_credits были созданы пустыми в сборке 2939, и русская так и не была заполнена до релиза.*

### Save button in the no-game main menu / Кнопка «Сохранить» в главном меню без игры

**Fixed / Исправлено:** 2007-03-06 (patch 1.0001), `701b00d4d2`, `3425e2f87c`  
**Came in / Появилось:** 2007-02-14 in build 2939, `7050d19abf` (Andy)

In 1.0000 the menu_main layout in ui_mm_main.xml (main menu shown before a game is loaded) had a btn_save button although there is nothing to save. The fix removes it; a New Game button briefly added to the in-game menu in the same rework was disabled again by 3425e2f87c.

В 1.0000 раскладка menu_main в ui_mm_main.xml (главное меню до загрузки игры) содержала кнопку btn_save, хотя сохранять ещё нечего. Исправление убирает её; кнопку «Новая игра», ненадолго добавленную в игровое меню в той же переделке, отключает 3425e2f87c.

*The savegame-delete rework in build 2939 added btn_save to menu_main as well as to the in-game menu.* / *Переделка удаления сохранений в сборке 2939 добавила btn_save не только в игровое меню, но и в menu_main.*

### Anomaly zone state packets in multiplayer / Пакеты состояния аномалий в мультиплеере

**Fixed / Исправлено:** 2007-03-07 (patch 1.0001), `35abf5fa50`, `8663e85038`, `0f6ffd2203`, `fd9c138da5`, `a023b29d71`, `2b1ef9cb1b`, `c906b334b7`, `5a879e3985`  
**Came in / Появилось:** 2006-04-12 in build 2559, `d62117b56a` (Stohe)

se_zone_anom and se_zone_visual in se_zones.script always wrote and read an extra last_spawn_time block in STATE_Write/STATE_Read, also outside single player. The fix adds is_single_player_game() (alife present, or IsGameTypeSingle missing or true) and skips the block otherwise; the intermediate check-ins add and remove debug output and fix an inverted nil test.

se_zone_anom и se_zone_visual в se_zones.script всегда писали и читали в STATE_Write/STATE_Read лишний блок last_spawn_time, в том числе вне одиночной игры. Исправление добавляет is_single_player_game() (есть alife либо IsGameTypeSingle отсутствует или возвращает true) и иначе пропускает блок; промежуточные правки добавляют и убирают отладочный вывод и исправляют перевёрнутую проверку на nil.

*The artefact-respawn timer for anomalies was added with unconditional STATE_Write/STATE_Read serialisation that did not account for multiplayer.* / *Таймер возрождения артефактов в аномалиях был добавлен с безусловной сериализацией в STATE_Write/STATE_Read, без учёта мультиплеера.*

### PDA hunt server option corrupted the command line / Опция «охота за ПДА» портила командную строку сервера

**Fixed / Исправлено:** 2007-03-12 (patch 1.0001), `9fb4e2acf8`  
**Came in / Появилось:** 2006-11-21 in build 2945, `851745ea69` (Andy)

In mp_main:GatherServerData (ui_mp_main.script) the PDA-hunt option appended "/pdahunt=1" .. tmp, where tmp still held the anomaly-time text, producing values like /pdahunt=13. The fix drops the stray tmp.

В mp_main:GatherServerData (ui_mp_main.script) опция охоты за ПДА добавляла "/pdahunt=1" .. tmp, где в tmp ещё лежал текст времени аномалий, и получалось, например, /pdahunt=13. Исправление убирает лишний tmp.

*The line was copied with the trailing .. tmp of the neighbouring options when the multiplayer menu was split into tab files.* / *Строка была скопирована вместе с хвостом .. tmp от соседних опций при разделении меню мультиплеера на вкладки.*

### Duplicate class key in mp_players_rukzak / Двойной ключ class в mp_players_rukzak

**Fixed / Исправлено:** 2007-03-13 (patch 1.0001), `571006149e`  
**Came in / Появилось:** 2005-11-11 in build 2571, `79e13436cb` (Mad Max)

The multiplayer backpack section mp_players_rukzak in items_mp.ltx had two class lines, D_SIMDET and MP_PLBAG. The fix removes the stray class = D_SIMDET.

Секция рюкзака мультиплеера mp_players_rukzak в items_mp.ltx содержала две строки class: D_SIMDET и MP_PLBAG. Исправление удаляет лишнюю class = D_SIMDET.

*The section was created with both class lines when the players' bag object was added for deathmatch.* / *Секция была создана сразу с двумя строками class при добавлении объекта рюкзака игрока в deathmatch.*

### Missing and broken English strings / Отсутствующие и испорченные английские строки

**Fixed / Исправлено:** 2007-03-14 (patch 1.0001), `cb8795bc7d`  
**Came in / Появилось:** 2007-02-22 in build 2947, `5f5f2cc87b`, `4c196c8796`, `f73d87b2f8` (Stohe)

In the English text tables the Escape case name id was item_?ase_esc_name (a broken character instead of "c"), so quest_items.ltx's item_case_esc_name had no text, and the body-search prompts dead_character_use and dead_character_use_or_drag were absent. The fix restores these ids and also corrects typos, "?" placeholders, pda/PDA id case and several multiplayer labels.

В английских таблицах идентификатор названия кейса с Кордона был item_?ase_esc_name (испорченный символ вместо «c»), поэтому item_case_esc_name из quest_items.ltx оставался без текста, а подсказок обыска тела dead_character_use и dead_character_use_or_drag не было вовсе. Исправление восстанавливает эти строки, а также правит опечатки, символы «?», регистр pda/PDA в идентификаторах и ряд подписей мультиплеера.

*A bulk string-table update days before release mangled the Cyrillic "С" in the case id to "?" and removed the body-search strings from the English level_tips and tips tables.* / *Массовое обновление строковых таблиц за несколько дней до релиза превратило кириллическую «С» в идентификаторе кейса в «?» и удалило строки обыска тела из английских таблиц level_tips и tips.*

### Quick save and quick load missing from key bindings / Быстрое сохранение и загрузка отсутствовали в настройке клавиш

**Fixed / Исправлено:** 2007-03-14 (patch 1.0001), `ad7701f628`  
**Came in / Появилось:** ? in build ?, 

The common group in ui_keybinding.xml had no quick_save and quick_load commands, so they could not be rebound in the controls options. The fix adds both entries.

В общей группе ui_keybinding.xml не было команд quick_save и quick_load, поэтому их нельзя было переназначить в настройках управления. Исправление добавляет обе записи.

*Missing: the commands were never listed in ui_keybinding.xml; no single commit that should have added them is identifiable.* / *Отсутствие: команды никогда не были перечислены в ui_keybinding.xml; конкретный коммит, который должен был их добавить, установить нельзя.*

### Trailing commas in ammo_class lists / Лишние запятые в списках ammo_class

**Fixed / Исправлено:** 2007-03-14 (patch 1.0001), `a4da9c6fa0`  
**Came in / Появилось:** 2005-09-06 in build 2307, `299666456b`, `86b81983d1` (Mad Max)

The ammo_class lists of the multiplayer shotgun in weapons_mp.ltx and of the RG-6 in w_rg6.ltx ended with a comma, giving an extra empty ammo entry. The fix removes the trailing commas.

Списки ammo_class дробовика мультиплеера в weapons_mp.ltx и РГ-6 в w_rg6.ltx заканчивались запятой, что давало лишний пустой тип патронов. Исправление убирает запятые.

*The commas came in when the RG-6 ammo list was reordered for deathmatch (2005) and when the MP shotgun ammo_class was tidied (2006).* / *Запятые появились при перестановке патронов РГ-6 для deathmatch (2005) и при правке ammo_class дробовика мультиплеера (2006).*

### Bar dialogs: Voronin RG-6 branch, barman outfit, empty phrase / Диалоги Бара: ветка РГ-6 у Воронина, костюм от бармена, пустая фраза

**Fixed / Исправлено:** 2007-03-15 (patch 1.0001), `86a5ad5b35`  
**Came in / Появилось:** 2006-03-02 in build 2571, `2dfeb4da9e`, `a930e3bb73`, `f32f663ff1` (Koan, Fangahra)

In dialogs_bar.xml Voronin's bar_dolg_leader_start offered the RG-6 hand-over on the mil_svoboda_rg6_gain info alone and hid the default branch, even if the gun was no longer carried; the barman's phrase 15112 no longer gave the promised stalker_outfit; phrase 1316 had empty text. The fix adds have_rg6/dont_have_rg6 preconditions (new dont_have_rg6 in bar_dialogs.script), restores barman_give_outfit and the 1316 text.

В dialogs_bar.xml ветка передачи РГ-6 в bar_dolg_leader_start у Воронина открывалась только по информации mil_svoboda_rg6_gain и скрывала обычную ветку, даже если оружия уже не было; фраза бармена 15112 больше не выдавала обещанный stalker_outfit; у фразы 1316 был пустой текст. Исправление добавляет условия have_rg6/dont_have_rg6 (новая dont_have_rg6 в bar_dialogs.script), возвращает barman_give_outfit и текст 1316.

*The RG-6 branches were keyed on infos only from the 2006 Bar dialog rework, and two Bar dialog edits in November-December 2006 dropped the outfit action and cleared phrase 1316's text.* / *Ветки РГ-6 опирались только на информацию со времени переделки диалогов Бара в 2006 году, а две правки диалогов в ноябре-декабре 2006 года потеряли выдачу костюма и стёрли текст фразы 1316.*

### Bleeding effect of artefacts had the wrong sign / Неверный знак влияния артефактов на кровотечение

**Fixed / Исправлено:** 2007-03-16 (patch 1.0001), `11e612fe0e`  
**Came in / Появилось:** 2006-01-12 in build 2571, `f390cb4fa8`, `706497c8ce` (Stohe)

In artefacts.ltx the slime/slug/mica artefacts (af_ameba_*) had negative bleeding_restore_speed, which increases bleeding, and the rusty thorn/crystal/urchin artefacts had a positive one, which heals it. The fix swaps the signs of all six.

В artefacts.ltx у артефактов «слизь», «слизняк», «слюда» (af_ameba_*) bleeding_restore_speed был отрицательным, то есть усиливал кровотечение, а у «колючки», «кристальной колючки» и «морского ежа» положительным, то есть лечил его. Исправление меняет знак у всех шести.

*A January 2006 retune gave the ameba artefacts negative and the rusty ones positive values, and a February 2007 edit flipped the rusty ones back to positive after they had been made negative.* / *Настройка января 2006 года дала «амёбным» артефактам отрицательные, а «ржавым» положительные значения, а правка февраля 2007 года снова сделала «ржавые» положительными после того, как их успели исправить на отрицательные.*

### Statistics row text did not wrap / Текст строки статистики не переносился

**Fixed / Исправлено:** 2007-03-16 (patch 1.0001), `4bc2dedbb2`  
**Came in / Появилось:** 2007-01-12 in build 2945, `bbc7dfd2b1` (Andy)

The text_1 field of a row in actor_statistic.xml had no complex_mode, so long texts in the statistics window were not wrapped. The fix sets complex_mode="1".

Поле text_1 строки в actor_statistic.xml не имело complex_mode, и длинные тексты в окне статистики не переносились. Исправление задаёт complex_mode="1".

*The statistic row rework narrowed text_1 to 270 pixels without enabling complex_mode.* / *Переделка строки статистики сузила text_1 до 270 пикселей, не включив complex_mode.*

### Random tasks from dead givers and duplicate offers / Случайные задания от погибших и повторные предложения

**Fixed / Исправлено:** 2007-03-17 (patch 1.0001), `d02528824b`, `2c9768d972`  
**Came in / Появилось:** 2006-11-16 in build 2945, `8d3d13baa9` (Stohe)

CRandomTask in task_manager.script kept a random task active after its giver died, could offer a second task of a type already active, and counted target items carried by task givers. The fix fails the task when the parent story object is gone or dead, blocks such offers and ignores those items; 2c9768d972 guards the alive() call for parents that are not creatures.

CRandomTask в task_manager.script оставлял случайное задание активным после гибели выдавшего, мог предложить второе задание уже активного типа и учитывал целевые предметы у самих заказчиков. Исправление проваливает задание, если родительский сюжетный объект исчез или мёртв, запрещает такие предложения и пропускает эти предметы; 2c9768d972 защищает вызов alive() для родителей, не являющихся существами.

*The task_manager rework that introduced task_fail and check_task_props had no check of the giver's state or of already active task types.* / *Переделка task_manager, в которой появились task_fail и check_task_props, не проверяла состояние заказчика и уже активные типы заданий.*

### Escape and Yantar job tasks never completed / Задания-работы на Кордоне и Янтаре не завершались

**Fixed / Исправлено:** 2007-03-20 (patch 1.0001), `2b69479146`, `fb1cd560dc`  
**Came in / Появилось:** 2007-01-16 in build 2945, `2180520249`, `92e234810d`, `82951315c4` (Stohe)

The esc_trader_job (tasks_escape.xml) and yan_scientist_job (tasks_yantar.xml) tasks had objectives without any completion condition; the fix completes them on agroprom_military_case and yan_find_vasilyev_start and adds map spots. The same check-ins add a fail condition for esc_defend_lager when the actor is hostile to the camp, a map spot for meet_with_doctor_2 and own title keys for two tasks.

Задания esc_trader_job (tasks_escape.xml) и yan_scientist_job (tasks_yantar.xml) имели цели без условия завершения; исправление завершает их по agroprom_military_case и yan_find_vasilyev_start и добавляет метки на карте. Те же правки добавляют провал esc_defend_lager при вражде игрока с лагерем, метку для meet_with_doctor_2 и собственные ключи заголовков двум заданиям.

*The trader and scientist job tasks were added in January 2007 with bare objectives and no infoportion_complete.* / *Задания-работы торговца и учёного были добавлены в январе 2007 года с пустыми целями без infoportion_complete.*

### Military tasks: hidden courier spot, titles, priorities / Задания Армейских складов: скрытая метка курьера, заголовки, приоритеты

**Fixed / Исправлено:** 2007-03-20 (patch 1.0001), `3dfc2f4da6`, `54f45378bd`  
**Came in / Появилось:** 2006-12-02 in build 2945, `564b5e608a` (Fangahra)

In tasks_military.xml the mil_courier_job objective for the courier had map_location_hidden, so the courier was not marked on the map, and several tasks reused other tasks' title keys. The fix unhides the spot, adds mil_hunt_ready as a completion for mil_hunters_task, gives tasks their own title keys and retunes priorities.

В tasks_military.xml цель mil_courier_job с курьером имела map_location_hidden, и курьер не отмечался на карте, а несколько заданий использовали заголовки других заданий. Исправление открывает метку, добавляет mil_hunt_ready как условие выполнения mil_hunters_task, даёт заданиям собственные заголовки и меняет приоритеты.

*A December 2006 edit set map_location_hidden on the courier objective.* / *Правка декабря 2006 года поставила map_location_hidden на цель с курьером.*

### Stalker death loot flag kept in the client binder / Флаг выпадения предметов при смерти хранился в клиентском биндере

**Fixed / Исправлено:** 2007-03-21 (patch 1.0001), `c82ec1c669`, `aafeb2e805`  
**Came in / Появилось:** 2006-07-24 in build 2588, `414f6abca6` (Stohe)

death_manager.drop_manager kept the "loot already generated" flag in the xr_motivator binder, which recreated the manager with dropped = false in reinit, so a corpse could generate its death items again. The fix stores death_droped in se_stalker (STATE_Write/Read, entity version 6, current_server_entity_version raised in System.ltx).

death_manager.drop_manager хранил флаг «предметы уже выданы» в биндере xr_motivator, который пересоздавал менеджер с dropped = false в reinit, поэтому труп мог заново сгенерировать предметы. Исправление хранит death_droped в se_stalker (STATE_Write/Read, версия сущности 6, current_server_entity_version в System.ltx повышена).

*The drop settings loader put the flag into the binder and created the drop manager in reinit.* / *Загрузчик настроек выпадения поместил флаг в биндер и создавал менеджер в reinit.*

### Kill statistics aborted on unknown sections / Статистика убийств прерывала игру на неизвестных секциях

**Fixed / Исправлено:** 2007-03-21 (patch 1.0001), `1bd4a7a202`  
**Came in / Появилось:** 2005-11-12 in build 2571, `ada5e87dc2` (Stohe)

addKillCount in xr_statistic.script called abort() when a killed object's section was missing from killCountProps, ending the game. The fix comments out the abort and simply returns.

addKillCount в xr_statistic.script вызывал abort(), если секции убитого объекта не было в killCountProps, и игра завершалась. Исправление комментирует abort и просто выходит из функции.

*The abort was part of xr_statistic.script from its creation; a January 2007 change only extended its message.* / *abort был в xr_statistic.script с момента его создания; правка января 2007 года лишь дополнила сообщение.*

### Ecologist find_item task description key / Ключ описания задания эколога на поиск предмета

**Fixed / Исправлено:** 2007-03-21 (patch 1.0001), `70aa5e8598`  
**Came in / Появилось:** 2006-12-18 in build 2945, `84d6d18003`, `6370917d0f` (Horn, Stohe)

The ecolog_find_item_1 random task in task_manager.ltx and its article in storyline_info_taskmanager.xml used ecolog_find_item_2_descr, a string that does not exist (only ecolog_find_item_1_descr does). The fix switches both to ecolog_find_item_1_descr.

Случайное задание ecolog_find_item_1 в task_manager.ltx и его статья в storyline_info_taskmanager.xml ссылались на ecolog_find_item_2_descr, которой нет в строковых таблицах (есть только ecolog_find_item_1_descr). Исправление переводит оба места на ecolog_find_item_1_descr.

*The task article was written with the _2_descr text key, and a February 2007 cleanup propagated that key to the article id and to task_manager.ltx.* / *Статья задания была написана с ключом текста _2_descr, а чистка февраля 2007 года перенесла этот ключ в id статьи и в task_manager.ltx.*

### Default controls button kept old bindings / Кнопка «По умолчанию» сохраняла старые привязки

**Fixed / Исправлено:** 2007-03-21 (patch 1.0001), `f724f6ea2e`  
**Came in / Появилось:** 2007-01-17 in build 2945, `6b278706e1` (Andy)

options_dialog:OnBtnDefault in ui_mm_opt_main.script ran cfg_load default_controls on top of the current key bindings without clearing them. The fix runs unbindall, which clears all bindings and then loads default_controls.ltx.

options_dialog:OnBtnDefault в ui_mm_opt_main.script выполнял cfg_load default_controls поверх текущих привязок, не очищая их. Исправление вызывает unbindall, который сбрасывает все привязки и затем загружает default_controls.ltx.

*The default-controls button was added with a plain cfg_load instead of unbindall.* / *Кнопка стандартного управления была добавлена с простым cfg_load вместо unbindall.*

### Master-server connect box had no button / Окно подключения к мастер-серверу без кнопки

**Fixed / Исправлено:** 2007-03-22 (patch 1.0001), `cac0e137aa`  
**Came in / Появилось:** 2007-02-22 in build 2947, `77a3088793` (Mad Max)

msg_box_connect_to_master_server in message_box.xml was of type info with no button, so the connection window could not be dismissed. The fix makes it type ok with a Cancel (ui_mm_cancel) button.

msg_box_connect_to_master_server в message_box.xml имел тип info без кнопок, и окно подключения нельзя было закрыть. Исправление делает его типом ok с кнопкой «Отмена» (ui_mm_cancel).

*The message box was added five days before release as an info box without buttons.* / *Окно сообщения было добавлено за пять дней до релиза как информационное, без кнопок.*

### Force respawn radius -1 for mil_freedom_barier_respawn_1 / Принудительный радиус -1 для mil_freedom_barier_respawn_1

**Fixed / Исправлено:** 2007-04-02 (tail), `6b235c9704`  
**Came in / Появилось:** ? in build ?, 

se_respawn:on_register now forces respawn_radius = -1 for the respawn point mil_freedom_barier_respawn_1 regardless of its config value; the commit comment (cp1251, unreadable in the archive) gives the reason, which the diff itself does not show.

se_respawn:on_register теперь принудительно ставит respawn_radius = -1 для точки mil_freedom_barier_respawn_1 независимо от значения в конфиге; причина указана в комментарии к коду (cp1251, в архиве не читается), по самому диффу её не видно.

*Pure addition; no earlier lines were changed, so no origin can be named.* / *Чистое добавление кода; прежние строки не менялись, поэтому источник назвать нельзя.*

### Kamp sections: soundgroup read from center_point / Секции kamp: soundgroup берётся из center_point

**Fixed / Исправлено:** 2007-04-07 (tail), `ce9406a797`  
**Came in / Появилось:** 2005-10-05 in build 2307, `9cfcd71721` (Stohe)

xr_logic.cfg_get_overrides now reads the soundgroup override of 'kamp' sections from the key center_point instead of soundgroup.

xr_logic.cfg_get_overrides теперь для секций «kamp» берёт значение soundgroup из ключа center_point вместо soundgroup.

*The generic soundgroup read line dates from a 2005 xr_logic.script edit; the repository does not show why kamp sections needed a different key.* / *Общая строка чтения soundgroup восстановлена правкой xr_logic.script от 2005 года; почему для kamp понадобился другой ключ, репозиторий не показывает.*

### yan_provodnik_spawn given on a different condition / Другое условие для yan_provodnik_spawn

**Fixed / Исправлено:** 2007-04-18 (tail), `b2051a94a8`  
**Came in / Появилось:** 2006-12-21 in build 2945, `0595b23231` (Stohe)

xr_effects.yan_ghost_pda gave yan_provodnik_spawn only if agr_find_gunslinger_cache_final was set; the fix checks agr_gunslinger_flash_have instead (Yantar guide spawn after the Gunslinger flash).

xr_effects.yan_ghost_pda выдавала yan_provodnik_spawn только при agr_find_gunslinger_cache_final; теперь проверяется agr_gunslinger_flash_have (появление проводника на Янтаре после флешки Стрелка).

*The December 2006 script update rewrote this check to has_alife_info on agr_find_gunslinger_cache_final, and the same day's bulk update removed the give_info_portion of agr_gunslinger_flash_have from ghost_tips; the repository does not show conclusively which info the quest was meant to use.* / *Декабрьское обновление скриптов 2006 года переписало проверку на has_alife_info с agr_find_gunslinger_cache_final, а в тот же день массовое обновление убрало выдачу agr_gunslinger_flash_have из ghost_tips; какое именно условие задумывалось, репозиторий однозначно не показывает.*

### RG-6 duplet shot sound name / Имя звука дуплета у РГ-6

**Fixed / Исправлено:** 2007-05-08 (tail), `2361a783cf`  
**Came in / Появилось:** 2005-01-12 in build 2212, `6c5a56b147` (Andy)

w_rg6.ltx pointed snd_shoot_duplet to weapons\toz34_shoot_both, while w_toz34.ltx and w_bm16.ltx use weapons\tm_toz34_shot_both; the fix switches the RG-6 to the latter. The same old name remains in w_spas12.ltx and w_wincheaster1300.ltx in 2947.

В w_rg6.ltx snd_shoot_duplet указывал на weapons\toz34_shoot_both, тогда как w_toz34.ltx и w_bm16.ltx используют weapons\tm_toz34_shot_both; исправлено на второе. То же старое имя осталось в w_spas12.ltx и w_wincheaster1300.ltx.

*w_rg6.ltx was created in January 2005 as a copy of the spas12 config, carrying its sound name.* / *w_rg6.ltx создан в январе 2005 копированием конфига spas12 вместе с его именем звука.*

### Trader after-quest supplies shadowed by supplies_start (barman, dolg) / Послеквестовый ассортимент торговцев перекрыт supplies_start (Бармен, Долг)

**Fixed / Исправлено:** 2007-05-13 (tail), `2165e895fa`, `bd19e9a9f8`  
**Came in / Появилось:** 2006-12-08 in build 2945, `7eb4756469`, `ef36dba97d` (Aidhz)

In trade_barman.ltx and trade_dolg.ltx buy_supplies listed the unconditional supplies_start first, so the quest-conditioned lists after it could not be reached; the fix moves supplies_start to the end.

В trade_barman.ltx и trade_dolg.ltx в buy_supplies безусловный supplies_start стоял первым, и условные списки после него были недостижимы; supplies_start перенесён в конец.

*The list order was written when the after-quest supplies were added to the trader configs in build 2945.* / *Порядок списка заложен при добавлении послеквестовых ассортиментов в конфиги торговцев в сборке 2945.*

### hit_probability_gd_* missing from identity_immunities / В identity_immunities отсутствовали hit_probability_gd_*

**Fixed / Исправлено:** 2007-05-29 (tail), `b60c38e28d`  
**Came in / Появилось:** 2007-01-16 in build 2945, `4a799f615a` (Gray_wolf)

defines.ltx [identity_immunities] gets hit_probability_gd_novice/stalker/veteran/master = 0.20/0.30/0.40/0.50, the same values actor.ltx already had in 2947.

В секцию [identity_immunities] файла defines.ltx добавлены hit_probability_gd_novice/stalker/veteran/master = 0.20/0.30/0.40/0.50, как уже было в actor.ltx в 2947.

*The section defined only immunities_sect and use_aim_bullet; the keys were missing from it in 1.0000 (the repository does not show which consumer needed them).* / *Секция содержала только immunities_sect и use_aim_bullet; ключей в ней в 1.0000 не было (какому потребителю они нужны, репозиторий не показывает).*

### death_manager.keep_item: double handling of dropped items / death_manager.keep_item: двойная обработка предметов

**Fixed / Исправлено:** 2007-06-28 (tail), `fb03147678`, `0a0d3d623b`  
**Came in / Появилось:** 2006-07-06 in build 2588, `1b1853067f` (Stohe)

In 1.0000 keep_item called npc:mark_item_dropped(item) and then alife():release(...) on the same item; the two commits first drop the release, then replace mark_item_dropped with the release, leaving only alife():release.

В 1.0000 keep_item вызывала npc:mark_item_dropped(item), а затем alife():release(...) для того же предмета; два коммита сначала убирают release, затем заменяют mark_item_dropped на release, в итоге остаётся только alife():release.

*keep_item was introduced in July 2006 with both calls in sequence.* / *keep_item введена в июле 2006 сразу с обоими вызовами подряд.*

## Bugs brought in after 2947 and fixed in the tail / Баги, внесённые после 2947

| Fixed | Came in | What | Что |
|---|---|---|---|
| 2007-04-02 | 2007-03-17 | trade_freedom.ltx had the ammo_7.62x54_7h1 entry written as '5, 0,5' (comma instead of a decimal point); the fix makes it '5, 0.5'. | В trade_freedom.ltx запись ammo_7.62x54_7h1 была написана как «5, 0,5» (запятая вместо десятичной точки); исправлено на «5, 0.5». |
| 2007-04-07 | 2007-03-02 | is_single_player_game in se_zones.script tested bare globals alife and IsGameTypeSingle; the fix uses _G.alife and _G.IsGameTypeSingle. | is_single_player_game в se_zones.script проверяла «голые» глобалы alife и IsGameTypeSingle; теперь используются _G.alife и _G.IsGameTypeSingle. |

## balance / баланс

| Date | Check-ins | What | Что |
|---|---|---|---|
| 2007-03-14 | `2f8f33d07a`, `c7cd904015`, `48be894f71` | M_controller.ltx: tube_damage 0.10 -> 0.50 (also controller_tubeman), psy_hit_damage 0.2 -> 0.15. | M_controller.ltx: tube_damage 0.10 -> 0.50 (и у controller_tubeman), psy_hit_damage 0.2 -> 0.15. |
| 2007-03-16 | `d62ff03ae1` | outfit.ltx: outfit immunities raised from 0.0001/0.00001 to 0.005-0.04. | outfit.ltx: иммунитеты костюмов подняты с 0.0001/0.00001 до 0.005-0.04. |
| 2007-03-16 | `488ab8c3ce` | death_items_count.ltx: medkits 1 -> 0, 1. | death_items_count.ltx: аптечки 1 -> 0, 1. |
| 2007-03-17 | `ce5d132785` | Barman, Duty, ecologist, Freedom and trader buy/sell lists and supplies retuned. | Пересмотрены списки покупки/продажи и ассортимент бармена, Долга, экологов, Свободы и торговца. |
| 2007-04-02 | `d78f786ebe` | Monster configs: going_speed lowered from 5.0 (4.5 for some) to 2.0 across 19 files. | В конфигах монстров going_speed снижена с 5.0 до 2.0 в 19 файлах. |
| 2007-04-02 | `3dee8bf0f3` | se_respawn.script: idle spawn delays seldom/medium/often raised from 300 to 60*60. | В se_respawn.script задержки seldom/medium/often увеличены с 300 до 60*60. |
| 2007-04-05 | `2703f7f14c` | System.ltx [details] swing_* parameters changed. | Изменены параметры swing_* в секции [details] файла System.ltx. |

## texts / тексты

| Date | Check-ins | What | Что |
|---|---|---|---|
| 2007-04-20 | `f1d8666db6` | message_box.xml: ui_st_conn_new_patch font letterica18 -> letterica16. | message_box.xml: шрифт ui_st_conn_new_patch letterica18 -> letterica16. |

## multiplayer / мультиплеер

| Date | Check-ins | What | Что |
|---|---|---|---|
| 2007-02-28 | `b68127d27c` | messages_window.xml: chat edit box width 900 -> 800. | messages_window.xml: ширина поля ввода чата 900 -> 800. |
| 2007-03-06 | `a133d8934b` | Adds the mp_actor specific character and npc profile. | Добавляет specific_character и профиль mp_actor. |
| 2007-03-14 | `356da4a926` | outfit_mp.ltx: non-zero strike_protection and physic_strike_wound_immunity for MP outfits. | outfit_mp.ltx: ненулевые strike_protection и physic_strike_wound_immunity у костюмов МП. |
| 2007-03-14 | `821c09b241` | mp_ranks.ltx: adds wpn_hpsa to available_items. | mp_ranks.ltx: wpn_hpsa добавлен в available_items. |
| 2007-03-16 | `c78e7c9578` | map_list.ltx: adds testers_mp_pool. | map_list.ltx: добавлена testers_mp_pool. |
| 2007-03-20 | `02496bf55e` | map_list.ltx: Rain 16:30 -> 16:00, Cloudy 12:00 -> 13:00. | map_list.ltx: Rain 16:30 -> 16:00, Cloudy 12:00 -> 13:00. |
| 2007-06-20 | `e150a476a1` | UI XML and ui_mp_main/ui_mm_mp_* scripts updated for the multiplayer menu and server filter. | Обновлены UI XML и скрипты ui_mp_main/ui_mm_mp_* для меню мультиплеера и фильтра серверов. |

## content / контент

| Date | Check-ins | What | Что |
|---|---|---|---|
| 2007-02-28 | `b1e1a92d30`, `2de66f9c52` | Adds patch download text, progress bar and cancel button to the options dialog. | Добавляет в окно настроек текст, индикатор и кнопку отмены загрузки патча. |
| 2007-03-07 | `5da6ee52fc`, `07b8e71894`, `c6e85b90f7`, `e4754810a2`, `15d37f6b99` | Adds the menu_main_single_dead and menu_main_last_save layouts, a working Last Save button (load_last_save command) and a yes/no confirmation before loading during a game. | Добавляет раскладки menu_main_single_dead и menu_main_last_save, рабочую кнопку «Последнее сохранение» (команда load_last_save) и подтверждение перед загрузкой во время игры. |
| 2007-03-21 | `9baf450abc`, `ca804a3292`, `1e7c3b1565`, `e19038cf1d` | Reworks ui_movies.xml / game_tutorials.xml: Russian-only GSC logo item, NVIDIA logo slide, dream and ending videos made unskippable. | Переделка ui_movies.xml / game_tutorials.xml: логотип GSC только для русской версии, слайд NVIDIA, ролики снов и концовок нельзя пропустить. |
| 2007-03-21 | `00fb87215c`, `c46afaada1` | m_stalker.ltx and m_stalker_monolith.ltx: more sound sets for backup, detour and search. | m_stalker.ltx и m_stalker_monolith.ltx: больше наборов звуков для backup, detour и search. |
| 2007-03-22 | `ccf98d1022`, `4a55ef2fdf` | Shows "ver. " .. GetGSVer() in the main and multiplayer menus. | Показывает «ver. » .. GetGSVer() в главном меню и меню мультиплеера. |
| 2007-05-10 | `76c8160498`, `1d1ea55d29` | An include of w_flara.ltx (empty file) was added to weapons.ltx, then replaced by w_flare.ltx defining [device_flare] (class WP_FLARE, slot 1); 1.0000 had no flare definition. | В weapons.ltx добавлен include пустого w_flara.ltx, затем он заменён на w_flare.ltx с [device_flare] (класс WP_FLARE, слот 1); в 1.0000 описания ракеты не было. |

## other / прочее

| Date | Check-ins | What | Что |
|---|---|---|---|
| 2007-03-01 | `72aa5edc52` | sound_theme.script: nstl (max sounds passed to add_sound) 20 -> 64. | sound_theme.script: nstl (максимум звуков для add_sound) 20 -> 64. |
| 2007-03-07 | `7bc8c16491` | Adds wood_board_br_01/02.ltx to xrstalker.vcproj. | Добавляет wood_board_br_01/02.ltx в xrstalker.vcproj. |
| 2007-03-14 | `bcf8db060e` | actor_binder save/load now writes and restores the game difficulty. | actor_binder при сохранении и загрузке записывает и восстанавливает сложность игры. |
| 2007-03-14 | `7ded7418e5` | actor.ltx: adds a hit sound for the physic_strike hit type, which the 2947 engine source does not define. | actor.ltx: звук для типа попадания physic_strike, которого нет в исходниках движка 2947. |
| 2007-03-15 | `eba32e7d95` | m_stalker.ltx: adds stalker_sakharov with all-zero immunities; not referenced elsewhere in the repository. | m_stalker.ltx: секция stalker_sakharov с нулевыми иммунитетами; в репозитории больше нигде не используется. |
| 2007-03-15 | `cae9eedb72` | Removes unused rad_find_* tasks, adds Pripyat objectives with map spots to rad_get_to_aes and a second completion info for pripyat_task_1. | Удаляет неиспользуемые задания rad_find_*, добавляет в rad_get_to_aes цели Припяти с метками и второе условие выполнения pripyat_task_1. |
| 2007-03-16 | `7f4e677eb8` | Debug script: swaps which test function is main(). | Отладочный скрипт: меняет, какая тестовая функция является main(). |
| 2007-03-22 | `bfbe7e9917` | The load dialog now checks valid_saved_game() and shows message_box_invalid_saved_game instead of loading. | Диалог загрузки проверяет valid_saved_game() и вместо загрузки показывает message_box_invalid_saved_game. |
| 2007-03-22 | `2a29435f89` | Adds the binary Config/mp/trained_model.ltx and lists it in xrstalker.vcproj. | Добавляет двоичный Config/mp/trained_model.ltx и вносит его в xrstalker.vcproj. |
| 2007-04-13 | `48c8a6be59` | rspec_minimum.ltx: r1_dlights off -> on. | rspec_minimum.ltx: r1_dlights off -> on. |
| 2007-04-19 | `60b9179b92` | trade_character_16.xml: icon_static width 124 -> 110. | trade_character_16.xml: ширина icon_static 124 -> 110. |
| 2007-04-24 | `5edc0e518a`, `6e82d0c856` | Removes the 'should be deleted after update' bone_name/position_offset/angle_offset keys, shell_dir and rpm_empty_click lines and items.ltx entries across weapon configs. | Удалены устаревшие ключи bone_name/position_offset/angle_offset, строки shell_dir и rpm_empty_click и записи в items.ltx в конфигах оружия. |
| 2007-05-10 | `1cfb46024a`, `3c3e291620`, `4bdd17b1d5`, `d6f64bc5c0`, `fbdf5a582d`, `a6550d67b5`, `66744c7324`, `bececc1c98`, `5486bdef24` | Nine successive edits of w_binoc.ltx: position, zoom_offset and zoom_rotate tuned. | Девять последовательных правок w_binoc.ltx: подбор position, zoom_offset и zoom_rotate. |
| 2007-05-12 | `d216c650dc` | actor_statistic.xml: artefacts row wrapped in an XML comment. | actor_statistic.xml: строка артефактов заключена в XML-комментарий. |
| 2007-05-29 | `59d0472996`, `a690848f8e` | Project file converted to VS2005 format; version string and GUID fixed in a follow-up. | Файл проекта переведён в формат VS2005; строка версии и GUID исправлены следующим коммитом. |
| 2007-06-11 | `a0480fd8d4` | Script calls of add_animation get an extra 'false' argument; the 2947 engine sources in the archive bind only (anim) and (anim, bool) overloads, so the change targets a different engine build. | Вызовы add_animation в скриптах получили дополнительный аргумент false; в исходниках движка 2947 из архива есть только перегрузки (anim) и (anim, bool), так что правка рассчитана на другую сборку движка. |
| 2007-06-20 | `d405bbaed8` | xrStalker/motion_icon.xml deleted (outside Config). | Удалён xrStalker/motion_icon.xml (вне Config). |
| 2007-06-20 | `7c4e73ab67` | Five LTX files (System, game, evaluation, external, script) deleted from Config/creatures/config. | Удалены пять LTX-файлов (System, game, evaluation, external, script) из Config/creatures/config. |

