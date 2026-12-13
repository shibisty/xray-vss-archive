X-Ray 1.0 build 2607 (xrCore 2006-08-21)

[![Patreon](https://c5.patreon.com/external/logo/become_a_patron_button.png)](https://www.patreon.com/cw/shibisty)

Part of the X-Ray renderer museum / часть музея рендеров X-Ray:
[blender-xray](https://github.com/shibisty/blender-xray) — the original X-Ray renderers inside Blender
(оригинальные рендеры X-Ray внутри Blender). Commit messages and tags written with
[claude-commit-changer](https://github.com/shibisty/claude-commit-changer).

## English

Three days after build 2604. Half of the check-ins are Yuriy's: on Saturday, 19 August, he cycles `weather_test.ltx`
through about two dozen test presets and carries the results into `weather_default.ltx`. Fangahra and Stohe continue
the Kruglov scenes in the Rostok bar with PDA tips and an end-logo movie, the string table switches to English, and
Satan teaches the multiplayer buy menu to buy and price-check weapon addons.
**Segment:** build-2604 → 2006-08-21 15:01 UTC, **139 check-ins**: Yuriy 71, Fangahra 23, Stohe 14, Satan 12, Mad Max
6, Dima 6, Storm 2, Oles 2, Koan 2, Andy 1.
**Engine:** DirectX 9, `xrCore.dll`, `xrRender_R1.dll`, `xrRender_R2.dll`, `xrSound.dll`, `xrCDB.dll`,
`xrParticles.dll`, `xrNetServer.dll`, `xrLUA.dll`, `xrXMLParser.dll`, `xrSE_Factory.dll`, `xrCPU_Pipe.dll`, `ode.dll`,
`xrGameSpy.dll`, `theora.dll` (Ogg Theora video), the null device `D3D9-Null.dll`, the dedicated server
`Stalker_net.exe` and `xrStatisticConvert.exe`, with the Ogg Vorbis and OpenAL DLLs.
**Binaries checked:** the new build is in `bins/mixed` (a "Mixed" configuration): `xrCore`, `xrCDB`, `xrLUA`,
`xrSound`, `xrParticles` and `xrNetServer` were linked on 2006-08-21 at 15:57 UTC, `xr_3da.exe` at 15:58,
`xrSE_Factory` at 15:59, `xrRender_R2` at 16:00, `xrRender_R1` at 16:01 and `xrGame` at 16:08; `bin` holds the build
2604 binaries and a 06-30 backup. Oles's 14:38 `r2_gloss_factor` console variable is present, and Stohe's 15:01
check-in, the last one before the core link, stays the tag.

### What appeared in this segment

- **Weather** (Yuriy): on 08-19 `weather_test.ltx` goes through presets ;01 to ;24 (night, sunrise, fog, rain and
  storm, evening and dusk) with new sky cubes and fog, hemi and sun colours, and the tuned values are copied into
  `weather_default.ltx`. `environment.ltx` flips its default between `sect_default_weather` and
  `sect_test;sect_default_weather` in all three config copies. On 08-21 the cloud scale in `clouds_color` becomes 1.7
  in ten sections and `fog_density` 0.9 in six.
- **Rostok bar** (Fangahra, Stohe, Storm): Freedom snipers switch to walkers near the actor
  (`rostok_dist_to_actor_le(35)`), only the actor's kill of the killer counts, and Kruglov gets a hand radio and PDA
  tips with voice; Stohe's `send_tip_sound` effect is soon inlined by Fangahra. Stohe adds the `end_logo` sequence to
  `ui_movies.xml` (`intro_thq` and `intro_gsc` videos, then `xr_effects.game_over`), and Fangahra runs it when the
  professor leaves. `System.ltx` switches the string table from rus to eng, Storm rewrites the English Rostok tips,
  and the autosave interval grows from 5 minutes to 1 hour 5 minutes.
- **Multiplayer** (Satan, Mad Max): `CUIBuyWnd` gets `UpdItem`, `UpdAddon` and `CheckAddons`, so scopes, silencers and
  grenade launchers are bought and price-checked, `CanBuyAllItems` checks every slot for the restriction colour, and
  `CUIBagWnd::SellItem` skips items marked with it (0xffff8080). The CD key is masked with x's without focus, knives
  are skipped in `SectionToSlot`, and the skin menu keeps its selection while shown. Deathmatch starting money drops
  from 19500 to 500, and the rank 0 item list is trimmed.
- **Engine** (Oles, Dima, Mad Max, Andy): Oles adds the `r2_gloss_factor` console variable (`ps_r2_gloss_factor`, 0 to
  10, default 1.0), used by `u_diffuse2s` in `r2_types.h`, to both renderers and the editors. Dima renames `toroso` to
  `torso` in the actor's sprint animation and scales the torso blend time by the legs' blend progress, Mad Max
  initialises `light_render` in `CShootingObject`, and Andy draws the camera position in the stats overlay at font
  size 14.

## Русский

Через три дня после билда 2604. Половина check-in'ов принадлежит Yuriy: в субботу, 19 августа, он прогоняет
`weather_test.ltx` через пару десятков тестовых пресетов и переносит результаты в `weather_default.ltx`. Fangahra и
Stohe продолжают сцены с Кругловым в баре на Ростоке, добавляя подсказки в КПК и финальный ролик с логотипами, таблица
строк переключается на английский, а Satan учит меню покупки мультиплеера покупать аддоны оружия и проверять их цену.
**Сегмент:** build-2604 → 2006-08-21 15:01 UTC, **139 check-in'ов**: Yuriy 71, Fangahra 23, Stohe 14, Satan 12, Mad
Max 6, Dima 6, Storm 2, Oles 2, Koan 2, Andy 1.
**Движок:** DirectX 9, `xrCore.dll`, `xrRender_R1.dll`, `xrRender_R2.dll`, `xrSound.dll`, `xrCDB.dll`,
`xrParticles.dll`, `xrNetServer.dll`, `xrLUA.dll`, `xrXMLParser.dll`, `xrSE_Factory.dll`, `xrCPU_Pipe.dll`, `ode.dll`,
`xrGameSpy.dll`, `theora.dll` (видео Ogg Theora), пустое устройство `D3D9-Null.dll`, выделенный сервер
`Stalker_net.exe` и `xrStatisticConvert.exe`, DLL Ogg Vorbis и OpenAL.
**Сверено с бинарниками:** новый билд лежит в `bins/mixed` (конфигурация «Mixed»): `xrCore`, `xrCDB`, `xrLUA`,
`xrSound`, `xrParticles` и `xrNetServer` слинкованы 2006-08-21 в 15:57 UTC, `xr_3da.exe` — в 15:58, `xrSE_Factory` — в
15:59, `xrRender_R2` — в 16:00, `xrRender_R1` — в 16:01, `xrGame` — в 16:08; в `bin` лежат бинарники билда 2604 и
резервная копия от 06-30. Консольная переменная `r2_gloss_factor` от Oles (14:38) присутствует, и тег остаётся на
check-in'е Stohe в 15:01 — последнем перед линковкой ядра.

### Что появилось в этом сегменте

- **Погода** (Yuriy): 08-19 `weather_test.ltx` проходит пресеты с ;01 по ;24 (ночь, рассвет, туман, дождь и гроза,
  вечер и сумерки) с новыми кубами неба и цветами тумана, hemi и солнца, а подобранные значения копируются в
  `weather_default.ltx`. `environment.ltx` во всех трёх копиях конфигов переключает погоду по умолчанию между
  `sect_default_weather` и `sect_test;sect_default_weather`. 08-21 масштаб облаков в `clouds_color` становится 1.7 в
  десяти секциях, а `fog_density` — 0.9 в шести.
- **Бар на Ростоке** (Fangahra, Stohe, Storm): снайперы «Свободы» переходят в схему walker рядом с актёром
  (`rostok_dist_to_actor_le(35)`), засчитывается только убийство киллера актёром, а Круглов получил рацию и озвученные
  подсказки в КПК; эффект `send_tip_sound` от Stohe Fangahra вскоре встраивает в вызовы. Stohe добавляет в
  `ui_movies.xml` последовательность `end_logo` (ролики `intro_thq` и `intro_gsc`, затем `xr_effects.game_over`), а
  Fangahra запускает её при уходе профессора. `System.ltx` переключает таблицу строк с rus на eng, Storm переписывает
  английские подсказки Ростока, а интервал автосохранения вырос с 5 минут до 1 часа 5 минут.
- **Мультиплеер** (Satan, Mad Max): у `CUIBuyWnd` появились `UpdItem`, `UpdAddon` и `CheckAddons`, так что прицелы,
  глушители и подствольники покупаются с проверкой цены, `CanBuyAllItems` проверяет каждый слот на цвет ограничения, а
  `CUIBagWnd::SellItem` пропускает помеченные им предметы (0xffff8080). CD-ключ без фокуса закрывается символами x,
  ножи пропускаются в `SectionToSlot`, меню скинов не сбрасывает выбор, пока открыто. Стартовые деньги в Deathmatch
  снижены с 19500 до 500, список предметов ранга 0 урезан.
- **Движок** (Oles, Dima, Mad Max, Andy): Oles добавляет в оба рендера и редакторы консольную переменную
  `r2_gloss_factor` (`ps_r2_gloss_factor`, от 0 до 10, по умолчанию 1.0), которую использует `u_diffuse2s` в
  `r2_types.h`. Dima переименовывает `toroso` в `torso` в анимации спринта актёра и масштабирует время смешивания
  торса по прогрессу смешивания ног, Mad Max инициализирует `light_render` в `CShootingObject`, а Andy выводит позицию
  камеры в оверлее статистики шрифтом размера 14.

---

## Links / Ссылки

- [blender-xray](https://github.com/shibisty/blender-xray): X-Ray renderer museum in Blender / музей рендеров X-Ray в Blender
- [claude-commit-changer](https://github.com/shibisty/claude-commit-changer): the tool used to rewrite the commit messages / инструмент, которым переписаны сообщения коммитов
- [museum-notes](https://github.com/shibisty/xray-vss-archive/tree/museum-notes): method, build table, per-build texts / методика, таблица билдов, тексты билдов
- Source archive / исходный архив: [ixray-team/xray-vss-archive](https://github.com/ixray-team/xray-vss-archive)

[![Patreon](https://c5.patreon.com/external/logo/become_a_patron_button.png)](https://www.patreon.com/cw/shibisty)

If this project helps you, consider supporting its development on Patreon ❤️
