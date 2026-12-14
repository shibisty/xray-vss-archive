# After VSS: what patches 1.0001–1.0006 changed outside the archive

## English

The VSS history ends on 28 June 2007. GSC released patches until March 2008, and every patch ships the game's
configs and scripts in `gamedata.db*` archives. This page compares those archives with the history: which of the
last check-ins reached a patch, and what the patches changed that VSS never saw.

### How it was read

- **Archives.** `tools/xrdb.py` reads `gamedata.db*`: a chunk stream whose chunk 1, the file table, is
  LZHUF-compressed with the code of `xrCore/LzHuf.cpp` from the archive and then scrambled with a byte table and an
  LCG keystream. The keys sit next to each other in `XR_3DA.exe` (CIS edition: 2048 rounds, seeds `0x1329436`,
  `0x131a9d3`); the worldwide patches use a second key (1024, `0x5bbc4b`, `0x16eb2eb`). The files themselves are
  stored uncompressed, and their CRC32 values match the table.
- **Versions.** 1.0000 is the CIS install (`gamedata.db0`–`dba`). Each patch adds an archive that overrides it:
  1.0001 and 1.0004 a `gamedata.dbb` (1.0003's is rebuilt from the `.bdd` diff, see `build-2947-patch3`), 1.0005 the
  same `dbb` as 1.0004 plus a `gamedata.dbc` of 11 files, 1.0006 (the 1.0005 → 1.0006 patch) a `gamedata.dbd` of
  6 files. The newest files in the installers date 2007-08-15 (1.0004), 2007-10-29 (1.0005) and 2008-03-07 (1.0006).
- **Comparison.** `tools/post_vss.py` takes the `config\` and `scripts\` files of each version and hashes them as git
  blobs. A file a patch changed counts as "from VSS" when its exact version is in the history up to
  `build-2947-tail`. Otherwise its diff is taken against the closest VSS version (or the previous patch, if that is
  closer), whitespace ignored; that remainder is in `analysis/post_vss/<from>_<to>.diff` and `post_vss.json`.
- **Limits.** The base 1.0000 is the CIS edition, not the worldwide one. Binaries and levels are not compared.

### The last check-ins in the later patches

Of the 23 check-ins after patch 1.0003 (tag `build-2947-tail`), patch 1.0004 has byte-exact:

- the hidden artefacts row in the actor statistics (Andy, 05-12);
- the hit probabilities per difficulty in `defines.ltx` (Dima, 05-29);
- the third `add_animation` parameter in seven scripts (Dima, 06-11);
- the multiplayer menu, server filters and ping warnings (Andy, 06-20); 1.0005 and 1.0006 change this menu again.

The trader supply order (Stohe, 05-13) and the net result of the two `keep_item()` check-ins (Dima, 06-28) are in
1.0004 as well, in files that were edited again outside VSS. Never shipped up to 1.0006: the RG-6 duplet sound fix
(05-08), the eight binocular check-ins (05-10; the patches keep the binoculars of 7 May, as in 1.0003) and the flare
device `w_flare.ltx` (05-10). Two check-ins change only the project file and two remove stray copies outside the
game data paths. Each check-in's message now says this in its `Build:` line.

### Outside VSS, patch by patch

**1.0001 (March 2007).** Besides the VSS content of 22 March:
- `default_controls.ltx` binds quick save and quick load to F6 and F7;
- five traders (Barman, Duty, Ecologists, Freedom, Sidorovich) sell some weapons and suits cheaper: price factors
  such as 5–10 become 3–5, on top of the trade rebalance that is in VSS (Aidhz, 03-17);
- `rspec_minimum.ltx` turns dynamic torch lights on; the final credits grow from 472 to 499 seconds;
- text: English, Spanish, French, German and Italian are added (88 files and 7 645 strings each).

**1.0003 (May 2007).** Besides the 10 VSS check-ins of `build-2947-patch3`:
- `xr_remark.script` no longer stops the game on a wrong story id, and `xr_statistic.script` no longer stops it on an
  unknown monster section (it also learns `rad_psy_dog`);
- the Fox's camper switch in `gulag_escape.ltx` gets an extra condition, and one Yantar dialog loses the
  `bar_rescue_research_done` condition (the file was also re-saved in a new phrase order);
- the credits get four special-thanks lines; text: Czech and Polish are added (91 files, 7 657 strings each).

**1.0004 (August 2007).** 26 config and script files differ from VSS (one of them only in whitespace):
- **Rewards paid once.** Kruglov's flash drive, the Yantar ecologist's artefact and both Duty payments for the
  Military sniper are now guarded by new info portions, so the dialog cannot pay again.
- **Saves.** The stash state of `treasure_manager` is saved at last: the difficulty byte gets +128 as a marker, and
  stashes are stored by a numeric target id instead of the name. Random "defend camp" tasks get their target back on
  load.
- **Level names.** `L01_Escape`, `L06_rostok`, `l06_Rostok` become lower case in `task_manager.ltx`,
  `smart_terrain.script` and `xr_gulag.script`, and a task target `ros_smart_monster_2` is corrected to
  `ros_smart_monster2`.
- **AI and quests.** Smart terrains accept exclusive members regardless of the preset; two presets allow weak snorks
  and normal pseudodogs and pseudogiants; Pripyat snipers get new camper states through a new `def_state_standing`
  option; the Cordon blockpost and camp jobs are kept online; `sr_idle` clears its signals on reset; the radio
  animations call `add_animation` with three parameters; killed Garbage bandits set `gar_hellcar_help`; the Military
  courier task sets `mil_leader_quest2_failed` on failure; "find item" tasks with an empty target list are switched
  off.
- **Small fixes.** `keep_item()` returns true or false; the arena skips released objects that no longer exist; a stray
  comma in a stash condition list is removed; the `mp_timeleft` string loses a stray `%` in all seven languages.

**1.0005 (October 2007).** 11 files, all multiplayer or save format:
- the multiplayer menu gets a player password field next to the name, the password prompt asks for it above the
  server password, and new message boxes cover "kicked by server" and loading errors; the patch text files have no
  strings for these new ids;
- the leftover PunkBuster filter lines are removed;
- dialog and task phrase ids become strings (`dialog_manager.script`, `task_manager.script`); NPC saves store them as
  strings, `xr_motivator` passes the object's script version, and `current_server_entity_version` goes from 6 to 7;
  the new code in `dialog_manager` still has debug prints in it.

**1.0006 (March 2008).** 6 files, all multiplayer:
- BattlEye: a server option (only for public servers, passed as `/battleye=1`) and a client filter; an auto-update
  option is commented out; its labels and "Max ping" are written in English straight in the XML;
- the grenade launcher rounds of multiplayer (VOG-25, VOG-25P, M209) get their own blast and fragment values.

## Русский

История VSS заканчивается 28 июня 2007 года, а патчи GSC выпускала до марта 2008-го. Каждый патч везёт конфиги и
скрипты игры в архивах `gamedata.db*`. Здесь эти архивы сравниваются с историей: какие из последних чекинов дошли
до патчей и что патчи меняли мимо VSS.

### Как это прочитано

- **Архивы.** `tools/xrdb.py` читает `gamedata.db*`. Это поток чанков; чанк 1, таблица файлов, сжат LZHUF (код
  `xrCore/LzHuf.cpp` из архива) и затем зашифрован таблицей замены байтов и гаммой линейного конгруэнтного
  генератора. Ключи лежат рядом в `XR_3DA.exe` (CIS-версия: 2048 проходов, сиды `0x1329436`, `0x131a9d3`); у
  мировых патчей второй ключ (1024, `0x5bbc4b`, `0x16eb2eb`). Сами файлы не сжаты, их CRC32 совпадают с таблицей.
- **Версии.** 1.0000 — установленная CIS-версия (`gamedata.db0`–`dba`). Каждый патч добавляет архив, который её
  перекрывает: 1.0001 и 1.0004 — `gamedata.dbb` (для 1.0003 он восстановлен из диффа `.bdd`, см.
  `build-2947-patch3`), 1.0005 — тот же `dbb`, что в 1.0004, и `gamedata.dbc` из 11 файлов, 1.0006 (патч
  1.0005 → 1.0006) — `gamedata.dbd` из 6 файлов. Самые новые файлы в установщиках датированы 2007-08-15 (1.0004),
  2007-10-29 (1.0005) и 2008-03-07 (1.0006).
- **Сравнение.** `tools/post_vss.py` берёт файлы `config\` и `scripts\` каждой версии и считает их хэши как git-блобов.
  Изменённый патчем файл считается «из VSS», если такая же версия есть в истории до `build-2947-tail`. Иначе дифф
  строится от ближайшей версии из VSS (или от предыдущего патча, если он ближе) без учёта пробелов; этот остаток
  лежит в `analysis/post_vss/<from>_<to>.diff` и `post_vss.json`.
- **Ограничения.** База 1.0000 — CIS-издание, а не мировое. Бинарники и уровни не сравнивались.

### Последние чекины в следующих патчах

Из 23 чекинов после патча 1.0003 (тег `build-2947-tail`) в патче 1.0004 байт в байт есть:

- скрытая строка артефактов в статистике актора (Andy, 05-12);
- вероятности попадания по уровням сложности в `defines.ltx` (Dima, 05-29);
- третий параметр `add_animation` в семи скриптах (Dima, 06-11);
- мультиплеерное меню, фильтры серверов и предупреждения о пинге (Andy, 06-20); 1.0005 и 1.0006 меняют это меню
  ещё раз.

Порядок поставок торговцев (Stohe, 05-13) и итог двух чекинов `keep_item()` (Dima, 06-28) в 1.0004 тоже есть, но в
файлах, которые потом правили ещё раз вне VSS. До 1.0006 так и не вышли исправление звука дуплета РГ-6 (05-08),
восемь чекинов бинокля (05-10; в патчах бинокль от 7 мая, как в 1.0003) и устройство-фальшфейер `w_flare.ltx`
(05-10). Два чекина меняют только файл проекта, ещё два удаляют лишние копии вне путей игровых данных. Это теперь
написано в строке `Build:` описания каждого чекина.

### Вне VSS, по патчам

**1.0001 (март 2007).** Кроме содержимого VSS на 22 марта:
- `default_controls.ltx` назначает быстрое сохранение и загрузку на F6 и F7;
- пять торговцев (Бармен, Долг, экологи, Свобода, Сидорович) продают часть оружия и костюмов дешевле: коэффициенты
  цены вроде 5–10 становятся 3–5, сверх ребаланса торговли, который есть в VSS (Aidhz, 03-17);
- `rspec_minimum.ltx` включает динамический свет фонариков; финальные титры удлиняются с 472 до 499 секунд;
- тексты: добавлены английский, испанский, французский, немецкий и итальянский (по 88 файлов и 7 645 строк).

**1.0003 (май 2007).** Кроме 10 чекинов VSS из `build-2947-patch3`:
- `xr_remark.script` больше не останавливает игру на неверном story id, а `xr_statistic.script` — на незнакомой
  секции монстра (заодно он узнаёт `rad_psy_dog`);
- у переключения Лиса в кемпера в `gulag_escape.ltx` появляется ещё одно условие, а один диалог на Янтаре теряет
  условие `bar_rescue_research_done` (файл к тому же пересохранён с другим порядком фраз);
- в титрах четыре новые строки благодарностей; тексты: добавлены чешский и польский (по 91 файлу и 7 657 строк).

**1.0004 (август 2007).** 26 конфигов и скриптов отличаются от VSS (один из них только пробелами):
- **Награды выдаются один раз.** Флешка Круглова, артефакт эколога на Янтаре и обе выплаты Долга за снайпера на
  Армейских складах теперь защищены новыми info portion, и диалог не может заплатить повторно.
- **Сохранения.** Состояние тайников `treasure_manager` наконец сохраняется: к байту сложности прибавляется 128 как
  метка, а тайники пишутся по числовому id цели вместо имени. Случайные задания «защитить лагерь» после загрузки
  снова получают свою цель.
- **Имена уровней.** `L01_Escape`, `L06_rostok`, `l06_Rostok` приведены к нижнему регистру в `task_manager.ltx`,
  `smart_terrain.script` и `xr_gulag.script`, а цель задания `ros_smart_monster_2` исправлена на
  `ros_smart_monster2`.
- **ИИ и квесты.** Смарт-террейны принимают эксклюзивных участников независимо от пресета; два пресета разрешают
  слабых снорков и обычных псевдособак и псевдогигантов; снайперы в Припяти получают новые состояния кемпера через
  новую опцию `def_state_standing`; работы на блокпосту и в лагере на Кордоне держатся в онлайне; `sr_idle`
  сбрасывает сигналы; анимации рации вызывают `add_animation` с тремя параметрами; убитые бандиты на Свалке ставят
  `gar_hellcar_help`; задание курьера на Армейских складах при провале ставит `mil_leader_quest2_failed`; задания
  «найти предмет» с пустым списком целей отключаются.
- **Мелкие исправления.** `keep_item()` возвращает true или false; арена пропускает уже несуществующие объекты; из
  условия тайника убрана лишняя запятая; в строке `mp_timeleft` на всех семи языках убран лишний `%`.

**1.0005 (октябрь 2007).** 11 файлов, всё мультиплеер или формат сохранений:
- в мультиплеерном меню рядом с именем появилось поле пароля игрока, окно ввода пароля спрашивает его над паролем
  сервера, а новые окна сообщают «кикнут сервером» и об ошибке загрузки; строк для этих новых id в текстовых файлах
  патча нет;
- убраны оставшиеся строки фильтра PunkBuster;
- id фраз диалогов и заданий стали строками (`dialog_manager.script`, `task_manager.script`); сохранения NPC пишут их
  строками, `xr_motivator` передаёт версию скрипта объекта, `current_server_entity_version` вырос с 6 до 7; в новом
  коде `dialog_manager` остались отладочные выводы.

**1.0006 (март 2008).** 6 файлов, всё мультиплеер:
- BattlEye: опция сервера (только для публичных серверов, передаётся как `/battleye=1`) и фильтр в списке серверов;
  опция автообновления закомментирована; её подписи и «Max ping» написаны по-английски прямо в XML;
- снаряды подствольников в мультиплеере (ВОГ-25, ВОГ-25П, M209) получили собственные параметры взрыва и осколков.
