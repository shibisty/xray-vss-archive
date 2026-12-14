# X-Ray Archive

Converted repository with the history of *X-Ray* 1.0 game engine development

## Overview

The history stored in this repository covers the period of development of *X-Ray* 1.0 game engine from 2002 to 2007. This engine was used by **S.T.A.L.K.E.R. Oblivion Lost** which was then replaced by **S.T.A.L.K.E.R. Shadow of Chernobyl**

Initially development repository was managed through the *Visual SourceSafe* which was converted to *Git* after publication. **Some data may be lost!**

## This fork: the annotated history

This is a fork of [`ixray-team/xray-vss-archive`](https://github.com/ixray-team/xray-vss-archive), part of the
X-Ray renderer museum ([blender-xray](https://github.com/shibisty/blender-xray)). Code, authors, dates and
commit order are untouched; only the messages are new.

- **Every commit has a message** in English and Russian that says what its diff really changes
  (83 868 of 83 869; the 90 commits of 2018–2020 that added missed files to the published archive are described
  as such, see [`archive-additions.md`](https://github.com/shibisty/xray-vss-archive/blob/museum-notes/archive-additions.md);
  the last commit, README and license of 2022, keeps its message).
- **Every official build is a tag** [`build-<N>`](https://github.com/shibisty/xray-vss-archive/tags): 63 builds
  from 1097 (February 2002) to 2947 (March 2007). The tag sits on the last check-in that made it into the
  build, checked against the link times of the leaked binaries, and its text describes what appeared since
  the previous build. Of the 109 check-ins after 2947, the 72 that went into patch 1.0001 end at
  [`build-2947-patch1`](https://github.com/shibisty/xray-vss-archive/releases/tag/build-2947-patch1), and the rest, up to the last one of the
  VSS history (2007-06-28), at [`build-2947-tail`](https://github.com/shibisty/xray-vss-archive/releases/tag/build-2947-tail).
- **Unofficial render checkpoints** are tagged [`no-<N>`](https://github.com/shibisty/xray-vss-archive/tags) ("no official"): 39 dates
  between official builds where the renderer really changed, numbered by the same formula, listed in
  [`unofficial.tsv`](https://github.com/shibisty/xray-vss-archive/blob/museum-notes/unofficial.tsv).
- **The original history** is kept as branch `original/default` and tags `refs/original-tags/build-*`, `refs/original-tags/no-*`.

### Notes, methods and statistics: branch [`museum-notes`](https://github.com/shibisty/xray-vss-archive/tree/museum-notes)

| What | Where |
|---|---|
| How the work is done, rules, build number formula | [`README.md`](https://github.com/shibisty/xray-vss-archive/blob/museum-notes/README.md) |
| What is new in each build | [`builds/`](https://github.com/shibisty/xray-vss-archive/tree/museum-notes/builds) |
| Checkpoints and binary evidence | [`builds.tsv`](https://github.com/shibisty/xray-vss-archive/blob/museum-notes/builds.tsv), [`binaries.md`](https://github.com/shibisty/xray-vss-archive/blob/museum-notes/binaries.md) |
| Participants: commits, areas, before and after February 2005 | [`analysis/participants.md`](https://github.com/shibisty/xray-vss-archive/blob/museum-notes/analysis/participants.md) |
| Plan: render checkpoints, analysis, infographic | [`ROADMAP.md`](https://github.com/shibisty/xray-vss-archive/blob/museum-notes/ROADMAP.md) |
| Messages per segment and scripts | [`messages/`](https://github.com/shibisty/xray-vss-archive/tree/museum-notes/messages), [`tools/`](https://github.com/shibisty/xray-vss-archive/tree/museum-notes/tools) |

## Этот форк: размеченная история

Форк [`ixray-team/xray-vss-archive`](https://github.com/ixray-team/xray-vss-archive), часть музея рендеров
X-Ray ([blender-xray](https://github.com/shibisty/blender-xray)). Код, авторы, даты и порядок коммитов не
тронуты, новые только сообщения.

- **У каждого коммита есть сообщение** на английском и русском о том, что на самом деле меняет его дифф
  (83 868 из 83 869; 90 коммитов 2018–2020 годов, которыми в опубликованный архив добавляли пропущенные файлы,
  описаны именно так, см. [`archive-additions.md`](https://github.com/shibisty/xray-vss-archive/blob/museum-notes/archive-additions.md);
  последний коммит, README и лицензия 2022 года, сохраняет своё сообщение).
- **Каждый официальный билд — тег** [`build-<N>`](https://github.com/shibisty/xray-vss-archive/tags): 63 билда
  от 1097 (февраль 2002) до 2947 (март 2007). Тег стоит на последнем чекине, который попал в билд (проверено
  по времени линковки утёкших бинарников), а текст тега описывает, что появилось с предыдущего билда. Из 109 чекинов после 2947 те 72, что вошли в патч 1.0001, заканчиваются тегом
  [`build-2947-patch1`](https://github.com/shibisty/xray-vss-archive/releases/tag/build-2947-patch1), а остальные, до последнего в истории VSS
  (2007-06-28), — тегом [`build-2947-tail`](https://github.com/shibisty/xray-vss-archive/releases/tag/build-2947-tail).
- **Неофициальные чекпоинты рендера** отмечены тегами [`no-<N>`](https://github.com/shibisty/xray-vss-archive/tags) («no official»):
  39 дат между официальными билдами, когда рендер реально менялся, с номерами по той же формуле, список — в
  [`unofficial.tsv`](https://github.com/shibisty/xray-vss-archive/blob/museum-notes/unofficial.tsv).
- **Исходная история** сохранена в ветке `original/default` и тегах `refs/original-tags/build-*`, `refs/original-tags/no-*`.

Заметки, методика и статистика — в ветке [`museum-notes`](https://github.com/shibisty/xray-vss-archive/tree/museum-notes)
(таблица выше): описания билдов, доказательства по бинарникам, статистика по участникам, план.

## License

See [this](LICENSE.md) file for details
