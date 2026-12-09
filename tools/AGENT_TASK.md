# Task for a message-writing agent

You get: a segment directory `DIR` (e.g. `...\scratchpad\seg-1154`), a batch number `NNN` (3 digits) and a
one-line context (segment dates, engine era).

1. Read `tools/WRITING_GUIDE.md` in this notes folder and follow it exactly.
2. Read `DIR\batch-NNN.txt` fully (in parts if needed).
3. Write one JSON line per commit, in batch order, covering EVERY `=== COMMIT`, to `DIR\draft-NNN.jsonl`
   (UTF-8) with a Python script `DIR\mk-NNN.py` using `json.dumps(..., ensure_ascii=False)`.
4. Verify: JSON line count == `=== COMMIT` count, every line parses, every subject <= 72 chars and has an
   `<area>: ` prefix, every `ru` contains Russian text.
5. Write 3–6 notable things from the batch (one line each, English, concrete: classes, files, formats,
   features, with dates) to `DIR\notes-NNN.md`.

Do not modify any git repository. Reply with only: `done, N commits`.
