X-Ray 1.0 build 2947 (xrCore 2007-02-27)

[![Patreon](https://c5.patreon.com/external/logo/become_a_patron_button.png)](https://www.patreon.com/cw/shibisty)

Part of the X-Ray renderer museum / часть музея рендеров X-Ray:
[blender-xray](https://github.com/shibisty/blender-xray) — the original X-Ray renderers inside Blender
(оригинальные рендеры X-Ray внутри Blender). Commit messages and tags written with
[claude-commit-changer](https://github.com/shibisty/claude-commit-changer).

## English

Eight days after build 2939, the last build of the collection and the retail version 1.0000, released in March 2007:
the `bin` of an unpatched Russian 1.0000 carries this build date. The segment is final polish in configs and
scripts: Dk gives the shotguns and rifles their own shot, reload and open/close sounds, Horn completes the credits
with localization, QA and CD Projekt names, and Andy keeps spreading `complex_mode` over the UI texts. Stohe tunes
stalker vision, gulag jobs and the Dark Valley and Pripyat gulags and dialogs, and Mad Max adds a master-server
connection box and server-info strings for multiplayer.
**Segment:** build-2939 → 2007-02-27 17:34 UTC, **102 check-ins**: Stohe 33, Dk 24, Andy 23, Storm 10, Horn 7, Mad Max
5.
**Engine:** DirectX 9, `xrCore.dll`, `xrRender_R1.dll`, `xrRender_R2.dll`, `xrSound.dll`, `xrCDB.dll`,
`xrParticles.dll`, `xrNetServer.dll`, `xrLUA.dll`, `xrXMLParser.dll`, `xrSE_Factory.dll`, `xrCPU_Pipe.dll`, `ode.dll`,
`xrGameSpy.dll`, `theora.dll` (Ogg Theora video), the null device `D3D9-Null.dll`, the dedicated server
`Stalker_net.exe` and `xrStatisticConvert.exe`, with the Ogg Vorbis and OpenAL DLLs.
**Binaries checked:** retail 1.0000 (Russian edition). `xrCore.dll` has `__DATE__` "Feb 27 2007"; the engine DLLs were
linked on 27 February between 11:54 (`xrCore`) and 12:57 UTC (`xrGame`); `XR_3DA.exe` of this copy was replaced in 2022
and is not evidence. No check-in between 2939 and the end of the archive changes C++, so the code pins nothing
finer. The content does: `gamedata.dba` (packed 1 March) stores configs and scripts uncompressed, and byte-exact
search of every version of the files changed around the tag finds `val_escort_nap1.ltx` as of 27 February 17:30 UTC,
while all files changed from 28 February 09:41 on are there in their earlier versions. So the content snapshot lies
between 27 February 17:30 and 28 February 09:41 UTC, and the tag stays on the last check-in of 27 February (Stohe,
17:34). Two files (`dialogs_darkvalley.xml`, `gulag_pripyat.script`) are in `gamedata.dba` in versions of November
2006; their newer versions may sit in the compressed `gamedata.db0`–`db8`, which were not searched. After it the archive has 109 more VSS check-ins until 2007-06-28 that belong to no known build, likely
work on the first patches.

### What appeared in this segment

- **Weapon sounds and voices** (Dk, Storm): on 02-20 Dk moves the SPAS-12, TOZ-34, BM-16, RG-6 and Winchester 1300 to
  the `tm_spas12_shot` and `tm_toz34_shot` sounds and the `w1300_load` cartridge sound, and tries longer reload-sound
  delays for the AK-74, FN2000, Groza and RPG-7, reverting them a quarter of an hour later. On 02-21 and 02-23 the
  Abakan, G36, AK-74U, Gauss, L85, SIG550, LR-300, Vintorez, MP5, BM-16 and TOZ-34 get their own reload sounds, and
  the SPAS-12 and Winchester 1300 their own open and close sounds. Storm switches the voice sets (`snd_config`) of
  single characters in Escape, Garbage and Agroprom and fixes the prefix of Tolik's tutorial help sound.
- **Credits** (Horn, Stohe): Horn changes LOCALISATION to the American spelling, merges the Additional Programming
  heading, adds localization management, PR and linguistic testing by Babel Media, ten Russian voice actors, the CD
  Projekt testers and special thanks and a long list of testers, then corrects the CD Projekt Localisation Centre
  spelling and the capitalisation; Stohe fixes one name.
- **UI and controls** (Andy, Stohe): Andy guards the save and load dialogs against empty lists and nil items in two
  check-ins at 22:12 and 22:15, after the core link of build 2939, and keeps adding `complex_mode="1"` to artefact
  parameters, inventory immunities, the PDA map and events hints, the bag caption, the multiplayer vote window and the
  master-server box. He disables the last-save button in the main menu, adds `default_controls.ltx` with 56 default
  key bindings, uses `letterica16` for job times and the weapon HUD and raises the inventory `max_weight` in
  `System.ltx` from 40 to 50. Stohe gives the mutant encyclopedia named monster icons, removes `dead_character_use`
  from the level tips and empties `string_table_tips.xml`.
- **Multiplayer** (Mad Max, Andy, Stohe): Mad Max adds `msg_box_connect_to_master_server` and 41 `mp_si_*` server-info
  strings in `ui_st_mp.xml`, swaps the team win sounds of team deathmatch, raises its `clear_run_bonus` 150 → 200 and
  cuts the ammo from its grenade lists. Andy switches the 14 map descriptions to the string ids `st_deathmatch`,
  `st_team_deathmatch` and `st_artefacthunt`, and Stohe empties the placeholder descriptions of `fog_net` and
  `testers_mp_pool`.
- **Stalkers, gulags and Dark Valley** (Stohe): `m_stalker.ltx` gets `min_view_distance` 0.3 → 0.4, `time_quant` 0.01
  → 0.005 and `can_select_items = off`, and zombied stalkers see farther. `state_mgr_animation.script` loses its
  printf traces and detaches attached items on a new state, `xr_gulag.script` raises `job_position_threshold` 50 → 120
  and returns 10000 as the job distance across levels, and a random `change_team` hack in `xr_motivator.script` lives
  from 02-25 to 02-26. Stohe chooses NPC communities per gulag type in `gulag_dark_valley.script`, switches the
  Pripyat followers to `no_meet`, aliases `psy_dog` in the kill statistics, changes the trigger zone of the X18
  poltergeist and on 02-27 makes `val_escort_nap1` react to actor enmity; his rework of `dialogs_darkvalley.xml` at
  17:34 is the last check-in of the segment.

## Русский

Через восемь дней после билда 2939 — последний билд коллекции. Это розничная версия 1.0000, вышедшая в марте
2007 года: эту дату сборки несёт `bin` непропатченной русской 1.0000. Сегмент — финальная полировка конфигов и
скриптов: Dk даёт дробовикам и винтовкам собственные звуки выстрела, перезарядки и открытия/закрытия, Horn дополняет
титры именами локализаторов, тестеров QA и CD Projekt, а Andy продолжает распространять `complex_mode` на тексты
интерфейса. Stohe настраивает зрение сталкеров, работы гулагов, гулаги и диалоги Тёмной долины и Припяти, а Mad Max
добавляет окно подключения к мастер-серверу и строки информации о сервере для мультиплеера.
**Сегмент:** build-2939 → 2007-02-27 17:34 UTC, **102 check-in'а**: Stohe 33, Dk 24, Andy 23, Storm 10, Horn 7, Mad
Max 5.
**Движок:** DirectX 9, `xrCore.dll`, `xrRender_R1.dll`, `xrRender_R2.dll`, `xrSound.dll`, `xrCDB.dll`,
`xrParticles.dll`, `xrNetServer.dll`, `xrLUA.dll`, `xrXMLParser.dll`, `xrSE_Factory.dll`, `xrCPU_Pipe.dll`, `ode.dll`,
`xrGameSpy.dll`, `theora.dll` (видео Ogg Theora), пустое устройство `D3D9-Null.dll`, выделенный сервер
`Stalker_net.exe` и `xrStatisticConvert.exe`, DLL Ogg Vorbis и OpenAL.
**Сверено с бинарниками:** розничная 1.0000 (русское издание). В `xrCore.dll` `__DATE__` "Feb 27 2007"; DLL движка
слинкованы 27 февраля с 11:54 (`xrCore`) до 12:57 UTC (`xrGame`); `XR_3DA.exe` в этой копии заменён в 2022 году и
доказательством не служит. Ни один check-in от 2939 до конца архива не меняет C++, так что код точнее ничего не
привязывает. Привязывает контент: `gamedata.dba` (упакован 1 марта) хранит конфиги и скрипты без сжатия, и побайтовый
поиск всех версий файлов, изменённых около тега, находит `val_escort_nap1.ltx` в состоянии на 27 февраля 17:30 UTC,
а все файлы, изменённые с 28 февраля 09:41, лежат там в прежних версиях. Значит, снимок контента сделан между
27 февраля 17:30 и 28 февраля 09:41 UTC, и тег остаётся на последнем check-in'е 27 февраля (Stohe, 17:34). Два файла
(`dialogs_darkvalley.xml`, `gulag_pripyat.script`) лежат в `gamedata.dba` в версиях ноября 2006 года; их новые версии
могут быть в сжатых `gamedata.db0`–`db8`, которые не проверялись. После него в архиве есть ещё 109 check-in'ов VSS до 2007-06-28, не относящихся ни к одному известному
билду, — вероятно, работа над первыми патчами.

### Что появилось в этом сегменте

- **Звуки оружия и голоса** (Dk, Storm): 02-20 Dk переводит SPAS-12, ТОЗ-34, БМ-16, РГ-6 и Winchester 1300 на звуки
  `tm_spas12_shot` и `tm_toz34_shot` и звук патрона `w1300_load` и пробует увеличить задержки звуков перезарядки у
  АК-74, FN2000, «Грозы» и РПГ-7, откатывая их через четверть часа. 02-21 и 02-23 «Абакан», G36, АКС-74У, «Гаусс»,
  L85, SIG550, LR-300, «Винторез», MP5, БМ-16 и ТОЗ-34 получают собственные звуки перезарядки, а SPAS-12 и Winchester
  1300 — собственные звуки открытия и закрытия. Storm меняет наборы голосов (`snd_config`) отдельных персонажей на
  Кордоне, Свалке и Агропроме и исправляет префикс звука обучающей подсказки Толика.
- **Титры** (Horn, Stohe): Horn меняет LOCALISATION на американское написание, объединяет заголовок Additional
  Programming, добавляет руководство локализацией, PR и лингвистическое тестирование от Babel Media, десять русских
  актёров озвучки, тестеров и особую благодарность от CD Projekt и длинный список тестеров, затем исправляет написание
  CD Projekt Localisation Centre и регистр букв; Stohe исправляет одно имя.
- **Интерфейс и управление** (Andy, Stohe): Andy защищает диалоги сохранения и загрузки от пустых списков и пустых
  элементов двумя check-in'ами в 22:12 и 22:15 — уже после линковки ядра билда 2939 — и продолжает добавлять
  `complex_mode="1"` к параметрам артефактов, иммунитетам в инвентаре, подсказкам карты и событий КПК, подписи
  рюкзака, окну голосования мультиплеера и окну мастер-сервера. Он отключил кнопку последнего сохранения в главном
  меню, добавил `default_controls.ltx` с 56 привязками клавиш по умолчанию, использует `letterica16` для времени
  заданий и оружейного HUD и поднял `max_weight` инвентаря в `System.ltx` с 40 до 50. Stohe даёт энциклопедии мутантов
  именованные иконки монстров, убирает `dead_character_use` из подсказок уровней и опустошает `string_table_tips.xml`.
- **Мультиплеер** (Mad Max, Andy, Stohe): Mad Max добавил `msg_box_connect_to_master_server` и 41 строку информации о
  сервере `mp_si_*` в `ui_st_mp.xml`, поменял местами звуки победы команд в командном deathmatch, поднял там
  `clear_run_bonus` 150 → 200 и убрал патроны из списков гранат. Andy переводит 14 описаний карт на строковые id
  `st_deathmatch`, `st_team_deathmatch` и `st_artefacthunt`, а Stohe очищает описания-заглушки `fog_net` и
  `testers_mp_pool`.
- **Сталкеры, гулаги и Тёмная долина** (Stohe): `m_stalker.ltx` получает `min_view_distance` 0.3 → 0.4, `time_quant`
  0.01 → 0.005 и `can_select_items = off`, а зомбированные сталкеры видят дальше. `state_mgr_animation.script`
  лишается трассировки printf и отсоединяет прикреплённые предметы при новом состоянии, `xr_gulag.script` поднимает
  `job_position_threshold` 50 → 120 и возвращает 10000 как расстояние до работы на другом уровне, а случайный хак
  `change_team` в `xr_motivator.script` живёт с 02-25 по 02-26. Stohe выбирает группировки NPC по типу гулага в
  `gulag_dark_valley.script`, переводит последователей в Припяти на `no_meet`, объединяет `psy_dog` в статистике
  убийств, меняет зону срабатывания полтергейста в X18, а 02-27 заставляет `val_escort_nap1` реагировать на
  враждебность актёра; его переработка `dialogs_darkvalley.xml` в 17:34 — последний check-in сегмента.

---

## Links / Ссылки

- [blender-xray](https://github.com/shibisty/blender-xray): X-Ray renderer museum in Blender / музей рендеров X-Ray в Blender
- [claude-commit-changer](https://github.com/shibisty/claude-commit-changer): the tool used to rewrite the commit messages / инструмент, которым переписаны сообщения коммитов
- [museum-notes](https://github.com/shibisty/xray-vss-archive/tree/museum-notes): method, build table, per-build texts / методика, таблица билдов, тексты билдов
- Source archive / исходный архив: [ixray-team/xray-vss-archive](https://github.com/ixray-team/xray-vss-archive)

[![Patreon](https://c5.patreon.com/external/logo/become_a_patron_button.png)](https://www.patreon.com/cw/shibisty)

If this project helps you, consider supporting its development on Patreon ❤️
