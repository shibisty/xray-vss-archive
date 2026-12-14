# Feature events from build texts

Input: C:\xr_seg\feat\chunk-<N>.txt — English descriptions of X-Ray engine / S.T.A.L.K.E.R. development tags in date
order, each starting with `===== TAG <tag> (<date>) =====`. `build-*` are official builds (text covers everything
since the previous build); `no-*` are unofficial render checkpoints (one dated renderer milestone).

Read the whole chunk (in parts). Extract the notable FEATURE EVENTS — things a player, modder or engine programmer
would recognise: renderers and effects, AI and A-Life, monsters, weapons, vehicles, anomalies/artefacts, levels and
locations, quests/dialogs/factions, UI/PDA/inventory, multiplayer modes, sound, physics, save/load, tools/SDK,
scripting. Skip bug fixes, refactors and small tuning unless they mark a feature's start, end or big change.

Event types: `appears` (first time it exists), `grows` (major extension), `changes` (redesign/replacement),
`removed` (cut, deleted, disabled, commented out), `restored` (comes back after removal).
Removals and cuts are especially valuable — record every one the text mentions (levels, monsters, vehicles,
weapons, game modes, features switched off).

Write C:\xr_seg\feat\events-<N>.jsonl (UTF-8, one JSON object per line, via a Python script):
{"feature": "<short stable English name, e.g. 'R2 deferred renderer', 'Sun shadows (R2)', 'Vehicles: car', 'Level: Dead City', 'Monster: chimera', 'A-Life offline simulation', 'Multiplayer: Artefact Hunt'>",
 "area": one of render | engine | AI/A-Life | monsters | weapons | vehicles | anomalies/artefacts | levels | story/quests | UI | multiplayer | sound | physics | tools | scripting,
 "event": "appears|grows|changes|removed|restored",
 "date": "YYYY-MM-DD" (the date in the text if given, else the tag date), "tag": "<tag>",
 "en": "<one sentence, concrete>", "ru": "<the same in natural Russian>"}
Use the same `feature` string for the same thing every time. Use only what the text says; no outside knowledge.
Expect roughly 60–150 events per chunk. Do not modify any git repository. Reply with only "done, N events".
