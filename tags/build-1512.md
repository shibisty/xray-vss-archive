X-Ray 1.0 build 1512 (xrCore 2003-08-21)

[![Patreon](https://c5.patreon.com/external/logo/become_a_patron_button.png)](https://www.patreon.com/cw/shibisty)

Part of the X-Ray renderer museum / часть музея рендеров X-Ray:
[blender-xray](https://github.com/shibisty/blender-xray) — the original X-Ray renderers inside Blender
(оригинальные рендеры X-Ray внутри Blender). Commit messages and tags written with
[claude-commit-changer](https://github.com/shibisty/claude-commit-changer).

## English

Two days after build 1510: a short segment of memory debugging, model-pool clean-up, A-Life combat between
monsters and anomalies, and editor mesh flags.
**Segment:** build-1510 → 2003-08-21 10:49 UTC, **80 check-ins**: Dima 26, Alexmx 16, Oles 11, Dandy 9, Jim 8,
Slipch 4, Koan 4, Andrew 2.
**Engine:** DirectX 9, `xrCore.dll`, `xrRender_R1.dll`, `xrSound.dll`, `xrCDB.dll`, `ParticleDLL.dll`,
`xrCPU_Pipe.dll`, `xrLUA.dll`, `xrXMLParser.dll`.
**Binaries checked:** `XR_3DA.exe` and the engine DLLs were linked on 2003-08-21 11:20–11:26 UTC (`xrCore.dll`
`__DATE__` "Aug 21 2003" = build 1512). The original checkpoint (19:24 UTC) is after the link, so the tag was
moved to the last check-in before it (10:49 UTC). Nothing newer than that is found in the engine binaries.
The archive's `xrGame.dll` is a later relink (2003-08-25) and `xrLUA.dll` is from 31 July; there is no R2 DLL.

### What appeared in this segment

- **Memory:** a `-mem_debug` mode in xrCore fills allocated blocks with `0xCC` and freed pooled blocks with
  `0xCCCCCCCC`.
- **Renderer:** `CModelPool::Discard` and a discard flag on `model_Delete`, so the sky dome is freed instead of
  pooled; constant tables are released through the resource manager.
- **A-Life:** `CSE_ALifeSchedulable` and combat types (monster against monster, monster against anomaly), spawn
  version 39 with anomaly start power, a new zone module, team-based enemy/friend relations and group-aware
  detectors.
- **Monsters:** motion-sequence callbacks and animation control for `CAI_Biting`; stalkers get a PDA inventory
  slot.
- **Editors:** mesh flags (visible, locked, smoothing groups as bit masks), shared animation parameters,
  editor fog fixed to the far plane.

## Русский

Через два дня после билда 1510: короткий сегмент — отладка памяти, очистка пула моделей, бой A-Life между
монстрами и аномалиями, флаги мешей в редакторах.
**Сегмент:** build-1510 → 2003-08-21 10:49 UTC, **80 check-in'ов**: Dima 26, Alexmx 16, Oles 11, Dandy 9, Jim 8,
Slipch 4, Koan 4, Andrew 2.
**Движок:** DirectX 9, `xrCore.dll`, `xrRender_R1.dll`, `xrSound.dll`, `xrCDB.dll`, `ParticleDLL.dll`,
`xrCPU_Pipe.dll`, `xrLUA.dll`, `xrXMLParser.dll`.
**Сверено с бинарниками:** `XR_3DA.exe` и DLL движка слинкованы 2003-08-21 в 11:20–11:26 UTC (`__DATE__` в
`xrCore.dll` "Aug 21 2003" = билд 1512). Исходная контрольная точка (19:24 UTC) позже линковки, поэтому тег
перенесён на последний check-in перед ней (10:49 UTC). Ничего новее в бинарниках движка не найдено.
`xrGame.dll` в архиве пересобран позже (2003-08-25), `xrLUA.dll` — от 31 июля; DLL R2 нет.

### Что появилось в этом сегменте

- **Память:** режим `-mem_debug` в xrCore заполняет выделенные блоки `0xCC`, а освобождённые блоки пулов —
  `0xCCCCCCCC`.
- **Рендер:** `CModelPool::Discard` и флаг сброса в `model_Delete` — небесный купол освобождается, а не
  возвращается в пул; таблицы констант освобождаются через менеджер ресурсов.
- **A-Life:** `CSE_ALifeSchedulable` и типы боя (монстр против монстра, монстр против аномалии), версия спавна 39
  с начальной силой аномалий, новый модуль зон, отношения враг/друг по командам и детекторы с учётом групп.
- **Монстры:** обратные вызовы последовательностей анимаций и управление анимацией у `CAI_Biting`; у сталкеров
  слот инвентаря для PDA.
- **Редакторы:** флаги мешей (видимость, блокировка, группы сглаживания как битовые маски), общие параметры
  анимаций, туман в редакторах исправлен до дальней плоскости.

---

## Links / Ссылки

- [blender-xray](https://github.com/shibisty/blender-xray): X-Ray renderer museum in Blender / музей рендеров X-Ray в Blender
- [claude-commit-changer](https://github.com/shibisty/claude-commit-changer): the tool used to rewrite the commit messages / инструмент, которым переписаны сообщения коммитов
- [museum-notes](https://github.com/shibisty/xray-vss-archive/tree/museum-notes): method, build table, per-build texts / методика, таблица билдов, тексты билдов
- Source archive / исходный архив: [ixray-team/xray-vss-archive](https://github.com/ixray-team/xray-vss-archive)

[![Patreon](https://c5.patreon.com/external/logo/become_a_patron_button.png)](https://www.patreon.com/cw/shibisty)

If this project helps you, consider supporting its development on Patreon ❤️
