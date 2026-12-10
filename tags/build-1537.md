X-Ray 1.0 build 1537 (xrCore 2003-09-15)

[![Patreon](https://c5.patreon.com/external/logo/become_a_patron_button.png)](https://www.patreon.com/cw/shibisty)

Part of the X-Ray renderer museum / часть музея рендеров X-Ray:
[blender-xray](https://github.com/shibisty/blender-xray) — the original X-Ray renderers inside Blender
(оригинальные рендеры X-Ray внутри Blender). Commit messages and tags written with
[claude-commit-changer](https://github.com/shibisty/claude-commit-changer).

## English

Three and a half weeks after build 1512: the R1 renderer moves from fixed-function stages to its own shaders,
the level compiler splits lighting into separate rgb, hemisphere and sun channels, weather becomes a set of
interpolated environments with a sky cube and the first rain, and A-Life humans start trading with each other.
**Segment:** build-1512 → 2003-09-15 15:40 UTC (upper bound), **791 check-ins**: Oles 253, Dima 229, Jim 95,
Dandy 83, Slipch 75, Alexmx 33, Koan 22, Andrew 1.
**Engine:** DirectX 9, `xrCore.dll`, `xrRender_R1.dll` / `xrRender_R2.dll`, `xrSound.dll`, `xrCDB.dll`,
`ParticleDLL.dll`, `xrCPU_Pipe.dll`, `xrLUA.dll`, `xrXMLParser.dll`.
**Binaries checked:** the archive labelled 1537 does **not** hold build 1537. Its `xrCore.dll` does print
`'xrCore' build 1537, Sep 15 2003`, but every binary was linked between 2003-10-15 and 10-17 UTC, and they
contain 789 strings added after 15 September, the newest from 2003-10-16. The archive's 15 September file dates
and its `xray_dandy.log` (run on an ATI Mobility Radeon HD 3400, a GPU from 2008) were made much later with the
clock set back. They are in fact the files of build 1569: identical byte for byte except the `__DATE__` string
in `xrCore.dll`, overwritten from "Oct 17" to "Sep 15" (and the header of `XR_3DA.exe`). No other trace of build 1537
exists, so the tag stays on the last check-in of 15 September
(15:40 UTC), an upper bound.

### What appeared in this segment

- **R1 renderer:** the default, alpha-test and vertex-lit blenders switch from fixed-function stages to the
  `r1_lmap*` / `r1_vert*` shaders; the shader recorder API is shared by R1 and R2 (`r_Pass`, `r_Sampler`);
  standard constant bindings (matrices, fog, eye, sun and hemisphere colours); `#include` in HLSL shaders and a
  per-renderer shader folder; two texture passes instead of four.
- **Lighting in xrLC:** separate rgb, hemisphere and sun lighting in vertices and lightmaps, DXT5-compressed
  lightmaps with one layer per deflector, threaded vertex lighting, a least-squares fit of model lighting, build
  parameters as constants.
- **Weather:** `CEnvDescriptor` environments from `System.ltx`, interpolated in time, with fog derived from the
  far plane; a sky cube blended by a sky factor; `CEffect_Rain` with drops, splashes and sound;
  `IGame_Persistent` keeps the environment and object pool for the whole session.
- **A-Life:** a simulator switch budget, switch distance and factor instead of the online distance, population
  growth, trading between friendly humans and with traders, an item search state, an ID generator for objects.
- **Game:** car engine torque curve, fuel and gears, engine sounds; physics capture of objects by the actor and
  monsters (`CPHCapture`); bloodsucker bone manipulation and corpse eating; edible items (medkit, bread,
  antirad), four suits (scientific, stalker, military, exoskeleton), outfit immunities; `CDB::TRI` shrunk to 16
  bytes.

## Русский

Через три с половиной недели после билда 1512: рендер R1 переходит с фиксированных стадий на свои шейдеры,
компилятор уровней делит освещение на отдельные каналы rgb, полусферы и солнца, погода становится набором
интерполируемых окружений с кубом неба и первым дождём, а люди A-Life начинают торговать друг с другом.
**Сегмент:** build-1512 → 2003-09-15 15:40 UTC (верхняя граница), **791 check-in**: Oles 253, Dima 229, Jim 95,
Dandy 83, Slipch 75, Alexmx 33, Koan 22, Andrew 1.
**Движок:** DirectX 9, `xrCore.dll`, `xrRender_R1.dll` / `xrRender_R2.dll`, `xrSound.dll`, `xrCDB.dll`,
`ParticleDLL.dll`, `xrCPU_Pipe.dll`, `xrLUA.dll`, `xrXMLParser.dll`.
**Сверено с бинарниками:** в архиве с пометкой 1537 билда 1537 **нет**. Его `xrCore.dll` действительно пишет
`'xrCore' build 1537, Sep 15 2003`, но все бинарники слинкованы 15–17 октября 2003 UTC и содержат 789 строк,
добавленных после 15 сентября, самая новая — от 2003-10-16. Даты файлов 15 сентября и `xray_dandy.log` (запуск
на ATI Mobility Radeon HD 3400 — видеокарте 2008 года) сделаны гораздо позже с переведёнными назад часами.
На самом деле это файлы билда 1569: они совпадают байт в байт, кроме строки `__DATE__` в `xrCore.dll`, переписанной
с "Oct 17" на "Sep 15" (и заголовка `XR_3DA.exe`). Других следов билда 1537 нет, поэтому тег остаётся на последнем check-in'е 15 сентября (15:40 UTC) — это
верхняя граница.

### Что появилось в этом сегменте

- **Рендер R1:** блендеры default, alpha-test и вершинного освещения переходят с фиксированных стадий на шейдеры
  `r1_lmap*` / `r1_vert*`; API записи шейдеров общий для R1 и R2 (`r_Pass`, `r_Sampler`); стандартные привязки
  констант (матрицы, туман, глаз, цвета солнца и полусферы); `#include` в HLSL-шейдерах и своя папка шейдеров у
  каждого рендера; два текстурных прохода вместо четырёх.
- **Освещение в xrLC:** отдельные каналы rgb, полусферы и солнца в вершинах и лайтмапах, лайтмапы в DXT5 и один
  слой на дефлектор, многопоточное вершинное освещение, подбор освещения моделей методом наименьших квадратов,
  параметры сборки в виде констант.
- **Погода:** окружения `CEnvDescriptor` из `System.ltx` с интерполяцией по времени и туманом от дальней
  плоскости; куб неба, смешиваемый по коэффициенту; дождь `CEffect_Rain` с каплями, брызгами и звуком;
  `IGame_Persistent` хранит окружение и пул объектов на всё время работы.
- **A-Life:** бюджет переключений симулятора, дистанция и коэффициент переключения вместо дальности онлайна,
  рост популяций, торговля между дружественными людьми и с торговцами, состояние поиска предметов, генератор
  ID объектов.
- **Игра:** кривая момента двигателя машины, топливо и передачи, звуки двигателя; физический захват объектов
  актёром и монстрами (`CPHCapture`); управление костями кровососа и поедание трупов; съедобные предметы
  (аптечка, хлеб, антирад), четыре костюма (научный, сталкерский, военный, экзоскелет), иммунитеты костюмов;
  `CDB::TRI` уменьшен до 16 байт.

---

## Links / Ссылки

- [blender-xray](https://github.com/shibisty/blender-xray): X-Ray renderer museum in Blender / музей рендеров X-Ray в Blender
- [claude-commit-changer](https://github.com/shibisty/claude-commit-changer): the tool used to rewrite the commit messages / инструмент, которым переписаны сообщения коммитов
- [museum-notes](https://github.com/shibisty/xray-vss-archive/tree/museum-notes): method, build table, per-build texts / методика, таблица билдов, тексты билдов
- Source archive / исходный архив: [ixray-team/xray-vss-archive](https://github.com/ixray-team/xray-vss-archive)

[![Patreon](https://c5.patreon.com/external/logo/become_a_patron_button.png)](https://www.patreon.com/cw/shibisty)

If this project helps you, consider supporting its development on Patreon ❤️
