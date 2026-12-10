X-Ray 1.0 build 1834 (xrCore 2004-02-09)

[![Patreon](https://c5.patreon.com/external/logo/become_a_patron_button.png)](https://www.patreon.com/cw/shibisty)

Part of the X-Ray renderer museum / часть музея рендеров X-Ray:
[blender-xray](https://github.com/shibisty/blender-xray) — the original X-Ray renderers inside Blender
(оригинальные рендеры X-Ray внутри Blender). Commit messages and tags written with
[claude-commit-changer](https://github.com/shibisty/claude-commit-changer).

## English

Five days after build 1829. Shared strings get a CRC, and the log keeps them instead of copies. Biting monsters
move onto a shared movement class. Stalkers can eat and drink, and the Lua API grows memory, hit and hearing
callbacks. Weapons get silencer parameters, per-state HUD animations and an ammo type in the spawn data.
**Segment:** build-1829 → 2004-02-09 13:52 UTC, **347 check-ins**: Dima 78, Oles 55, Dandy 45, Sidorovych 41,
Jim 33, Alexmx 19, Prof 16, Slipch 15, Rainbow 12, Mad Max 12, Koan 9, Zmey 8, Dk 4.
**Engine:** DirectX 9, `xrCore.dll`, `xrRender_R1.dll`, `xrRender_R2.dll`, `xrSound.dll`, `xrCDB.dll`,
`ParticleDLL.dll`, `xrCPU_Pipe.dll`, `xrLUA.dll`, `xrXMLParser.dll`, with the Ogg Vorbis DLLs.
**Binaries checked:** two archives hold two links of build 1834 on 2004-02-09: core at 12:53 UTC (`xrGame` 12:59)
and core at 13:59 UTC (`xrGame` 14:03). Both cores have the `__DATE__` "Feb 9 2004". The later link already has
Oles's 12:53 solver statistics string and the earlier one does not. Dima's 14:27 string is in neither. The
original checkpoint (20:35 UTC) is after both, so the tag was moved to the last check-in before the later link
(Sidorovych, 13:52 UTC). A third archive named "May 9 2004" belongs to May and was not used here.

### What appeared in this segment

- **Core** (Oles): new `crc32.cpp`. Shared strings carry a CRC and are looked up by it. The log stores shared
  strings and is locked while flushing. CPU detection moves into `xrCore::_initialize`. A vectorized skinning path
  was tried and reverted within an hour.
- **Renderers:** R1 glows can be directional and fade near the camera. Shader blenders lose the lighting and
  pixel shader flags. A "Mixed" build configuration (release code with debug info) appears for several DLLs, and
  all projects now write PDBs.
- **AI** (Jim, Dima): biting monsters are rebuilt on the new `CMonsterMovement` class with shared monster data.
  Stalkers can eat and drink through the object handler, with `item_` animations. Level vertex search is
  reworked and traced.
- **Lua:** game objects expose ammo, best enemy, best hit and best sound. Scripts can set hit and hearing
  callbacks, kill an object and set a fire queue size. Sound, hit and effector bindings move into their own files.
  Script sounds belong to the monster and play with a delay.
- **Weapons** (Dandy, Prof): silencers have their own hit power, impulse, fire distance and shot sound. Pistols
  get separate animations for the empty state. Ammo has a wallmark size. HUD sounds have volume and delay.
  The spawn data stores the weapon's ammo type (`SPAWN_VERSION` 47). Camera recoil is reworked.
- **Physics and network** (Slipch, Mad Max): network physics state includes acceleration and maximum velocity,
  and the level can turn interpolation on and off.
- **Editors and tools:** the C++Builder group builds all editor core DLLs. The Level Editor builds a LOD texture
  for the level. `xrLC` loads texture surfaces only when they are needed. A new 24-hour weather schedule is added.

## Русский

Пять дней после билда 1829. Разделяемые строки получают CRC, и журнал хранит их вместо копий. Кусающиеся
монстры переходят на общий класс движения. Сталкеры умеют есть и пить, а API Lua получает доступ к памяти и
обратные вызовы на попадание и звук. У оружия появились параметры глушителя, анимации HUD по состояниям и тип
патронов в данных спавна.
**Сегмент:** build-1829 → 2004-02-09 13:52 UTC, **347 check-in'ов**: Dima 78, Oles 55, Dandy 45, Sidorovych 41,
Jim 33, Alexmx 19, Prof 16, Slipch 15, Rainbow 12, Mad Max 12, Koan 9, Zmey 8, Dk 4.
**Движок:** DirectX 9, `xrCore.dll`, `xrRender_R1.dll`, `xrRender_R2.dll`, `xrSound.dll`, `xrCDB.dll`,
`ParticleDLL.dll`, `xrCPU_Pipe.dll`, `xrLUA.dll`, `xrXMLParser.dll` и DLL Ogg Vorbis.
**Сверено с бинарниками:** в двух архивах две сборки билда 1834 от 2004-02-09: ядро в 12:53 UTC (`xrGame` в 12:59)
и ядро в 13:59 UTC (`xrGame` в 14:03). `__DATE__` обоих ядер — "Feb 9 2004". В поздней сборке уже есть строка
статистики решателя от Oles (12:53), в ранней её нет. Строки Dima от 14:27 нет ни в одной. Исходная контрольная
точка (20:35 UTC) позже обеих, поэтому тег перенесён на последний check-in перед поздней сборкой (Sidorovych,
13:52 UTC). Третий архив с названием "May 9 2004" относится к маю и здесь не использовался.

### Что появилось в этом сегменте

- **Ядро** (Oles): новый `crc32.cpp`. Разделяемые строки хранят CRC и ищутся по нему. Журнал хранит разделяемые
  строки и блокируется при сбросе. Определение процессора перенесено в `xrCore::_initialize`. Векторизованный
  скиннинг попробовали и откатили в течение часа.
- **Рендеры:** ореолы R1 могут быть направленными и гаснут вблизи камеры. Блендеры шейдеров потеряли флаги
  освещения и пиксельного шейдера. Для нескольких DLL появилась конфигурация сборки «Mixed» (релизный код с
  отладочной информацией), все проекты теперь пишут PDB.
- **ИИ** (Jim, Dima): кусающиеся монстры перестроены на новом классе `CMonsterMovement` с общими данными
  монстров. Сталкеры едят и пьют через обработчик объектов, с анимациями `item_`. Поиск вершины уровня
  переработан и снабжён трассировкой.
- **Lua:** игровые объекты отдают патроны, лучшего врага, лучшее попадание и лучший звук. Скрипты могут ставить
  обратные вызовы на попадание и слух, убивать объект и задавать длину очереди. Привязки звука, попадания и
  эффектов вынесены в отдельные файлы. Звук скрипта принадлежит монстру и играет с задержкой.
- **Оружие** (Dandy, Prof): у глушителя своя сила попадания, импульс, дальность и звук выстрела. У пистолетов
  отдельные анимации для пустого магазина. У патронов есть размер следа от попадания. Звуки HUD получили
  громкость и задержку. Данные спавна хранят тип патронов оружия (`SPAWN_VERSION` 47). Отдача камеры
  переработана.
- **Физика и сеть** (Slipch, Mad Max): сетевое состояние физики включает ускорение и максимальную скорость,
  уровень может включать и выключать интерполяцию.
- **Редакторы и инструменты:** группа C++Builder собирает все базовые DLL редакторов. Level Editor строит
  LOD-текстуру уровня. `xrLC` загружает поверхности текстур только когда нужно. Добавлено новое суточное
  расписание погоды.

---

## Links / Ссылки

- [blender-xray](https://github.com/shibisty/blender-xray): X-Ray renderer museum in Blender / музей рендеров X-Ray в Blender
- [claude-commit-changer](https://github.com/shibisty/claude-commit-changer): the tool used to rewrite the commit messages / инструмент, которым переписаны сообщения коммитов
- [museum-notes](https://github.com/shibisty/xray-vss-archive/tree/museum-notes): method, build table, per-build texts / методика, таблица билдов, тексты билдов
- Source archive / исходный архив: [ixray-team/xray-vss-archive](https://github.com/ixray-team/xray-vss-archive)

[![Patreon](https://c5.patreon.com/external/logo/become_a_patron_button.png)](https://www.patreon.com/cw/shibisty)

If this project helps you, consider supporting its development on Patreon ❤️
