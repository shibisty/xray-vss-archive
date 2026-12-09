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
