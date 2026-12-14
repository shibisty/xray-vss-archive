X-Ray 1.0 patch 1.0003 (content as of 2007-05-07)

[![Patreon](https://c5.patreon.com/external/logo/become_a_patron_button.png)](https://www.patreon.com/cw/shibisty)

Part of the X-Ray renderer museum / часть музея рендеров X-Ray:
[blender-xray](https://github.com/shibisty/blender-xray) — the original X-Ray renderers inside Blender
(оригинальные рендеры X-Ray внутри Blender). Commit messages and tags written with
[claude-commit-changer](https://github.com/shibisty/claude-commit-changer).

## English

The patch 1.0003 of 8 May 2007 (`stk-ww-1-3.exe`, Inno Setup 5.1.10, applied on top of 1.0001). Like 1.0001 it is not a build of the collection but a patch installer, and this time it carries only binary
diffs: `gamedata.dbb.bdd` and diffs for `XR_3DA.exe`, the dedicated server and 14 engine DLLs. The release notes list
a demo record and playback of the camera (`demo_record`, `demo_play`) for benchmarks, binaries linked as Large Address
Aware (3 GB of address space), fixes of the game-version check and of a freeze when connecting to a server of another
version, and a crash on the numeric keypad in some localized versions; saves of 1.0001 work with 1.0003.
**The tag does not mean that everything before it is in the patch.** 1.0003 was assembled selectively: of the 14
check-ins of this segment, 10 are in the patch and 4 are not:

| Check-in | Date (UTC) | Change | In 1.0003 |
|---|---|---|---|
| `9ac118c381` | 04-02 08:10 | `trade_freedom.ltx`: malformed price fixed | yes |
| `6b235c9704`, `3dee8bf0f3` | 04-02 08:12, 08:16 | `se_respawn.script`: respawn radius and delays (the later version) | yes |
| `d78f786ebe` | 04-02 08:14 | creature configs: `going_speed` 5.0 → 2.0 | yes |
| `2703f7f14c` | 04-05 07:20 | `System.ltx`: grass swing in `[details]` (Gray_wolf) | **no** |
| `ce9406a797` | 04-07 11:00 | `xr_logic.script`: sound group of `kamp` sections | yes |
| `756dfe0ffc` | 04-07 11:40 | `se_zones.script`: `_G.alife` checks | yes |
| `48c8a6be59` | 04-13 07:48 | `rspec_minimum.ltx`: `r1_dlights` on | yes |
| `b2051a94a8` | 04-18 12:02 | `xr_effects.script`: spawn condition of the Yantar guide | yes |
| `60b9179b92` | 04-19 04:05 | `trade_character_16.xml`: narrower icon | yes |
| `f1d8666db6` | 04-20 10:52 | `message_box.xml`: smaller font | **no** |
| `5edc0e518a` | 04-23 08:06 | `w_f1.ltx`: hand attach keys removed | **no** |
| `6e82d0c856` | 04-24 07:04 | bulk cleanup of weapon and item configs | **no** |
| `1cfb46024a` | 05-07 07:05 | `w_binoc.ltx`: binoculars HUD position | yes |

**Segment:** build-2947-patch1 → 2007-05-07 07:05 UTC, **14 check-ins**: Stohe 7, Andy 4, Gray_wolf 1, Fangahra 1,
Dima 1. By month: April 13, May 1.
**Engine:** as in build 2947, patched by binary diffs whose sources are not in the archive.
**Binaries checked:** the installer, unpacked without running it; its patch files are dated 8 May 2007 15:43 UTC.
The `.bdd` files turned out to be bsdiff 4.0 with the magic `BSDIFF40` renamed to `DELTABIN` (three bzip2 blocks:
control, difference, extra). Applied with our own script (`tools/deltabin.py`, checked first on the DLL diffs of
1.0001: `ode.dll`, `xrSound.dll` and `xrCore.dll` of 1.0000 become exactly the 1.0001 files listed in the patch's
`changeset.lst`), `gamedata.dbb.bdd` turns the `gamedata.dbb` of 1.0001 into a file of 28 670 771 bytes with the MD5
`ca7e8864…` that the 1.0003 `changeset.lst` expects. Configs and scripts in it are uncompressed, and `.dbb` holds only
files changed since 1.0000, so a byte-exact search of every version of the files changed after 1.0001 is decisive:
the versions above marked "yes" are there, the four marked "no" are not (their files are in the 1.0001 versions), and
the next check-in, `w_rg6.ltx` of 8 May 13:26 UTC, is not there either. The tag is the last check-in found in the
patch, the binoculars of 7 May.

## Русский

Патч 1.0003 от 8 мая 2007 года (`stk-ww-1-3.exe`, Inno Setup 5.1.10, ставится поверх 1.0001). Как и 1.0001, это не билд коллекции, а установщик патча, и на этот раз в нём только бинарные диффы:
`gamedata.dbb.bdd` и диффы для `XR_3DA.exe`, выделенного сервера и 14 DLL движка. В списке изменений: запись и
воспроизведение пролёта камеры (`demo_record`, `demo_play`) для бенчмарков, сборка бинарников с флагом Large Address
Aware (3 ГБ адресного пространства), исправления проверки версии игры и зависания при подключении к серверу другой
версии, вылет на цифровой клавиатуре в некоторых локализациях; сохранения 1.0001 работают в 1.0003.
**Тег не означает, что в патч вошло всё до него.** 1.0003 собран выборочно: из 14 чекинов этого сегмента в патче 10,
а 4 нет:

| Чекин | Дата (UTC) | Изменение | В 1.0003 |
|---|---|---|---|
| `9ac118c381` | 04-02 08:10 | `trade_freedom.ltx`: исправлена испорченная цена | да |
| `6b235c9704`, `3dee8bf0f3` | 04-02 08:12, 08:16 | `se_respawn.script`: радиус и задержки респавна (поздняя версия) | да |
| `d78f786ebe` | 04-02 08:14 | конфиги монстров: `going_speed` 5.0 → 2.0 | да |
| `2703f7f14c` | 04-05 07:20 | `System.ltx`: качание травы в `[details]` (Gray_wolf) | **нет** |
| `ce9406a797` | 04-07 11:00 | `xr_logic.script`: звуковая группа секций `kamp` | да |
| `756dfe0ffc` | 04-07 11:40 | `se_zones.script`: проверки `_G.alife` | да |
| `48c8a6be59` | 04-13 07:48 | `rspec_minimum.ltx`: включены `r1_dlights` | да |
| `b2051a94a8` | 04-18 12:02 | `xr_effects.script`: условие появления проводника на Янтаре | да |
| `60b9179b92` | 04-19 04:05 | `trade_character_16.xml`: узкая иконка | да |
| `f1d8666db6` | 04-20 10:52 | `message_box.xml`: шрифт меньше | **нет** |
| `5edc0e518a` | 04-23 08:06 | `w_f1.ltx`: убраны ключи крепления к руке | **нет** |
| `6e82d0c856` | 04-24 07:04 | большая чистка конфигов оружия и предметов | **нет** |
| `1cfb46024a` | 05-07 07:05 | `w_binoc.ltx`: положение бинокля в HUD | да |

**Сегмент:** build-2947-patch1 → 2007-05-07 07:05 UTC, **14 чекинов**: Stohe 7, Andy 4, Gray_wolf 1, Fangahra 1,
Dima 1. По месяцам: апрель 13, май 1.
**Движок:** как в билде 2947, с бинарными диффами, исходников которых в архиве нет.
**Проверено по бинарникам:** установщик распакован без запуска; файлы патча датированы 8 мая 2007, 15:43 UTC.
Файлы `.bdd` оказались форматом bsdiff 4.0 с сигнатурой `BSDIFF40`, переименованной в `DELTABIN` (три блока bzip2:
команды, разности, вставки). Нашим скриптом (`tools/deltabin.py`; сначала проверен на диффах DLL из 1.0001: `ode.dll`,
`xrSound.dll` и `xrCore.dll` версии 1.0000 превращаются ровно в файлы 1.0001 из `changeset.lst` патча)
`gamedata.dbb.bdd` превращает `gamedata.dbb` версии 1.0001 в файл размером 28 670 771 байт с MD5 `ca7e8864…`, который
ожидает `changeset.lst` патча 1.0003. Конфиги и скрипты в нём не сжаты, а в `.dbb` лежат только файлы, изменённые
после 1.0000, поэтому побайтовый поиск всех версий файлов, изменённых после 1.0001, даёт однозначный ответ: версии с
пометкой «да» там есть, четырёх с пометкой «нет» нет (их файлы в версиях 1.0001), нет и следующего чекина —
`w_rg6.ltx` от 8 мая 13:26 UTC. Тег стоит на последнем найденном в патче чекине — бинокле 7 мая.

---

## Links / Ссылки

- [blender-xray](https://github.com/shibisty/blender-xray): X-Ray renderer museum in Blender / музей рендеров X-Ray в Blender
- [claude-commit-changer](https://github.com/shibisty/claude-commit-changer): the tool used to rewrite the commit messages / инструмент, которым переписаны сообщения коммитов
- [museum-notes](https://github.com/shibisty/xray-vss-archive/tree/museum-notes): method, build table, per-build texts / методика, таблица билдов, тексты билдов
- Source archive / исходный архив: [ixray-team/xray-vss-archive](https://github.com/ixray-team/xray-vss-archive)

[![Patreon](https://c5.patreon.com/external/logo/become_a_patron_button.png)](https://www.patreon.com/cw/shibisty)

If this project helps you, consider supporting its development on Patreon ❤️
