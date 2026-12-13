X-Ray 1.0 build 2604 (xrCore 2006-08-18)

[![Patreon](https://c5.patreon.com/external/logo/become_a_patron_button.png)](https://www.patreon.com/cw/shibisty)

Part of the X-Ray renderer museum / часть музея рендеров X-Ray:
[blender-xray](https://github.com/shibisty/blender-xray) — the original X-Ray renderers inside Blender
(оригинальные рендеры X-Ray внутри Blender). Commit messages and tags written with
[claude-commit-changer](https://github.com/shibisty/claude-commit-changer).

## English

Two weeks after build 2590. Most of the engine work goes into the multiplayer buy menu, which Satan, Andy and Mad Max
rebuild to buy ammo, belt items and weapon addons, and into new server classes for magazined weapons and weapons with
grenade launchers. The scripters prune the Escape dialogs, stage the Agroprom doctor scene and a Freedom attack in the
Bar, and add the `l06_rostok_demo` level. Oles lets R2 find lights that touch the camera through a portal, and Mad Max
adds a packet log to `xrNetServer`.
**Segment:** build-2590 → 2006-08-18 14:06 UTC, **148 check-ins**: Satan 26, Mad Max 22, Fangahra 20, Andy 20, Stohe
17, Krondor 14, Koan 10, Dima 8, Alexmx 6, Version 3, Oles 1, Gkhola 1.
**Engine:** DirectX 9, `xrCore.dll`, `xrRender_R1.dll`, `xrRender_R2.dll`, `xrSound.dll`, `xrCDB.dll`,
`xrParticles.dll`, `xrNetServer.dll`, `xrLUA.dll`, `xrXMLParser.dll`, `xrSE_Factory.dll`, `xrCPU_Pipe.dll`, `ode.dll`,
`xrGameSpy.dll`, `theora.dll` (Ogg Theora video), the null device `D3D9-Null.dll`, the dedicated server
`Stalker_net.exe` and `xrStatisticConvert.exe`, with the Ogg Vorbis and OpenAL DLLs.
**Binaries checked:** a 7z with the game binaries in `bin` and the editors and tools in `bins/xray_editors` and
`bins/xray_tools`. `xrSE_Factory` was linked on 2006-08-18 at 12:49 UTC, `xrCore`, `xrCDB`, `xrLUA`, `xrSound` and
`xrParticles` at 14:48, `xrNetServer` at 14:50, `xrRender_R1` and `xrRender_R2` at 14:51 and `xrGame` at 14:59;
`xr_3da.exe` is an older one from 2006-06-30, and an `xrGame_.dll` of 07-21 lies beside it. The tag was moved from
Stohe's 15:24 check-in to Fangahra's 14:06 check-in, the last one before the core link.

### What appeared in this segment

- **Multiplayer buy menu** (Satan, Andy, Mad Max, Dima): ammo and grenades are bought onto the belt, Enter confirms,
  and the new `CUIBuyWnd::Update` enables the ammo buttons only for filled slots; the menu is reset on opening, and
  the client game classes keep one current buy and skin menu. `CUIBagWnd::CreateNewItem` clones bought items,
  `AddonToSlot` and `AttachAddon` handle scopes, silencers and grenade launchers through
  `CSE_ALifeItemWeapon::EWeaponAddonState`, and preset items carry addon bits in the top three bits of their ItemID.
  The outfit icon comes from the actor's visual, `weapons_mp.ltx` gets explicit `class = W_*` entries, and the belt
  shrinks from 16 to 5 slots.
- **Server classes for weapons** (Mad Max, Version, Andy, Dima): `CSE_ALifeItemWeaponMagazined` with the fire mode
  (`m_u8CurFireMode`) becomes the parent of the shotgun, and `CSE_ALifeItemWeaponMagazinedWGL` adds the grenade mode,
  exported to Lua as `cse_alife_item_weapon_magazined_w_gl` in the new `xrServer_Objects_ALife_Items_script3.cpp`.
  `se_item.script` gets `se_weapon_magazined` and `se_weapon_magazined_w_gl`, and `class_registrator.script` moves
  most weapons to them after back-and-forth over the binoculars, the RG-6 and the grenade-mode sync. In the last hour
  the grenade-mode byte moves ahead of the base data in the net packet, and `net_Import` finally switches the mode.
- **Escape, Agroprom and the Bar** (Krondor, Fangahra, Koan, Stohe): Krondor prunes and reorders `dialogs_escape.xml`
  in all three copies, adds Petruha's report to the factory assault and starts the Krot band quest after Seryi dies at
  the Garbage. Fangahra stages the Agroprom doctor wake-up with a sound, a fade and a camera effector, and makes 13
  Freedom chasers in the Bar switch to walkers near the actor; Koan rewrites the Bar dialogs around the arena man,
  adds level 166, `l06_rostok_demo`, and moves the A-Life start time from 16:30 to 05:30. Stohe moves news tips to
  `ui_iconsTotal` icons and lowers pistol hit power.
- **Engine, network and tools** (Oles, Mad Max, Andy, Alexmx, Version): R2's `CRender::Calculate` queries a sphere
  around the camera to add lights that touch it through a portal. `xrNetServer` gets an `INetLog` packet log written
  to `logs\net_cl_log.log`, autosaves store a screenshot, the screenshot key becomes a binding (`kSCREENSHOT`) instead
  of F12, and the `r__detail_*` and `r__d_tree_*` console commands are no longer limited to debug builds. Alexmx adds
  Maya 7.0 export and material plugin projects (`Maya_Export80`, `Maya_Material80`) and fixes face counting in
  `CEditableMesh::Optimize` in every exporter copy.

## Русский

Через две недели после билда 2590. Основная работа над движком уходит в меню покупки мультиплеера, которое Satan, Andy
и Mad Max перестраивают для покупки патронов, предметов на пояс и аддонов оружия, и в новые серверные классы для
магазинного оружия и оружия с подствольником. Скриптеры чистят диалоги Кордона, ставят сцену с доктором на Агропроме и
атаку «Свободы» в Баре и добавляют уровень `l06_rostok_demo`. Oles учит R2 находить источники света, касающиеся камеры
через портал, а Mad Max добавляет в `xrNetServer` журнал пакетов.
**Сегмент:** build-2590 → 2006-08-18 14:06 UTC, **148 check-in'ов**: Satan 26, Mad Max 22, Fangahra 20, Andy 20, Stohe
17, Krondor 14, Koan 10, Dima 8, Alexmx 6, Version 3, Oles 1, Gkhola 1.
**Движок:** DirectX 9, `xrCore.dll`, `xrRender_R1.dll`, `xrRender_R2.dll`, `xrSound.dll`, `xrCDB.dll`,
`xrParticles.dll`, `xrNetServer.dll`, `xrLUA.dll`, `xrXMLParser.dll`, `xrSE_Factory.dll`, `xrCPU_Pipe.dll`, `ode.dll`,
`xrGameSpy.dll`, `theora.dll` (видео Ogg Theora), пустое устройство `D3D9-Null.dll`, выделенный сервер
`Stalker_net.exe` и `xrStatisticConvert.exe`, DLL Ogg Vorbis и OpenAL.
**Сверено с бинарниками:** архив 7z с бинарниками игры в `bin` и редакторами и утилитами в `bins/xray_editors` и
`bins/xray_tools`. `xrSE_Factory` слинкован 2006-08-18 в 12:49 UTC, `xrCore`, `xrCDB`, `xrLUA`, `xrSound` и
`xrParticles` — в 14:48, `xrNetServer` — в 14:50, `xrRender_R1` и `xrRender_R2` — в 14:51, `xrGame` — в 14:59;
`xr_3da.exe` старый, от 2006-06-30, а рядом лежит `xrGame_.dll` от 07-21. Тег перенесён с check-in'а Stohe в 15:24 на
check-in Fangahra в 14:06 — последний перед линковкой ядра.

### Что появилось в этом сегменте

- **Меню покупки мультиплеера** (Satan, Andy, Mad Max, Dima): патроны и гранаты покупаются на пояс, Enter подтверждает
  покупку, новый `CUIBuyWnd::Update` включает кнопки патронов только для занятых слотов; меню сбрасывается при
  открытии, а клиентские игровые классы держат одно текущее меню покупки и выбора скина. `CUIBagWnd::CreateNewItem`
  клонирует купленные предметы, `AddonToSlot` и `AttachAddon` обрабатывают прицелы, глушители и подствольники через
  `CSE_ALifeItemWeapon::EWeaponAddonState`, а предметы пресетов несут биты аддонов в трёх старших битах ItemID. Значок
  костюма берётся из визуала актёра, в `weapons_mp.ltx` появились явные записи `class = W_*`, а пояс сократился с 16
  до 5 слотов.
- **Серверные классы оружия** (Mad Max, Version, Andy, Dima): `CSE_ALifeItemWeaponMagazined` с режимом огня
  (`m_u8CurFireMode`) становится родителем дробовика, а `CSE_ALifeItemWeaponMagazinedWGL` добавляет режим
  подствольника и экспортируется в Lua как `cse_alife_item_weapon_magazined_w_gl` в новом
  `xrServer_Objects_ALife_Items_script3.cpp`. В `se_item.script` появились `se_weapon_magazined` и
  `se_weapon_magazined_w_gl`, и `class_registrator.script` переводит на них большую часть оружия после метаний с
  биноклем, РГ-6 и синхронизацией режима подствольника. В последний час байт режима подствольника переносится в
  сетевом пакете перед данными базового класса, а `net_Import` наконец переключает режим.
- **Кордон, Агропром и Бар** (Krondor, Fangahra, Koan, Stohe): Krondor чистит и переупорядочивает `dialogs_escape.xml`
  во всех трёх копиях, добавляет доклад Петрухи в штурм фабрики и запускает квест банды Крота после гибели Серого на
  Свалке. Fangahra ставит пробуждение доктора на Агропроме со звуком, затемнением и эффектором камеры и заставляет 13
  преследователей «Свободы» в Баре переходить в схему walker рядом с актёром; Koan переписывает диалоги Бара вокруг
  распорядителя арены, добавляет уровень 166 `l06_rostok_demo` и переносит время старта A-Life с 16:30 на 05:30. Stohe
  переводит подсказки новостей на значки `ui_iconsTotal` и снижает урон пистолетов.
- **Движок, сеть и инструменты** (Oles, Mad Max, Andy, Alexmx, Version): `CRender::Calculate` в R2 ищет источники
  света в сфере вокруг камеры и добавляет те, что касаются её через портал. В `xrNetServer` появился журнал пакетов
  `INetLog`, который пишет в `logs\net_cl_log.log`, автосохранения сохраняют скриншот, клавиша скриншота стала
  привязкой (`kSCREENSHOT`) вместо F12, а консольные команды `r__detail_*` и `r__d_tree_*` больше не ограничены
  отладочными сборками. Alexmx добавляет проекты плагинов экспорта и материалов для Maya 7.0 (`Maya_Export80`,
  `Maya_Material80`) и исправляет подсчёт граней в `CEditableMesh::Optimize` во всех копиях экспортёров.

---

## Links / Ссылки

- [blender-xray](https://github.com/shibisty/blender-xray): X-Ray renderer museum in Blender / музей рендеров X-Ray в Blender
- [claude-commit-changer](https://github.com/shibisty/claude-commit-changer): the tool used to rewrite the commit messages / инструмент, которым переписаны сообщения коммитов
- [museum-notes](https://github.com/shibisty/xray-vss-archive/tree/museum-notes): method, build table, per-build texts / методика, таблица билдов, тексты билдов
- Source archive / исходный архив: [ixray-team/xray-vss-archive](https://github.com/ixray-team/xray-vss-archive)

[![Patreon](https://c5.patreon.com/external/logo/become_a_patron_button.png)](https://www.patreon.com/cw/shibisty)

If this project helps you, consider supporting its development on Patreon ❤️
