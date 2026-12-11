X-Ray 1.0 build 1265 (xrCore 2002-12-17)

[![Patreon](https://c5.patreon.com/external/logo/become_a_patron_button.png)](https://www.patreon.com/cw/shibisty)

Part of the X-Ray renderer museum / часть музея рендеров X-Ray:
[blender-xray](https://github.com/shibisty/blender-xray) — the original X-Ray renderers inside Blender
(оригинальные рендеры X-Ray внутри Blender). Commit messages and tags written with
[claude-commit-changer](https://github.com/shibisty/claude-commit-changer).

## English

Eleven days after build 1254 comes the last DirectX 8 build in the collection: the CS team mode gets start weapons,
ammo purchases and spectators, the AI gets an off-line level graph compiled by xrAI, and weapon state moves to
network events.
**Segment:** build-1254 → 2002-12-17 07:51 UTC, **327 check-ins**: Oles 119, Dima 96, Alexmx 59, Reutsky 47,
Slipch 6.
**Engine:** DirectX 8 (`XR_3DA.exe` imports `d3d8.dll`), the renderer is part of the exe.
**Binaries checked:** `XR_3DA.exe` and `xrCPU_Pipe.dll` linked 2002-12-17 08:04 UTC (`__DATE__` "Dec 17
2002"), `xrGame.dll` 08:06. The exe still contains the two strings removed by the 07:58 check-in, so it was
compiled from the sources as of 07:51, when Visual Studio .NET left a VSS probe file; the checkpoint of the
original table (18:05) was moved there. This build also shows that the commit dates are UTC (see `binaries.md`).

### What appeared in this segment

- **Team game mode "CS"** (Reutsky, Alexmx, Oles): team actor classes `actor_cs_1`/`actor_cs_2`; ammo purchases
  (`GE_ADD_AMMO`, later `GE_WPN_AMMO_ADD`) checked against money and clamped to the weapon limit; start weapons
  per team from `[cs_start_Arms]` in `game_cs.ltx`; weapons kept between rounds; the round also ends when a team
  is wiped out ("ENEMY_quelled"), and the round end is delayed by 10 s; `g_restart`; round time shown as MM:SS.
  **Spectators:** `CSpectator` (`xrSE_Spectator`) is spawned for a killed player, with four cameras (first eye,
  look-at, free look, free fly) that follow living team members.
- **Networking** (Oles): weapon state travels as `GE_WPN_STATE_CHANGE` events instead of update packets, and
  server entities receive events (`xrServerEntity::OnEvent`); entities of a leaving client migrate to another
  client (`SelectBestClientToMigrateTo` with `bForceAnother`) and a CS player's items are dropped; children of a
  destroyed object are destroyed with it; player ping in the game state; 64 time-sync samples; the demo console
  commands move to xrGame.
- **AI** (Dima): an off-line **level graph** compiled by xrAI (`-g`, `xrGraph.cpp`) from the AI points and
  respawn points of `level.game`, with edges by A* path distance, six worker threads, a connectivity check and
  redundant-edge removal, saved as `level.graph` with a compressed vertex table and loaded and drawn by
  `CAI_Space`; a templated A* search (`CAStarSearch`, `AI_qPath.cpp`); a first **dog** AI (`CAI_Dog`); rats and
  zombies check the AI map edge (`bfCheckIfOutsideAIMap`); an "Evaluation Function Constructor" tool (`efc`) for
  the AI evaluation functions.
- **Engine:** "Mixed" build configurations for `XR_3DA`, `xrCPU_Pipe` and `xrGame`; model blenders
  `CBlender_Model_EbB` ("env^base") and an implicit `CBlender_BmmD`; `CGameFont` with per-string alignment,
  `CurrentHeight()` and characters above 127 indexed as u8; actor footstep and landing sounds positioned every
  frame; detail texturing and LOD distance retuned (Oles, Alexmx).

## Русский

Через одиннадцать дней после билда 1254 — последний билд на DirectX 8 в коллекции: командный режим CS получает
стартовое оружие, покупку патронов и наблюдателей, AI — предварительно собираемый xrAI граф уровня, а состояние
оружия передаётся сетевыми событиями.
**Сегмент:** build-1254 → 2002-12-17 07:51 UTC, **327 check-in'ов**: Oles 119, Dima 96, Alexmx 59, Reutsky 47,
Slipch 6.
**Движок:** DirectX 8 (`XR_3DA.exe` импортирует `d3d8.dll`), рендер внутри exe.
**Сверено с бинарниками:** `XR_3DA.exe` и `xrCPU_Pipe.dll` слинкованы 2002-12-17 в 08:04 UTC (`__DATE__`
"Dec 17 2002"), `xrGame.dll` в 08:06. В exe остались обе строки, удалённые check-in'ом 07:58, значит, он
собран из исходников на 07:51, когда Visual Studio .NET оставила служебный файл VSS; контрольная точка исходной
таблицы (18:05) перенесена туда. Этот же билд показывает, что даты коммитов — UTC (см. `binaries.md`).

### Что появилось в этом сегменте

- **Командный режим «CS»** (Reutsky, Alexmx, Oles): классы актёров по командам `actor_cs_1`/`actor_cs_2`;
  покупка патронов (`GE_ADD_AMMO`, позже `GE_WPN_AMMO_ADD`) с проверкой денег и ограничением по лимиту оружия;
  стартовое оружие по командам из `[cs_start_Arms]` в `game_cs.ltx`; сохранение оружия между раундами; раунд
  заканчивается и при уничтожении команды («ENEMY_quelled»), а конец раунда наступает с задержкой 10 с;
  `g_restart`; время раунда на экране в виде ММ:СС. **Наблюдатели:** для убитого игрока спаунится `CSpectator`
  (`xrSE_Spectator`) с четырьмя камерами (от глаз, взгляд на цель, свободный обзор, свободный полёт), следящими
  за живыми членами команды.
- **Сеть** (Oles): состояние оружия передаётся событиями `GE_WPN_STATE_CHANGE` вместо пакетов обновления,
  серверные сущности получают события (`xrServerEntity::OnEvent`); сущности ушедшего клиента мигрируют к другому
  клиенту (`SelectBestClientToMigrateTo` с `bForceAnother`), а предметы игрока CS выбрасываются; дочерние
  объекты удаляются вместе с родителем; пинг игрока в состоянии игры; 64 выборки синхронизации времени;
  консольные команды демо перенесены в xrGame.
- **AI** (Dima): **граф уровня**, собираемый xrAI заранее (`-g`, `xrGraph.cpp`) из AI-точек и точек респауна
  `level.game`, с рёбрами по длине пути A*, шестью рабочими потоками, проверкой связности и удалением лишних
  рёбер, сохраняемый в `level.graph` со сжатой таблицей вершин и загружаемый и рисуемый `CAI_Space`; шаблонный
  поиск A* (`CAStarSearch`, `AI_qPath.cpp`); первый AI **собаки** (`CAI_Dog`); крысы и зомби проверяют край
  AI-карты (`bfCheckIfOutsideAIMap`); инструмент «Evaluation Function Constructor» (`efc`) для функций оценки AI.
- **Движок:** конфигурации сборки «Mixed» для `XR_3DA`, `xrCPU_Pipe` и `xrGame`; блендеры моделей
  `CBlender_Model_EbB` («env^base») и неявный `CBlender_BmmD`; `CGameFont` с выравниванием для каждой строки,
  `CurrentHeight()` и индексацией символов выше 127 как u8; звуки шагов и приземления актёра позиционируются
  каждый кадр; перенастроены детальное текстурирование и дистанция LOD (Oles, Alexmx).

---

## Links / Ссылки

- [blender-xray](https://github.com/shibisty/blender-xray): X-Ray renderer museum in Blender / музей рендеров X-Ray в Blender
- [claude-commit-changer](https://github.com/shibisty/claude-commit-changer): the tool used to rewrite the commit messages / инструмент, которым переписаны сообщения коммитов
- [museum-notes](https://github.com/shibisty/xray-vss-archive/tree/museum-notes): method, build table, per-build texts / методика, таблица билдов, тексты билдов
- Source archive / исходный архив: [ixray-team/xray-vss-archive](https://github.com/ixray-team/xray-vss-archive)

[![Patreon](https://c5.patreon.com/external/logo/become_a_patron_button.png)](https://www.patreon.com/cw/shibisty)

If this project helps you, consider supporting its development on Patreon ❤️
