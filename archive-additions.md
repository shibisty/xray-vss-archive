# Archive additions after publication (2018–2022) / Добавления в архив после публикации

90 commits by Admin and Vector (2018-10-17 .. 2020-12-12) add files that the VSS → git conversion had missed and rename files whose names collided (Shader.cpp → Shader_.cpp, Blender.cpp → Blender2.cpp, FileSystem → FileSystem_, *.script → *-new.script). They are not GSC development; their messages (`messages/archive-2018-2020.jsonl`) describe what was added and, where file headers tell, from which period it comes. The last commit, ugozapad 2022-01-31, adds README and LICENSE and keeps its own message.

90 коммитов Admin и Vector (2018-10-17 .. 2020-12-12) добавляют файлы, пропущенные при конвертации VSS → git, и переименовывают файлы с совпавшими именами. Это не разработка GSC; их сообщения описывают, что добавлено и, где видно по заголовкам файлов, из какого периода. Последний коммит (ugozapad, 2022-01-31) добавляет README и LICENSE и сохраняет своё сообщение.

## Notes

- 2018-10-17 to 2018-10-18 (Admin): bulk additions of the old C++ Builder editors: Editors/ActorEditor_old (349 files), ParticleEditor (382), ShaderEditor (91, incl. 39 .lib and 21 .dll), LevelEditor/ECore/ETools/Edit (about 290), plus Editor/ (656 files with 173 Plugins files modified).
- 2018-10-18: xrStalkerOld/ added in one commit (1250 files, 1230 in xrGame: xrServer_* sources, xr_weapon_list, zone_effector) next to the 30-file xrStalker/ data set (level info xml, Yantar tasks and dialogs, scripts).
- 2018-10-18: xr_3da/ gets xrScriptDebudIde (94 files), 14 DLL project folders (weapon_*, texture_*, object_*, LevelObject) and StackTrace; 2018-11-30: 463 root files (xr_*, 2DSound, 3DSound).
- 2018-12-09 (Vector): 12 pure renames Shader.cpp/Shader.h -> Shader_.cpp/Shader_.h across Editor, Editors/!old, ActorEditor_old, ECore, ParticleEditor and xr_3da; then Shader.cpp (77 lines) and Shader_.h (135 lines) are added and xr_3da/Shader.h shrinks 137 -> 31 lines.
- Dated content: ai_rat_look.cpp (Rat AI, 23.07.2002 / 07.11.2002), luabind sources (copyright 2003), xrSound.vcproj for VS .NET 2003 (Version 7.10); xr_3da/2sergey.txt is a 26-line Russian task list.
- 2018-12-20 to 2019-01-08: luabind + xrLuaCompiler (Dima/), xr_3da/Collide (RAPID, 25 files), WeaponEMSRifle, 3D Studio exporter sources (Plugins/gexp.cpp), Level Editor detail-object sources.
- net.ssa (Admin, 2020-12-12, 21 646 files, 56 top folders): a mirror of the archive's own source tree, not a different snapshot. 21 481 paths are byte-identical to the same paths outside net.ssa and all 21 646 blobs already exist in the tree; the other 165 differ only by directory case/name (AlexMX/GemVIPM/Vipm vs VIPM, Editors/Tools/gauss vs Editor/Tools/gauss). About 1300 existing paths (mostly Editor/) are absent from it.
- 2019-02-16: xrStalker/Scripts, 195 files (176 .script, 12 .doc script manuals, graph.vsd) with Russian comments; dated 2003-2005 (most dates Oct-Dec 2004). xrStalkerOld/Scripts (2020-03-31, 27+70+13 files) is an earlier script set, dated 2003-2004.
- 2019-01-21: xr_3da/xrGame/AI/Stalker/System.ltx, the 768-line master game config (#includes for alife, smart_terrain, mp deathmatch/teamdeathmatch/artefacthunt, localization).
- 2019-02-23 and 2019-04-01: xrGame/AI/Dog (7 files) and ai_monsters.cpp/.h, headers dated 24.04.2002 to 13.12.2002 (Dmitriy Iassenev), i.e. the early monster AI.
- Name-collision renames: Blender.cpp -> Blender2.cpp in six Blenders folders, FileSystem.cpp/.h -> FileSystem_.cpp/.h in Plugins/envelope and MAXEditorExport, AI/dog -> dog_, and *.script -> *-new.script (car, classes, ptr, .script).
- Also added: xr_3da/Blenders and xrRender_R1/Blenders (53 and 42 files), Plugins/MAXEditorExport (43) and Plugins/shader (54), Editors/LevelEditor/Edit (79), Editors/Tools/ParticleDLL, xrCore LogForm/xr_tokens/rt_lzo, Dima/xr_ai/Actor.cpp (1748 lines).
