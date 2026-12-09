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

### Time zone of the commit dates

Git stores the VSS dates with offset +0000, but VSS recorded the local time of the client machine, and GSC
worked in Kyiv (UTC+2 in winter, UTC+3 in summer). For builds 1098, 1114, 1096, 1154 and 1230 the result is the
same whether the dates are UTC or Kyiv time. For 1233 it is not: taking the dates as UTC the last check-in
before the link (12:08–12:10 UTC) is `0a4ff2a` at 11:57; taking them as Kyiv time it would be `a67368a`
(13:57, CMercuryBall `OnDeviceCreate`). The check-ins between 12:34 and 13:57 (matrix and vertex-shader
constant refactoring, FDemoPlay fixes, the rat's sound debug output, MercuryBall) leave no string that could
decide it, so the dates are taken as UTC, as stored. If a later build settles the question, `builds.tsv` and the
tags can be regenerated.
