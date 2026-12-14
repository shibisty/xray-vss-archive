# museum-notes: annotating the X-Ray VSS archive

[![Patreon](https://c5.patreon.com/external/logo/become_a_patron_button.png)](https://www.patreon.com/cw/shibisty)

Part of the X-Ray renderer museum: [blender-xray](https://github.com/shibisty/blender-xray) shows the
original X-Ray renderers inside Blender. The messages and tags are written with
[claude-commit-changer](https://github.com/shibisty/claude-commit-changer).

*Notes branch of [`shibisty/xray-vss-archive`](https://github.com/shibisty/xray-vss-archive). It shares no
history with `default` and contains no engine code.*

Goal: give every one of the 83 869 VSS commits a message that describes what it really changes, bind the
history to the leaked binary builds (`build-<N>` tags) and describe in each tag what appeared since the
previous build. Code, authors, dates and commit order are never touched; only messages change (and with
them the SHAs).

## Ground rules

- The untouched history is kept in branch `original/default` (= `3f41ec6960`, the archive as published by
  `ixray-team/xray-vss-archive`). **All keys in this branch are original SHAs.** The published `default` is
  always regenerated from `original/default` + `messages/*.jsonl`, so the work can be done in any order and
  re-applied any number of times.
- The tree of the regenerated HEAD must be identical to `original/default^{tree}`.

## Layout

| Path | What |
|---|---|
| `builds.tsv` | build → xrCore date → original commit, sorted by date; `commits_in_segment` = commits after the previous checkpoint |
| `messages/build-<N>.jsonl` | new messages for the segment that ends at build N: `{"sha": "<original>", "message": "..."}` per line |
| `builds/build-<N>.md` | tag text body for build N (Markdown, English then Russian): what is new since the previous build; first line = tag title |
| `templates/header.md`, `templates/footer.md` | Patreon and project links added to every tag text |
| `tags/build-<N>.md` | final tag texts = title + header + body + footer, made by `tools/render_tags.py` |
| `tools/` | `dump_segment.py` (diffs of a segment in batches), `merge_messages.py` (checks drafts, adds trailers), `render_tags.py`, `WRITING_GUIDE.md` (rules for messages) |
| `progress.md` | which segments are done |
| `fork-readme/README.md` | README of the published `default`; `tools/commit_fork_readme.py` puts it on top of `default` as one commit and **must be run after every rebuild** (rebuild.py recreates `default` from `original/default` and drops it) |
| `unofficial.tsv`, `unofficial/no-<N>.md` | unofficial render checkpoints (tags `no-*`): date, milestone commit, tag commit (last check-in of the day, UTC+3), texts |
| `analysis/` | statistics made by `tools/participant_stats.py` (participants, areas, team by month) |
| `analysis/people.md`, `people.json` | roles and profiles of the 46 people (from `tools/people_digest.py` digests; `tools/people_md.py`) |
| `analysis/sharpe.md`, `sharpe.json` | year before vs year from February 2005 (`tools/sharpe_compare.py`) |
| `analysis/features.md`, `features.json` | feature timeline: 830 events of 259 features from the build and checkpoint texts (`tools/features_md.py`) |
| `analysis/cuts.md`, `cuts.json`, `cut_candidates.tsv` | cut content: registry differences from build 2947 checked against their commits (`tools/cut_scan.py`), and cuts found in commit messages (`tools/cuts_md.py`) |

## Checkpoints

A build's commit is the **last archive commit before midnight (UTC+3) that ends the xrCore build date**
(the date comes from the archive name, i.e. the xrCore log line). This is approximate until checked against
the exe/dll timestamps of the binaries. Builds 749, 756, 788 predate the archive, 3120 postdates it.

### Why build numbers are not in date order

The build number is computed by the engine from the compile date (`__DATE__`), in `xr_3da/log.cpp`
(later `xrCore`):

```cpp
for (mcnt=6; mcnt<mnum; mcnt++) build+=day_in_month[mcnt];   // counts days from July only
build+=dnum;
Msg("\"%s\" build %d\nCompilation date: %s\n", "XRay Engine", build+(ynum-1999)*365, __DATE__);
```

The loop starts at July, so from January to June the number is just *day of month + (year-1999)*365*:
2 Feb 2002 gives 1097, 19 May 2002 gives 1114, **1 Jun 2002 gives 1096**, 28 Aug 2002 gives 31+28+1095 = 1154.
Every January the counter falls back by ~180. The formula reproduces the number of every build in
`builds.tsv` from its xrCore date (749 … 2945); 3120 (19 Aug 2007) no longer matches it. So the dates are
authoritative and the checkpoints are ordered by date: 1097, 1098, 1114, **1096**, 1154, …; likewise 1851
comes before 1828, 2212/2218 before 2205, 2571 before 2559, 2945 before 2939.

## Commit message format

```
<area>: <what changed, English, imperative, <= 72 chars>

<English body: what and why, as far as the diff shows; names of classes/functions>

<Russian: the same in Russian>

Build: build-<N> segment (after build-<prev>)
VSS-Comment: <original VSS comment, decoded from cp1251, if there was one>
```

`<area>` is the module (`xrCore`, `xr_3da`, `xrGame/AI`, `xrRender_R2`, `Editors/LevelEditor`, …). VSS
service commits ("Temporary file created by Visual Studio .NET…") are labelled as such.

## Workflow for one segment

```powershell
python tools/dump_segment.py ..\xray-vss-archive build-<N> <scratch>\seg-<N>    # batches of diffs
# write <scratch>\seg-<N>\draft-*.jsonl following tools/WRITING_GUIDE.md
python tools/merge_messages.py <scratch>\seg-<N>                                 # -> messages/build-<N>.jsonl
# write builds/build-<N>.md, then
python tools/render_tags.py                                                      # -> tags/
python <claude-commit-changer>\rebuild.py ..\xray-vss-archive --source original/default --branch default `
    --messages messages --tag-texts tags --tags "build-*" --apply
```

Pristine tag objects are kept in `refs/original-tags/*`, so the tags can be re-derived after every rebuild.

`drafts/<tag>-carry.jsonl`: drafts already written for commits that moved into that segment when a checkpoint
was corrected; pass them to `dump_segment.py --skip` and copy them into the segment directory before merging.

## Links

- [blender-xray](https://github.com/shibisty/blender-xray): the X-Ray renderer museum in Blender
- [claude-commit-changer](https://github.com/shibisty/claude-commit-changer): the tool used to rewrite the messages (`rebuild.py`)
- [ixray-team/xray-vss-archive](https://github.com/ixray-team/xray-vss-archive): the source archive

[![Patreon](https://c5.patreon.com/external/logo/become_a_patron_button.png)](https://www.patreon.com/cw/shibisty)

If this project helps you, consider supporting its development on Patreon ❤️

The stages after the annotation (unofficial render checkpoints, analysis) are in [ROADMAP.md](ROADMAP.md).
