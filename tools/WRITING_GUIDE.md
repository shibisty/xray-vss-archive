# Writing commit messages for the X-Ray VSS archive

Input: a batch file from `dump_segment.py` — commits of the GSC Visual SourceSafe history of the X-Ray engine
(S.T.A.L.K.E.R.), 2002–2007. Every commit is one VSS check-in; most have no original comment. For each
commit you get: original sha, author (VSS login), date, original VSS comment, `--stat`, diff (maybe truncated).

Output: one JSON object per commit, one per line (JSONL, UTF-8), in the same order as the batch:

```json
{"sha": "<full original sha>", "subject": "<area>: <subject>", "en": "<English body>", "ru": "<Russian body>"}
```

Do not add trailers (`Build:`, `VSS-Comment:`): they are added by `merge_messages.py`.

## subject

- `<area>: <what changed>`, English, imperative mood ("Add", "Fix", "Rework", "Remove", "Tune"),
  at most 72 characters, no final period.
- `<area>` = the module from the path, short: `xr_3da`, `xrGame/AI`, `xrGame/AI/Soldier`, `xrCore`, `xrLC`,
  `xrRender_R1`, `Editor/Shared`, `LevelEditor`, `ShaderEditor`, `xrCDB`, `xrSound`, `xrNetServer`, …
  Use the deepest common directory that is still meaningful (`xr_3da/xrGame/AI/Rat` → `xrGame/AI/Rat`;
  drop the `xr_3da/` prefix for `xr_3da/xrGame/...`). Several unrelated modules: the main one, or
  `xr_3da, xrGame:`.
- Say what the change *does*, not "Update file.cpp". Bad: `xrGame: Update ai_rat.cpp`.
  Good: `xrGame/AI/Rat: Make rats flee when the leader dies`.

## en (English body)

1–5 short lines or a short `- ` list: what changed in the code, naming classes, functions, members, config
keys, file formats. If the diff is truncated, describe what is visible and say "(diff truncated)" only if
it matters. Mechanical changes are fine to state plainly: "Project file: add bone.cpp to the build",
"Binary file updated (lib/res)", "Whitespace and formatting only", "Check-in with no content change".

## ru (Russian body)

The same content in natural Russian (not word-for-word), beginning with a one-line Russian summary.
Keep identifiers in Latin script.

## Rules

- **Describe only what the diff shows.** No invented motives, bug numbers, or gameplay claims that the
  code does not support. Intent may be stated when it is obvious from the code or comments
  ("comment says: temporary hack").
- Russian comments inside the code may appear as mojibake (cp1251 read as latin-1, e.g. `âðåìåííî` =
  `временно`); read them as Russian.
- Bulk commits (initial imports, "BULK COMMIT" in the batch): describe what was imported, by top
  directories, with counts.
- Binary files (`Bin`, `.lib`, `.dll`, `.exe`, `.res`, textures): say which binary and that it was updated.
- VSS service check-ins (`mssccprj.scc`, `vssver.scc`, "Temporary file created by Visual Studio .NET to
  detect Microsoft Visual SourceSafe capabilities"): say so plainly, area = the directory.
- If the original VSS comment is meaningful, the subject should agree with it; translate it in the body.
- This is a historical museum: tone neutral, precise, technical. Mark notable engine milestones when you see
  them (new subsystem, new renderer path, DX version switch, new file format) with a short sentence.
