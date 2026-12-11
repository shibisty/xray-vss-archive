X-Ray 1.0 build 1917 (xrCore 2004-09-30)

[![Patreon](https://c5.patreon.com/external/logo/become_a_patron_button.png)](https://www.patreon.com/cw/shibisty)

Part of the X-Ray renderer museum / часть музея рендеров X-Ray:
[blender-xray](https://github.com/shibisty/blender-xray) — the original X-Ray renderers inside Blender
(оригинальные рендеры X-Ray внутри Blender). Commit messages and tags written with
[claude-commit-changer](https://github.com/shibisty/claude-commit-changer).

## English

Six days after build 1911. R2 now requires multiple render targets, hardware shadow maps and FP16 filtering and
blending, and drops its fallbacks for older cards. Its options move into one structure, the shadow-map size
becomes configurable, and shader jitter is reworked. Alexmx builds progressive meshes for skeletons from Tom
Forsyth's sliding-window VIPM code. GameSpy CD-key checks and a multiplayer chat window appear, and level
designers get gulag loudspeaker music, walker jobs and NPC dialogs in Lua.
**Segment:** build-1911 → 2004-09-30 14:18 UTC, **448 check-ins**: Lestat 87, Stohe 59, Oles 47, Yuriy 39,
Zmey 27, Dima 27, Alexmx 27, Vortex 22, Dandy 22, Mad Max 21, Slipch 19, Jim 11, Andy 9, Jon 8, Chugai 7, Prof 5,
Glory 5, Sidorovych 3, Koan 3.
**Engine:** DirectX 9, `xrCore.dll`, `xrRender_R1.dll`, `xrRender_R2.dll`, `xrSound.dll`, `xrCDB.dll`,
`xrParticles.dll`, `xrNetServer.dll`, `xrLUA.dll`, `xrXMLParser.dll`, `xrSE_Factory.dll`, `xrCPU_Pipe.dll`,
`ode.dll`, with the Ogg Vorbis and OpenAL DLLs.
**Binaries checked:** the core DLLs (`xrCore`, `xrCDB`, `xrLUA`, `xrSound`) were linked on 2004-09-30 at
14:22 UTC, `XR_3DA.exe` at 14:23, `xrSE_Factory` at 14:25, `xrRender_R1` at 14:33, `ode` at 14:45 and `xrGame` at
14:46. The archive's `xrRender_R2` is from the next day (10-01 17:03). The original checkpoint, Andy's 19:26
check-in, is five hours after the core link, so the tag was moved to Oles's 14:18 check-in, the last one before
14:22. His 11:16–11:26 R2 switches (`-depth16`, `-sjitter`, `-nvstencil`) are in the binaries, and the
`-smap1024` option that his 14:18 check-in removes is gone.

### What appeared in this segment

- **R2 renderer** (Oles): R2 checks the hardware for multiple render targets, D24X8 shadow maps and FP16 filtering
  and blending, and refuses to run without them. The decompress pass and the non-FP16 path are gone. Options are
  gathered in one structure and read when the renderer is created, the shadow-map pool size is set with
  `-smapNNNN`, and `-disasm` dumps compiled shaders. Light passes get jittered shadow sampling (`-sjitter`), and
  spot shadow maps get a one-texel border.
- **Progressive meshes** (Alexmx): Tom Forsyth's sliding-window VIPM code and quadric error metric go into the
  editor tools, and skeleton export builds progressive meshes from them.
- **Multiplayer** (Mad Max, Andy): the GameSpy CD-key SDK is imported and the server challenges clients for a
  key. A chat window with "to all" and "to team" modes appears, though sending is still a stub.
- **Lua and level scripts** (Stohe, Zmey, Jon, Chugai): gulags play loudspeaker music at the blockpost, guard jobs
  become walker jobs with walk and look paths, and a dialog manager lets team members take turns speaking. Zmey
  writes a Russian guide for scripters and a parser for waypoint flags. The script debugger gets bookmarks, word
  completion and a breakpoint list.
- **Game and AI** (Dima, Vortex, Slipch, Jim): space restrictions are reworked again, and about a thousand lines
  of old stalker combat actions are removed. A game news registry and animated map locations appear, and the
  minimap takes its texture from `game.ltx`. Telekinesis is refactored, and drivers get animations for each
  vehicle type.
- **Balance** (Lestat, Yuriy, Prof): monster attacks, camera effects and weapon recoil are tuned in dozens of
  check-ins, and the level list in `game.ltx` is reorganised.

## Русский

Шесть дней после билда 1911. R2 теперь требует нескольких render target'ов, аппаратных карт теней и фильтрации и
смешивания в FP16, а запасные пути для старых карт убраны. Его настройки собраны в одну структуру, размер карт
теней стал настраиваемым, а джиттер в шейдерах переделан. Alexmx строит прогрессивные меши для скелетов на основе
кода sliding-window VIPM Тома Форсайта. Появились проверка CD-ключа через GameSpy и окно чата в мультиплеере, а
дизайнеры уровней получили на Lua музыку из громкоговорителя в гулагах, работы патрульных и диалоги NPC.
**Сегмент:** build-1911 → 2004-09-30 14:18 UTC, **448 check-in'ов**: Lestat 87, Stohe 59, Oles 47, Yuriy 39,
Zmey 27, Dima 27, Alexmx 27, Vortex 22, Dandy 22, Mad Max 21, Slipch 19, Jim 11, Andy 9, Jon 8, Chugai 7, Prof 5,
Glory 5, Sidorovych 3, Koan 3.
**Движок:** DirectX 9, `xrCore.dll`, `xrRender_R1.dll`, `xrRender_R2.dll`, `xrSound.dll`, `xrCDB.dll`,
`xrParticles.dll`, `xrNetServer.dll`, `xrLUA.dll`, `xrXMLParser.dll`, `xrSE_Factory.dll`, `xrCPU_Pipe.dll`,
`ode.dll` и DLL Ogg Vorbis и OpenAL.
**Сверено с бинарниками:** DLL ядра (`xrCore`, `xrCDB`, `xrLUA`, `xrSound`) слинкованы 2004-09-30 в 14:22 UTC,
`XR_3DA.exe` — в 14:23, `xrSE_Factory` — в 14:25, `xrRender_R1` — в 14:33, `ode` — в 14:45, `xrGame` — в 14:46.
`xrRender_R2` в архиве — от следующего дня (01.10 в 17:03). Исходная контрольная точка, check-in Andy в 19:26, на
пять часов позже линковки ядра, поэтому тег перенесён на check-in Oles в 14:18 — последний до 14:22. Его ключи
R2 из правок 11:16–11:26 (`-depth16`, `-sjitter`, `-nvstencil`) в бинарниках есть, а опции `-smap1024`, которую
убирает его check-in в 14:18, уже нет.

### Что появилось в этом сегменте

- **Рендер R2** (Oles): R2 проверяет наличие нескольких render target'ов, карт теней D24X8, фильтрации и
  смешивания в FP16 и без них не запускается. Проход декомпрессии и путь без FP16 убраны. Настройки собраны в
  одну структуру и читаются при создании рендера, размер пула карт теней задаётся ключом `-smapNNNN`, а `-disasm`
  сохраняет дизассемблированные шейдеры. В проходах освещения появилась выборка теней с джиттером (`-sjitter`), а
  у карт теней прожекторов — рамка в один тексель.
- **Прогрессивные меши** (Alexmx): код sliding-window VIPM и квадрик ошибок Тома Форсайта добавлен в инструменты
  редактора, и экспорт скелетов строит на нём прогрессивные меши.
- **Мультиплеер** (Mad Max, Andy): импортирован GameSpy CD-key SDK, сервер запрашивает у клиентов ключ. Появилось
  окно чата с режимами «всем» и «команде», хотя отправка пока заглушка.
- **Lua и скрипты уровней** (Stohe, Zmey, Jon, Chugai): гулаги включают музыку из громкоговорителя на блокпосту,
  работы охраны стали работами патрульных с путями ходьбы и взгляда, а менеджер диалогов позволяет членам команды
  говорить по очереди. Zmey пишет руководство для скриптеров на русском и разбор флагов точек пути. В отладчике
  скриптов появились закладки, автодополнение слов и список точек останова.
- **Игра и ИИ** (Dima, Vortex, Slipch, Jim): ограничения пространства снова переработаны, около тысячи строк
  старых боевых действий сталкеров удалены. Появились реестр игровых новостей и анимированные метки на карте, а
  мини-карта берёт текстуру из `game.ltx`. Телекинез переработан, а у водителей появились анимации для каждого
  типа машины.
- **Баланс** (Lestat, Yuriy, Prof): атаки монстров, эффекты камеры и отдача оружия настраиваются в десятках
  check-in'ов, а список уровней в `game.ltx` перестроен.

---

## Links / Ссылки

- [blender-xray](https://github.com/shibisty/blender-xray): X-Ray renderer museum in Blender / музей рендеров X-Ray в Blender
- [claude-commit-changer](https://github.com/shibisty/claude-commit-changer): the tool used to rewrite the commit messages / инструмент, которым переписаны сообщения коммитов
- [museum-notes](https://github.com/shibisty/xray-vss-archive/tree/museum-notes): method, build table, per-build texts / методика, таблица билдов, тексты билдов
- Source archive / исходный архив: [ixray-team/xray-vss-archive](https://github.com/ixray-team/xray-vss-archive)

[![Patreon](https://c5.patreon.com/external/logo/become_a_patron_button.png)](https://www.patreon.com/cw/shibisty)

If this project helps you, consider supporting its development on Patreon ❤️
