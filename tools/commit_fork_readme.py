"""Put fork-readme/README.md on top of the rebuilt `default` as one commit.

Usage: python tools/commit_fork_readme.py [REPO]   (default REPO: ../xray-vss-archive)

rebuild.py recreates `default` from `original/default`, which drops any commit made on top of it, so run this
after every rebuild. The README commit is made with a temporary index (no checkout). If the tip of `default` is
already this commit, it is replaced, so the script can be run again after editing the README. If `default` is
checked out in REPO, the index and working tree are moved along with it.
"""
import os
import subprocess
import sys
import tempfile
from pathlib import Path

NOTES = Path(__file__).resolve().parent.parent
REPO = Path(sys.argv[1]) if len(sys.argv) > 1 else NOTES.parent / "xray-vss-archive"
SUBJECT = "README: describe the annotated fork and link museum-notes"
BODY = ("Adds the sections on what this fork changes (messages in English and Russian, build-<N> tags,\n"
        "original history kept) and where the notes, methods and statistics are (branch museum-notes).\n"
        "The text is kept in museum-notes/fork-readme/README.md and re-applied after every rebuild.\n"
        "\nCo-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\n")


def git(*args, env=None, input=None):
    return subprocess.run(["git", "-C", str(REPO), *args], capture_output=True, text=True, check=True,
                          env=env, input=input, encoding="utf-8").stdout.strip()


def main():
    old = git("rev-parse", "refs/heads/default")
    base = old
    if git("log", "-1", "--format=%s", old) == SUBJECT:
        base = git("rev-parse", old + "^")
    text = (NOTES / "fork-readme" / "README.md").read_bytes().replace(b"\r\n", b"\n")
    blob = subprocess.run(["git", "-C", str(REPO), "hash-object", "-w", "--stdin"], input=text,
                          capture_output=True, check=True).stdout.decode().strip()
    with tempfile.TemporaryDirectory() as tmp:
        env = dict(os.environ, GIT_INDEX_FILE=str(Path(tmp) / "index"))
        git("read-tree", base, env=env)
        git("update-index", "--cacheinfo", f"100644,{blob},README.md", env=env)
        tree = git("write-tree", env=env)
    if tree == git("rev-parse", base + "^{tree}"):
        print("README unchanged, nothing to commit")
        return
    if old != base and tree == git("rev-parse", old + "^{tree}"):
        print(f"default already has this README: {old[:10]}")
        return
    new = subprocess.run(["git", "-C", str(REPO), "commit-tree", tree, "-p", base],
                         input=f"{SUBJECT}\n\n{BODY}".encode(), capture_output=True,
                         check=True).stdout.decode().strip()
    git("update-ref", "-m", "commit_fork_readme", "refs/heads/default", new, old)
    if git("symbolic-ref", "-q", "HEAD") == "refs/heads/default":
        git("read-tree", "-m", "-u", old, new)
    print(f"default {old[:10]} -> {new[:10]} (on {base[:10]})")


if __name__ == "__main__":
    main()
