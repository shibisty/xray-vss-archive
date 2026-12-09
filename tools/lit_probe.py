#!/usr/bin/env python3
"""
For each commit in a time window: the C string literals it adds or removes (outside // comments), and
whether they occur in the given binaries. Literals added after the build's source snapshot must be absent;
literals a commit removes must be absent if the commit is in the build. Literals that already existed in the
source tree before the commit are skipped, so generic strings ("%d", "idle") are not counted as evidence.

  python tools/lit_probe.py REPO SINCE UNTIL BIN [BIN...]      (dates like "2002-12-17 08:00 +0000")

Output per commit: new literals found / tested, removed literals still present.
"""
import re
import subprocess
import sys
from pathlib import Path

LIT = re.compile(r'"((?:[^"\\\n]|\\.){5,})"')
SIMPLE = {"n": 10, "t": 9, "r": 13, "\\": 92, '"': 34, "'": 39, "0": 0, "a": 7}


def git(repo, *a):
    return subprocess.run(["git", *a], cwd=repo, capture_output=True).stdout.decode("latin-1")


def unescape(s: str) -> bytes:
    out, i = bytearray(), 0
    while i < len(s):
        c = s[i]
        if c == "\\" and i + 1 < len(s):
            n = s[i + 1]
            if n in SIMPLE:
                out.append(SIMPLE[n]); i += 2; continue
            m = re.match(r"x([0-9a-fA-F]{1,2})", s[i + 1:])
            if m:
                out.append(int(m.group(1), 16)); i += 1 + len(m.group(0)); continue
            out.append(ord(n) & 0xFF); i += 2; continue
        out.append(ord(c) & 0xFF); i += 1
    return bytes(out)


def literals(line: str) -> set:
    code = line[1:].split("//", 1)[0] if '"' not in line.split("//", 1)[0][1:] else line[1:]
    if code.lstrip().startswith(("//", "/*", "*")):
        return set()
    return set(LIT.findall(code))


def main():
    repo, since, until = sys.argv[1], sys.argv[2], sys.argv[3]
    bins = b"".join(Path(p).read_bytes() for p in sys.argv[4:])
    log = git(repo, "log", "original/default", "--reverse", f"--since={since}", f"--until={until}",
              "--format=%H %ad %an", "--date=format:%m-%d %H:%M")
    for line in log.splitlines():
        sha, d, t, who = line.split(maxsplit=3)
        diff = git(repo, "show", "--format=", "-U0", sha, "--", "*.cpp", "*.h", "*.c")
        add, rem = set(), set()
        for l in diff.splitlines():
            if l.startswith(("+++", "---")):
                continue
            if l.startswith("+"):
                add |= literals(l)
            elif l.startswith("-"):
                rem |= literals(l)
        new, gone = add - rem, rem - add
        tested = []
        for s in sorted(new):
            if git(repo, "grep", "-l", "-F", f'"{s}"', f"{sha}~1", "--", "*.cpp", "*.h", "*.c").strip():
                continue  # existed before: not evidence
            tested.append((s, unescape(s) in bins))
        still = []
        for s in sorted(gone):
            if git(repo, "grep", "-l", "-F", f'"{s}"', sha, "--", "*.cpp", "*.h", "*.c").strip():
                continue  # still used elsewhere after the commit: not evidence
            still.append((s, unescape(s) in bins))
        if not (tested or still):
            continue
        print(f"{d} {t} {sha[:8]} {who:8} new {sum(f for _, f in tested)}/{len(tested)} present; "
              f"removed {sum(f for _, f in still)}/{len(still)} still present  "
              f"{[s[:36] for s, _ in (tested or still)[:3]]}")


if __name__ == "__main__":
    main()
