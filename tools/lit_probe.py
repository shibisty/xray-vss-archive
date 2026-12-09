import sys, subprocess, re, pathlib
repo, since, until = sys.argv[1], sys.argv[2], sys.argv[3]
bins = b"".join(pathlib.Path(p).read_bytes() for p in sys.argv[4:])
def git(*a): return subprocess.run(["git",*a],cwd=repo,capture_output=True).stdout.decode("latin-1")
for line in git("log","original/default","--reverse",f"--since={since}",f"--until={until}","--format=%H %ad","--date=format:%m-%d %H:%M").splitlines():
    sha, d, t = line.split()
    diff = git("show","--format=","-U0",sha,"--","*.cpp","*.h")
    add = set(re.findall(r'^\+.*?"([^"\%]{6,})"', diff, re.M)); rem = set(re.findall(r'^-.*?"([^"\%]{6,})"', diff, re.M))
    a_only, r_only = add-rem, rem-add
    if not (a_only or r_only): continue
    fa = [s for s in a_only if s.encode('latin-1') in bins]; fr = [s for s in r_only if s.encode('latin-1') in bins]
    print(f"{d} {t} {sha[:8]} added {len(fa)}/{len(a_only)} removed-still-present {len(fr)}/{len(r_only)}  {list(a_only)[:2]}")
