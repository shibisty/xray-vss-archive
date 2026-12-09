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
