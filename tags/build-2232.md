X-Ray 1.0 build 2232 (xrCore 2005-08-11)

[![Patreon](https://c5.patreon.com/external/logo/become_a_patron_button.png)](https://www.patreon.com/cw/shibisty)

Part of the X-Ray renderer museum / часть музея рендеров X-Ray:
[blender-xray](https://github.com/shibisty/blender-xray) — the original X-Ray renderers inside Blender
(оригинальные рендеры X-Ray внутри Blender). Commit messages and tags written with
[claude-commit-changer](https://github.com/shibisty/claude-commit-changer).

## English

Two weeks after build 2217. Multiplayer players gain experience, ranks and money bonuses for kills, and the buy menu
starts to depend on rank. Andy and Alexmx rebuild the PDA map window around an action planner with animated zoom,
while tasks get Lua callbacks, hints and coloured user map spots. Anomaly zones split into weak, average and strong
variants, weapons get inertia and parent dispersion modifiers, and outfits per-bone armour. The writers rework the
dialogs of Garbage, Agroprom, Military and the Bar, and Satan and Alexmx start a new texture tool, `xrTextureList`.
**Segment:** build-2217 → 2005-08-12 07:35 UTC, **1096 check-ins**: Andy 129, Krondor 117, Stohe 98, Sidorovych 85,
Gkhola 71, Haron 70, Chugai 65, Prof 58, Alexmx 57, Satan 47, Jim 38, E1 35, Slipch 34, Mad Max 30, Oles 26, Dima 26,
Mustdie 23, Koan 23, Yuriy 17, Glory 16, Version 13, Shyshkin 8, Lestat 7, Dk 2, Rainbow 1.
**Engine:** DirectX 9, `xrCore.dll`, `xrRender_R1.dll`, `xrRender_R2.dll`, `xrSound.dll`, `xrCDB.dll`,
`xrParticles.dll`, `xrNetServer.dll`, `xrLUA.dll`, `xrXMLParser.dll`, `xrSE_Factory.dll`, `xrCPU_Pipe.dll`,
`ode.dll`, `xrGameSpy.dll`, `theora.dll` (Ogg Theora video), the null device `D3D9-Null.dll`, the dedicated server
`Stalker_net.exe` and `xrStatisticConvert.exe`, with the Ogg Vorbis and OpenAL DLLs; this archive also has the
Borland editor DLLs and the .NET `xrLauncher.dll`.
**Binaries checked:** the archive is a 2024 RAR wrapping a 1.6 GB 7z plus two later fixes, `fix_bar_scene.rar` and
`r2_repair2232.rar`. `xrCore.dll` carries the compile date "Aug 11 2005" (the number 2232), but it and `xrCDB`,
`xrLUA` and `xrSound` were linked on 2005-08-12 at 09:33 UTC, `xrRender_R1`, `xrRender_R2`, `xrCPU_Pipe` and
`XR_3DA.exe` at 09:34, and `xrGame` at 09:43; `log.cpp` was compiled on the 11th and not rebuilt. `XR_3DA.exe`
contains Alexmx's 08-12 07:08 console command `stat_mem_verify`, while Satan's 07:38 `xrGame` change is absent (its
removed assert string is still in the DLL), so the sources were taken between 07:08 and 07:38 on August 12. The tag
was moved forward from Andy's 08-11 15:50 check-in to Stohe's 08-12 07:35 check-in.

### What appeared in this segment

- **Multiplayer ranks and money** (Mad Max, Satan, Gkhola): `game_PlayerState` gains experience (soon a float) and a
  rank, shown as a HUD icon, with five ranks and their thresholds in `mp_ranks.ltx` and per-rank weapon lists. Kills
  in a row pay money and experience from `mp_bonuses.ltx` (`game_base_kill_type.h`), shown by the new
  `CUIMoneyIndicator`. Deathmatch gets a PDA hunt mode (`sv_pda_hunt`). Satan adds a key binding editor to the
  options (`CUIEditKeyBind`, `ui_keybinding.xml`), and the buy menu filters add-ons and follows `rank_for_buymenu`.
- **PDA, tasks and map** (Andy, Alexmx, Krondor): the map window is rebuilt around an action planner
  (`UIMapWndActions`, `CMapActionZoomControl`) with animated and double-click zoom and a highlight-spot tool. Tasks
  get `function_call_complete`/`function_call_fail` Lua functors, a `task_state` script callback that replaces the
  info-portion notifications, map hints, a receive time and blue, green and red user spots. `map_spots.xml` splits
  into per-topic files, and level maps move to `map\map_*` textures with recalculated rects.
- **Engine and tools** (Alexmx, Oles, Satan, Dima): the MFC tool `xrTextureList` with TGA preview and a name filter,
  texture descriptions from a `[texture_desc]` section in `System.ltx`, the `stat_mem_verify` console command and
  stricter `xrCompress`. `ISound::stop_emitters()` runs on disconnect, wind gusts come from ambient effects, R1 gates
  static and dynamic scene traversal by `rsDrawStatic`/`rsDrawDynamic`, and shot lights cast shadows only on R2.
  Lua gets `iterate_sounds`, `play_no_feedback` and particle objects (`script_particles.cpp`).
- **Skeletons, physics and vehicles** (Alexmx, Version, Slipch, Yuriy): `ExportSkeleton` writes breakable-bone part
  groups, checked by `CKinematics::LL_Validate()`, and `CPHShell::ClearBreakInfo` frees fracture data. `CCar` gets
  `power_neutral_factor`, an engine sound state machine with start and stop sounds and a reduced hit impulse. The
  ZAZ is retuned many times and its wreck breaks into six parts.
- **AI** (Dima, Stohe, Jim, Koan): space restrictions switch to `Fsphere` with a bounding-sphere early-out, and
  `connectivity_test.cpp` benchmarks `CAStar` on a 1024x1024 grid. `xr_danger.script` gets per-type ignore
  distances, the restrictor scheme `sr_danger.script` appears, and sniper aim time grows with distance. The burer
  gets gravi and tele strike blocks and an indoor telekinesis attack, and the rat hits through `GE_HIT` packets.
- **Weapons, outfits and zones** (Prof, Mad Max, Glory, Gkhola): a ballistics pass adds `control_inertion_factor`,
  `CWeapon` reads parent dispersion modifiers (`PDM_*`), and outfits get per-bone armour in `outfit.ltx`. Glory adds
  the G36 (`[wpn_g36]`). Anomaly zones get weak, average, strong and killing sections built on ltx inheritance and
  tuned by Gkhola in about 20 check-ins.
- **Story** (Haron, Krondor, Sidorovych, Stohe, Chugai, E1, Lestat): Haron scripts the Dark Valley escort quest,
  Krondor the Garbage bandit posts and fake map spots, Stohe the Bar arena and the Dolg dialogs, and Sidorovych
  rewrites `dialogs_military.xml` and the Military tasks. Agroprom gets factory helicopters, and the `game.ltx` level
  list moves from `*_ai` test levels to the full Agroprom, Dark Valley and Military, with new music track lists.

## Русский

Две недели после билда 2217. Игроки мультиплеера получают опыт, звания и денежные бонусы за убийства, а меню
покупки начинает зависеть от звания. Andy и Alexmx перестраивают окно карты КПК вокруг планировщика действий с
анимированным масштабом, а задания получают обратные вызовы Lua, подсказки и цветные пользовательские метки. Аномалии
разделены на слабые, средние и сильные, у оружия появились инерция и модификаторы разброса владельца, у костюмов —
броня по костям. Сценаристы переписывают диалоги Свалки, Агропрома, Военных складов и Бара, а Satan и Alexmx
начинают новый инструмент для текстур `xrTextureList`.
**Сегмент:** build-2217 → 2005-08-12 07:35 UTC, **1096 check-in'ов**: Andy 129, Krondor 117, Stohe 98,
Sidorovych 85, Gkhola 71, Haron 70, Chugai 65, Prof 58, Alexmx 57, Satan 47, Jim 38, E1 35, Slipch 34, Mad Max 30,
Oles 26, Dima 26, Mustdie 23, Koan 23, Yuriy 17, Glory 16, Version 13, Shyshkin 8, Lestat 7, Dk 2, Rainbow 1.
**Движок:** DirectX 9, `xrCore.dll`, `xrRender_R1.dll`, `xrRender_R2.dll`, `xrSound.dll`, `xrCDB.dll`,
`xrParticles.dll`, `xrNetServer.dll`, `xrLUA.dll`, `xrXMLParser.dll`, `xrSE_Factory.dll`, `xrCPU_Pipe.dll`,
`ode.dll`, `xrGameSpy.dll`, `theora.dll` (видео Ogg Theora), пустое устройство `D3D9-Null.dll`, выделенный сервер
`Stalker_net.exe` и `xrStatisticConvert.exe`, DLL Ogg Vorbis и OpenAL; в этом архиве есть также DLL редакторов на
Borland и `xrLauncher.dll` на .NET.
**Сверено с бинарниками:** архив — RAR 2024 года, внутри которого 7z на 1,6 ГБ и два более поздних исправления,
`fix_bar_scene.rar` и `r2_repair2232.rar`. В `xrCore.dll` записана дата компиляции «Aug 11 2005» (отсюда номер
2232), но он вместе с `xrCDB`, `xrLUA` и `xrSound` слинкован 2005-08-12 в 09:33 UTC, `xrRender_R1`, `xrRender_R2`,
`xrCPU_Pipe` и `XR_3DA.exe` — в 09:34, `xrGame` — в 09:43; `log.cpp` скомпилирован 11-го и не пересобирался. В
`XR_3DA.exe` есть консольная команда `stat_mem_verify` из check-in'а Alexmx от 08-12 07:08, а правки Satan в
`xrGame` от 07:38 нет (удалённая в ней строка assert всё ещё в DLL), значит исходники взяты 12 августа между 07:08 и
07:38. Тег перенесён вперёд с check-in'а Andy от 08-11 15:50 на check-in Stohe от 08-12 07:35.

### Что появилось в этом сегменте

- **Звания и деньги в мультиплеере** (Mad Max, Satan, Gkhola): `game_PlayerState` получил опыт (вскоре дробный) и
  звание, которое показывает значок в HUD; пять званий с порогами и списками оружия по званиям описаны в
  `mp_ranks.ltx`. Серии убийств приносят деньги и опыт по `mp_bonuses.ltx` (`game_base_kill_type.h`), их
  показывает новый `CUIMoneyIndicator`. В deathmatch появился режим охоты за КПК (`sv_pda_hunt`). Satan добавил в
  настройки редактор клавиш (`CUIEditKeyBind`, `ui_keybinding.xml`), а меню покупки фильтрует аддоны и учитывает
  `rank_for_buymenu`.
- **КПК, задания и карта** (Andy, Alexmx, Krondor): окно карты перестроено вокруг планировщика действий
  (`UIMapWndActions`, `CMapActionZoomControl`) с анимированным масштабом, масштабом по двойному щелчку и
  инструментом подсветки метки. Задания получили функторы Lua `function_call_complete`/`function_call_fail`,
  обратный вызов скриптов `task_state` вместо уведомлений через инфопорции, подсказки на карте, время получения и
  синие, зелёные и красные пользовательские метки. `map_spots.xml` разделён на файлы по темам, а карты уровней
  переехали на текстуры `map\map_*` с пересчитанными прямоугольниками.
- **Движок и инструменты** (Alexmx, Oles, Satan, Dima): MFC-инструмент `xrTextureList` с просмотром TGA и фильтром
  по имени, описания текстур из секции `[texture_desc]` в `System.ltx`, консольная команда `stat_mem_verify` и
  более строгий `xrCompress`. `ISound::stop_emitters()` вызывается при отключении, порывы ветра берутся из фоновых
  эффектов, R1 включает обход статической и динамической сцены по `rsDrawStatic`/`rsDrawDynamic`, а свет от
  выстрела отбрасывает тени только в R2. В Lua появились `iterate_sounds`, `play_no_feedback` и объекты частиц
  (`script_particles.cpp`).
- **Скелеты, физика и техника** (Alexmx, Version, Slipch, Yuriy): `ExportSkeleton` записывает группы ломаемых
  костей, которые проверяет `CKinematics::LL_Validate()`, а `CPHShell::ClearBreakInfo` освобождает данные о
  разрушении. `CCar` получил `power_neutral_factor`, машину состояний звука двигателя со звуками запуска и остановки
  и уменьшенный импульс от попаданий. ЗАЗ много раз перенастроен, а его обломки разлетаются на шесть частей.
- **ИИ** (Dima, Stohe, Jim, Koan): ограничения пространства перешли на `Fsphere` с ранним отсечением по
  ограничивающей сфере, а `connectivity_test.cpp` замеряет `CAStar` на сетке 1024x1024. `xr_danger.script` получил
  дистанции игнорирования по типам опасности, появилась схема рестрикторов `sr_danger.script`, а время прицеливания
  снайпера растёт с дистанцией. Бюрер получил блоки параметров гравитационного и телекинетического удара и атаку
  телекинезом в помещениях, а крыса бьёт через пакеты `GE_HIT`.
- **Оружие, костюмы и аномалии** (Prof, Mad Max, Glory, Gkhola): проход по баллистике добавил
  `control_inertion_factor`, `CWeapon` читает модификаторы разброса владельца (`PDM_*`), а костюмы получили броню
  по костям в `outfit.ltx`. Glory добавил G36 (`[wpn_g36]`). Аномалии получили слабые, средние, сильные и
  смертельные секции на наследовании ltx, которые Gkhola настроил примерно за 20 check-in'ов.
- **Сюжет** (Haron, Krondor, Sidorovych, Stohe, Chugai, E1, Lestat): Haron пишет квест сопровождения в Тёмной
  долине, Krondor — посты бандитов и ложные метки на Свалке, Stohe — арену и диалоги Долга в Баре, а Sidorovych
  переписывает `dialogs_military.xml` и задания Военных складов. На Агропроме появились вертолёты у завода, а список
  уровней в `game.ltx` перешёл с тестовых `*_ai` на полные Агропром, Тёмную долину и Военные склады с новыми
  списками музыки.

---

## Links / Ссылки

- [blender-xray](https://github.com/shibisty/blender-xray): X-Ray renderer museum in Blender / музей рендеров X-Ray в Blender
- [claude-commit-changer](https://github.com/shibisty/claude-commit-changer): the tool used to rewrite the commit messages / инструмент, которым переписаны сообщения коммитов
- [museum-notes](https://github.com/shibisty/xray-vss-archive/tree/museum-notes): method, build table, per-build texts / методика, таблица билдов, тексты билдов
- Source archive / исходный архив: [ixray-team/xray-vss-archive](https://github.com/ixray-team/xray-vss-archive)

[![Patreon](https://c5.patreon.com/external/logo/become_a_patron_button.png)](https://www.patreon.com/cw/shibisty)

If this project helps you, consider supporting its development on Patreon ❤️
