X-Ray 1.0 build 2590 (xrCore 2006-08-04)

[![Patreon](https://c5.patreon.com/external/logo/become_a_patron_button.png)](https://www.patreon.com/cw/shibisty)

Part of the X-Ray renderer museum / часть музея рендеров X-Ray:
[blender-xray](https://github.com/shibisty/blender-xray) — the original X-Ray renderers inside Blender
(оригинальные рендеры X-Ray внутри Blender). Commit messages and tags written with
[claude-commit-changer](https://github.com/shibisty/claude-commit-changer).

## English

Two days after build 2588. A short segment of quest scripting and multiplayer interface work: Krondor reworks the
Escape dialogs and the Dark Valley lab, Fangahra adds the Yantar scientist quest, and Satan teaches the multiplayer
buy window to highlight ammo and show item ranks. Andy, Mad Max and Version make small fixes to wounds, the crosshair,
weapon saves and the change-level window.
**Segment:** build-2588 → 2006-08-04 10:27 UTC, **24 check-ins**: Fangahra 6, Krondor 5, Satan 4, Andy 4, Version 2,
Stohe 2, Mad Max 1.
**Engine:** DirectX 9, `xrCore.dll`, `xrRender_R1.dll`, `xrRender_R2.dll`, `xrSound.dll`, `xrCDB.dll`,
`xrParticles.dll`, `xrNetServer.dll`, `xrLUA.dll`, `xrXMLParser.dll`, `xrSE_Factory.dll`, `xrCPU_Pipe.dll`, `ode.dll`,
`xrGameSpy.dll`, `theora.dll` (Ogg Theora video), the null device `D3D9-Null.dll`, the dedicated server
`Stalker_net.exe` and `xrStatisticConvert.exe`, with the Ogg Vorbis and OpenAL DLLs.
**Binaries checked:** there is no archive of build 2590 in the collection, but the archive of build 2588 holds an
`xrGame.dll` linked on 2006-08-04 at 11:31 UTC, two days after the rest of that build (core 2006-08-02 13:53). Its
date matches build 2590, so the tag is Stohe's 10:27 check-in, the last one before 11:31; it was moved there from
Satan's 12:51 check-in. This `xrGame.dll` contains Satan's and Andy's 08-02 13:36 and 13:44 changes.

### What appeared in this segment

- **Multiplayer buy window** (Satan, Version): after a purchase `CUIBuyWnd::AfterBuy` switches the tab, and
  `mp_ranks.ltx` limits `infinite_items` to 3. Ammo that fits the weapons in the pistol and rifle slots blinks with
  the `ui_slow_blinking` light animation, and `CRestrictions::GetItemRank` with a rank icon and a blue or green team
  texture shows the item's rank and team. Version comments out the item cleanup in the `CUIBagWnd` destructor.
- **Escape, Dark Valley and Yantar** (Krondor, Fangahra, Andy): Krondor reworks the Escape dialogs, replacing the
  trader's `escape_trader_talk_info` with `escape_trader_talk_level`, adds a `dar_poltergeist_ring` job to the Dark
  Valley lab (`gulag_labx18`) whose deaths give the `dar_ring_spawn*` info portions, and moves the door password tips
  into `darkvalley_tasks.proceed()`, which also gives the `dar_document` info portions for carried documents. Fangahra
  adds the `yantar_help_scientist` dialog and the `yantar_give_quest_artefact` action, and the scientist's quest item
  becomes `af_cristall_flower`.
- **Actor and weapons** (Andy, Mad Max, Version): wounds in `CWound::Incarnation` now heal by a fixed amount instead
  of in proportion to their size, `CHUDManager::SetCrosshairDisp` gets a second, static dispersion (0.02 for the
  actor), and `CWeaponMagazinedWGrenade` saves the grenade magazine size. `CPHUpdateObject` gets a virtual destructor,
  and Version fixes the `MoveAxctor` typo in the change-level window.

## Русский

Через два дня после билда 2588. Короткий сегмент квестовых скриптов и интерфейса мультиплеера: Krondor переделывает
диалоги Кордона и лабораторию Тёмной долины, Fangahra добавляет квест учёного на Янтаре, а Satan учит окно покупки
мультиплеера подсвечивать патроны и показывать ранг предметов. Andy, Mad Max и Version вносят мелкие исправления в
раны, прицел, сохранение оружия и окно смены уровня.
**Сегмент:** build-2588 → 2006-08-04 10:27 UTC, **24 check-in'а**: Fangahra 6, Krondor 5, Satan 4, Andy 4, Version 2,
Stohe 2, Mad Max 1.
**Движок:** DirectX 9, `xrCore.dll`, `xrRender_R1.dll`, `xrRender_R2.dll`, `xrSound.dll`, `xrCDB.dll`,
`xrParticles.dll`, `xrNetServer.dll`, `xrLUA.dll`, `xrXMLParser.dll`, `xrSE_Factory.dll`, `xrCPU_Pipe.dll`, `ode.dll`,
`xrGameSpy.dll`, `theora.dll` (видео Ogg Theora), пустое устройство `D3D9-Null.dll`, выделенный сервер
`Stalker_net.exe` и `xrStatisticConvert.exe`, DLL Ogg Vorbis и OpenAL.
**Сверено с бинарниками:** архива билда 2590 в коллекции нет, но в архиве билда 2588 лежит `xrGame.dll`, слинкованный
2006-08-04 в 11:31 UTC, через два дня после остального билда (ядро — 2006-08-02 13:53). Его дата совпадает с билдом
2590, поэтому тег стоит на check-in'е Stohe в 10:27 — последнем перед 11:31; он перенесён сюда с check-in'а Satan в
12:51. В этом `xrGame.dll` есть изменения Satan и Andy от 08-02 13:36 и 13:44.

### Что появилось в этом сегменте

- **Окно покупки мультиплеера** (Satan, Version): после покупки `CUIBuyWnd::AfterBuy` переключает вкладку, а
  `mp_ranks.ltx` ограничивает `infinite_items` тремя. Патроны к оружию в слотах пистолета и винтовки мигают световой
  анимацией `ui_slow_blinking`, а `CRestrictions::GetItemRank` со значком ранга и синей или зелёной текстурой команды
  показывает ранг и команду предмета. Version закомментировал очистку предметов в деструкторе `CUIBagWnd`.
- **Кордон, Тёмная долина и Янтарь** (Krondor, Fangahra, Andy): Krondor переделывает диалоги Кордона, заменив
  `escape_trader_talk_info` торговца на `escape_trader_talk_level`, добавляет в лабораторию Тёмной долины
  (`gulag_labx18`) работу `dar_poltergeist_ring`, гибель монстров которой выдаёт info-порции `dar_ring_spawn*`, и
  переносит подсказки с паролями дверей в `darkvalley_tasks.proceed()`, которая также выдаёт info-порции
  `dar_document` за найденные документы. Fangahra добавляет диалог `yantar_help_scientist` и действие
  `yantar_give_quest_artefact`, а квестовым предметом учёного становится `af_cristall_flower`.
- **Актёр и оружие** (Andy, Mad Max, Version): раны в `CWound::Incarnation` теперь заживают на постоянную величину, а
  не пропорционально своему размеру, `CHUDManager::SetCrosshairDisp` получил второй, статический разброс (0.02 для
  актёра), а `CWeaponMagazinedWGrenade` сохраняет размер магазина гранат. У `CPHUpdateObject` появился виртуальный
  деструктор, Version исправил опечатку `MoveAxctor` в окне смены уровня.

---

## Links / Ссылки

- [blender-xray](https://github.com/shibisty/blender-xray): X-Ray renderer museum in Blender / музей рендеров X-Ray в Blender
- [claude-commit-changer](https://github.com/shibisty/claude-commit-changer): the tool used to rewrite the commit messages / инструмент, которым переписаны сообщения коммитов
- [museum-notes](https://github.com/shibisty/xray-vss-archive/tree/museum-notes): method, build table, per-build texts / методика, таблица билдов, тексты билдов
- Source archive / исходный архив: [ixray-team/xray-vss-archive](https://github.com/ixray-team/xray-vss-archive)

[![Patreon](https://c5.patreon.com/external/logo/become_a_patron_button.png)](https://www.patreon.com/cw/shibisty)

If this project helps you, consider supporting its development on Patreon ❤️
