X-Ray 1.0 build 1098 (xrCore 2002-02-03)

[![Patreon](https://c5.patreon.com/external/logo/become_a_patron_button.png)](https://www.patreon.com/cw/shibisty)

Part of the X-Ray renderer museum / часть музея рендеров X-Ray:
[blender-xray](https://github.com/shibisty/blender-xray) — the original X-Ray renderers inside Blender
(оригинальные рендеры X-Ray внутри Blender). Commit messages and tags written with
[claude-commit-changer](https://github.com/shibisty/claude-commit-changer).

## English

The day after build 1097.
**Segment:** build-1097 → 2002-02-03, **37 check-ins** (Oles, Alexmx).
**Engine:** DirectX 8, the renderer is part of `XR_3DA.exe`, the game is `xrGame.dll`.
**Binaries checked:** `XR_3DA.exe` linked 2002-02-03 16:09 UTC (`__DATE__` "Feb 3 2002"), `xrGame.dll`
16:32 UTC. String literals added by the check-ins of that day (`amb_lev5_aztec`, `rs_anisotropic`,
`LEVEL:spawn`) are in the binaries, those of 2002-02-04 are not: the checkpoint is exact.

### What appeared in this segment

- **Camera demos:** new `CDemoPlay` / `CDemoRecord` in xrGame, playing recorded camera paths through a
  4-point spline of `Fmatrix` frames and, later the same day, LightWave-style `.anm` motions via `COMotion`.
- **Motions from LightWave:** the envelope / interpolation / motion code (`CEnvelope`, `st_Key`, `COMotion`,
  `CSMotion`) is brought into the game and exported with `ENGINE_API`; `CObjectAnimator` is rewritten on top
  of `COMotion` (motions by name, looping parameters).
- **Renderer options:** anisotropic filtering (`rs_anisotropic`, up to 16x) and 2x multisample
  anti-aliasing in fullscreen (`CHW::CreateDevice`).
- **Build settings:** the engine, `xrCPU_Pipe` and `xrGame` switch from the `__stdcall` (`/Gz`) to the
  `__fastcall` (`/Gr`) calling convention.
- **Test content:** spawns of an enemy and friendly bots at respawn points in `CLevel::net_Client`,
  tuning of the actor's physics sub-steps; ambient sound for the `lev5_aztec` level.

## Русский

На следующий день после билда 1097.
**Сегмент:** build-1097 → 2002-02-03, **37 check-in'ов** (Oles, Alexmx).
**Движок:** DirectX 8, рендер внутри `XR_3DA.exe`, игра в `xrGame.dll`.
**Сверено с бинарниками:** `XR_3DA.exe` слинкован 2002-02-03 в 16:09 UTC (`__DATE__` "Feb 3 2002"),
`xrGame.dll` в 16:32 UTC. Строки, добавленные check-in'ами этого дня (`amb_lev5_aztec`, `rs_anisotropic`,
`LEVEL:spawn`), в бинарниках есть, строк от 2002-02-04 нет: контрольная точка точная.

### Что появилось в этом сегменте

- **Демо камеры:** новые `CDemoPlay` / `CDemoRecord` в xrGame проигрывают записанный путь камеры через
  4-точечный сплайн кадров `Fmatrix`, а позже в тот же день и анимации `.anm` в стиле LightWave через
  `COMotion`.
- **Анимации из LightWave:** код огибающих, интерполяции и анимаций (`CEnvelope`, `st_Key`, `COMotion`,
  `CSMotion`) перенесён в игру и экспортирован через `ENGINE_API`; `CObjectAnimator` переписан на
  `COMotion` (анимации по имени, параметры зацикливания).
- **Опции рендера:** анизотропная фильтрация (`rs_anisotropic`, до 16x) и 2x multisample сглаживание в
  полноэкранном режиме (`CHW::CreateDevice`).
- **Сборка:** движок, `xrCPU_Pipe` и `xrGame` переходят с соглашения вызова `__stdcall` (`/Gz`) на
  `__fastcall` (`/Gr`).
- **Тестовое наполнение:** спаун вражеского и дружественных ботов на точках респауна в
  `CLevel::net_Client`, подстройка физических подшагов актёра; фоновый звук уровня `lev5_aztec`.

---

## Links / Ссылки

- [blender-xray](https://github.com/shibisty/blender-xray): X-Ray renderer museum in Blender / музей рендеров X-Ray в Blender
- [claude-commit-changer](https://github.com/shibisty/claude-commit-changer): the tool used to rewrite the commit messages / инструмент, которым переписаны сообщения коммитов
- [museum-notes](https://github.com/shibisty/xray-vss-archive/tree/museum-notes): method, build table, per-build texts / методика, таблица билдов, тексты билдов
- Source archive / исходный архив: [ixray-team/xray-vss-archive](https://github.com/ixray-team/xray-vss-archive)

[![Patreon](https://c5.patreon.com/external/logo/become_a_patron_button.png)](https://www.patreon.com/cw/shibisty)

If this project helps you, consider supporting its development on Patreon ❤️
