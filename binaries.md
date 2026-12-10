# Binary checks

How a checkpoint is checked against a leaked build (binaries are only read, never run):

1. Extract `XR_3DA.exe`, `xrGame.dll`, `xrCPU_Pipe.dll` (later `xrCore.dll`, `xrRender_R*.dll`) with 7-Zip.
2. `python tools/pe_info.py <files>`: PE link time (UTC) and the `__DATE__` string compiled into the exe.
   Archive file dates are often repack dates (e.g. 1114: all files 2002-10-09); the PE header is reliable.
3. `python tools/lit_probe.py <repo> <since> <until> <files>`: for each commit in the window, how many string
   literals it added are present in the binaries. Literals from commits after the build must be absent.
4. Checkpoint = last commit before the latest link time of the engine binaries (commit dates are taken as
   UTC; for the builds checked so far UTC and UTC+3 give the same commit).

| Build | Archive date | `__DATE__` | PE link time (UTC) | Checkpoint | Result |
|---|---|---|---|---|---|
| 1097 | 2002-02-02 | — | — (program inside self-extracting `!demo_only.exe`, not unpacked) | `f66cd51` (02-02 19:56) | by date only |
| 1098 | 2002-02-03 | Feb  3 2002 | XR_3DA.exe 16:09, xrCPU_Pipe 15:14, xrGame 16:32 | `ce1407e` (02-03 15:57) | confirmed: literals of 02-03 commits up to 13:52 present (`amb_lev5_aztec`, `rs_anisotropic`, `LEVEL:spawn`), of 02-04 absent |
| 1114 | 2002-05-19 | May 19 2002 | XR_3DA.exe 20:00, xrCPU_Pipe 20:00, xrGame 21:07 | `7b15106` (05-19 20:14) | confirmed; later commits of the day touch only xrDO_Light |
| 1096 | 2002-06-01 | Jun  1 2002 | XR_3DA.exe 14:51, xrCPU_Pipe 14:54, xrGame 14:55 | `a5b7abe` (06-01 13:39) | confirmed: last commit of the day is before the link time |
| 1154 | 2002-08-28 | Aug 28 2002 | XR_3DA.exe 15:11, xrCPU_Pipe 15:11, xrGame 21:52 (also xrCDB.dll 08-23 13:47, ODE.DLL 08-25 12:11) | `87d1103` (08-28 20:51) | confirmed: engine.log "build 1154"; the check-ins between 15:11 and 20:51 touch only xrGame (linked 21:52); none follow until the next day |
| 1230 | 2002-11-12 | Nov 12 2002 | XR_3DA.exe 17:55, xrCPU_Pipe 17:13, xrGame 18:14 (xrCDB.dll 10-23) | `afa3923` (11-12 17:28) | confirmed: engine.log "build 1230"; no later check-ins that day |
| 1233 | 2002-11-15 | Nov 15 2002 | XR_3DA.exe 12:08, xrCPU_Pipe 12:09, xrGame 12:10 | **moved** `d7658d7` (17:50) → `0a4ff2a` (11:57) | the README checkpoint was ~30 check-ins after the link time; literals of check-ins up to 11:02 present (`* MEMORY USAGE: %d K`), of 15:08 and 17:50 absent (`%.3f %.3f %.3f %8X…`, `g_team`, `Pursuit something`). See the time-zone note below |
| 1265 | 2002-12-17 | Dec 17 2002 | XR_3DA.exe 08:04, xrCPU_Pipe 08:04, xrGame 08:06 (xrCDB.dll 11-26) | **moved** `7468426` (18:05) → `5e098db` (07:51) | the README checkpoint was ~45 check-ins after the build. The 07:58 check-in removed the only two occurrences of `"GameData\shaders.xr"` (device.h, Device_create.cpp), yet the exe still contains the string: the exe was compiled from sources taken before 07:58. At 07:51 Oles' Visual Studio .NET created a VSS probe file `~sak*.tmp`, i.e. the solution was opened for this build. `StalkerGameData$` (08:45–08:50) is absent too |
| 1465 | 2003-03-05 | Mar 5 2003 (xrCore.dll) | xrCore 11:34, XR_3DA.exe 16:52, xrCPU_Pipe 16:52, xrGame 16:54 (xrCDB.dll 02-10) | `c0a5569` (03-05 15:48) | confirmed: last check-in of the day precedes the link time |
| 1469 | 2003-05-09 | May 9 2003 (xrCore.dll) | xrCore 12:07, xrSound/xrCDB 12:08, XR_3DA.exe/xrCPU_Pipe/ParticleDLL 12:09, xrGame 12:11, xrRender_R1/R2 12:12 | **moved** `69498d7` (19:46) → `3068c7b` (10:06) | the README checkpoint was ~100 check-ins after the build. Literals of 09:35–09:56 present (`lights\\lights_spot01`); absent: `WatchGo : ForwardCover` (10:58, the older `WatchGo : BackCover` is present), the console command `r2_ls_spower` (11:34), the blender names of 11:41. Sources taken between 10:06 and 10:58, linked about an hour later. First build with `xrRender_R1.dll` and `xrRender_R2.dll` |
| 1472 | 2003-05-12 | May 12 2003 (xrCore.dll) | archives 1 and 3 (identical): xrCore/xrCDB 08:27, xrSound 08:28, xrRender_R1 08:43, XR_3DA.exe/xrCPU_Pipe/xrGame 09:27, xrRender_R2 **12:04**; archive 2 ("night" build): 05-11 21:19–21:24, xrGame 23:02 | **moved** `ac08699` (14:24) → `aa347d5` (11:06) | day build: `-noprefetch` (08:26) present in the exe, the R2 literals of 10:29 (`r2_accum_spot_unmask`) present in xrRender_R2.dll; every check-in between 09:27 and 12:04 touches only the renderers, so the last one before the R2 link (11:06) is the tag (xrRender_R1.dll, linked 08:43, lacks the R1 edits of 09:07–10:29); the car constants of 13:32 are absent. Night build of 11→12 May (`__DATE__` already "May 12": the build machine ran on UTC+3): contains the check-ins up to 19:10, not `-noprefetch`; its sources end at `e76bede` (21:14). The tag follows the day build, which two of the three archives contain |
| 1475 | 2003-07-15 | Jul 15 2003 (xrCore.dll) | xrCore/xrCDB/xrSound 07:16, XR_3DA.exe/xrCPU_Pipe/ParticleDLL 07:18, xrGame 07:20, xrRender_R1 07:21; **xrRender_R2 2003-07-11 14:29** | **moved** `b789552` (13:54) → `c824b41` (05:54) | strings of the 05:54 check-in present (`Can't find file spawn file:`); those of 07:49 and 07:52 absent (`Degenerated portal found at …`), a string removed at 07:49 still present. Sources taken between 05:54 and 07:49, linked from 07:16. The archive ships an older `xrRender_R2.dll` from 11 July, although R2 sources changed on 14 July (08:06): R2 in this build is not at the tag |
| 1510 | 2003-08-19 | — (the archive's binaries are from the next day) | archive binaries: xrCore 2003-08-20 14:06, XR_3DA.exe 14:10, xrGame 14:19, xrRender_R1 14:26 (in `update.rar`: xrGame 16:53, xrRender_R1 16:12, plus the old xrRender_R2 of 07-11); their `__DATE__` "Aug 20 2003" makes them build **1511** | **moved** `f47ed98` (19:30) → `6454fda` (15:43), an upper bound | no binary of build 1510 itself is in the archive; its only trace is `logs\xray_oles.log` (`'xrCore' build 1510, Aug 19 2003`), written at 20:08 local = 17:08 UTC. The original checkpoint (19:30 UTC) is later than that run, so the tag is set to the last check-in before 17:08 UTC; the real source snapshot may be earlier. The log strings did not change in the days around, so they cannot narrow it |
| 1512 | 2003-08-21 | Aug 21 2003 (xrCore.dll) | xrCore/xrCDB/xrSound/ParticleDLL 11:20, XR_3DA.exe/xrXMLParser 11:21, xrCPU_Pipe 11:22, xrRender_R1 11:26; **xrGame 2003-08-25 12:08**, xrLUA 2003-07-31, no R2 DLL | **moved** `ebfed97` (19:24) → `633f793` (10:49) | no engine string newer than 08-21 07:23 is present; between 07:23 and the link only editor, xrGame and xrAI check-ins — the tag is the last check-in before the link |
| 1537 | 2003-09-15 | Sep 15 2003 (xrCore.dll) — but see result | **XR_3DA.exe 2003-10-15 16:10, the DLLs 2003-10-17 10:19–10:20, xrGame/xrLUA 12:02–12:04** | not moved, `dba378c` (15:40, last check-in of the day) kept as an upper bound | the binaries are **not** build 1537: 789 strings added after 09-15 are present, the newest from 2003-10-16 12:58 (`Use alpha-channel`); the archive's 09-15 file dates and `logs\xray_dandy.log` ("build 1537", run on an ATI Mobility Radeon HD 3400 from 2008) were made later with a set-back clock. No trace of the real 1537 remains |
| 1558 | 2003-10-06 | Oct  6 2003 (xrCore.dll) | xrCore/xrCDB/xrSound/ParticleDLL 07:07, XR_3DA.exe/xrCPU_Pipe 07:09, xrRender_R1 07:14, **xrGame 09:37**, xrXMLParser 13:10; xrLUA 2003-07-31, no R2 DLL | **moved** `dfb4c80` (19:02) → `90c6050` (09:02) | xrGame holds the strings of Jim's 08:21 check-in (boar, `hit_high_0`) but not those of Dima's 09:27 (a string it removed is still present); only VSS probe files in between |

### Time zone of the commit dates (resolved by build 1265)

The commit dates are **UTC**, as stored. Build 1265 decides it: the exe linked at 08:04 UTC does not contain the
change committed at 07:58, which would be impossible if the dates were Kyiv (UTC+2) or Moscow (UTC+3) time
(the change would then be two or three hours older than the build). The rule therefore stays "last check-in
before the link time", keeping in mind that a build is compiled from sources taken some minutes before linking,
so check-ins made during compilation may be missing from it. For 1233 this confirms `0a4ff2a` (11:57).

Earlier note, kept for the record: Git stores the VSS dates with offset +0000, but VSS recorded the local time of the client machine, and GSC
worked in Kyiv (UTC+2 in winter, UTC+3 in summer). For builds 1098, 1114, 1096, 1154 and 1230 the result is the
same whether the dates are UTC or Kyiv time. For 1233 it is not: taking the dates as UTC the last check-in
before the link (12:08–12:10 UTC) is `0a4ff2a` at 11:57; taking them as Kyiv time it would be `a67368a`
(13:57, CMercuryBall `OnDeviceCreate`). The check-ins between 12:34 and 13:57 (matrix and vertex-shader
constant refactoring, FDemoPlay fixes, the rat's sound debug output, MercuryBall) leave no string that could
decide it, so the dates are taken as UTC, as stored. If a later build settles the question, `builds.tsv` and the
tags can be regenerated.
