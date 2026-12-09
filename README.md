# museum-notes: annotating the X-Ray VSS archive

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
| `builds/build-<N>.md` | tag text for build N: what is new since the previous build (bilingual) |
| `progress.md` | which segments are done |

## Checkpoints

A build's commit is the **last archive commit before midnight (UTC+3) that ends the xrCore build date**
(the date comes from the archive name, i.e. the xrCore log line). This is approximate until checked against
the exe/dll timestamps of the binaries. Builds whose number and date disagree (1096, 1833, 1842, 1850 vs
1851, 2205/2215 vs 2212/2218, 2571 vs 2559, 2945 vs 2939) are placed by date. Builds 749, 756, 788 predate
the archive, 3120 postdates it.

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
