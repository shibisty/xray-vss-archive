"""Compare the game data of patches 1.0000-1.0006 with the VSS history.

Inputs are local copies (not in the repository): the unpacked 1.0 CIS install
(gamedata.db0..dba) and the gamedata archives taken out of the patch
installers with inno_unpack.py / inno_files.py (1.0003 rebuilt with
deltabin.py). Only config\\ and scripts\\ files are compared.

Writes analysis/post_vss.json and analysis/post_vss/<from>_<to>.diff: for each
file a patch changed, the diff (whitespace ignored) from the closest version
the VSS archive has up to build-2947-tail, or from the previous patch when that
is closer. What is left is what the patch changed outside VSS.

Run from the notes worktree: python -I -X utf8 tools/post_vss.py
"""
import collections, difflib, glob, hashlib, json, os, re, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import xrdb

REPO = '../xray-vss-archive'
SCR = 'C:/Users/Alexander/AppData/Local/Temp/claude/s/566636551766/scratchpad/'
BASE = sorted(glob.glob('C:/games/soc10/gamedata.db?'))
DBB4 = SCR + 'p_stk-ww-10004/files/00_c0_ff41417497b41549734375fd69061213.bin'
DBC5 = SCR + 'p_stk-ww-10005/files/01_c0_c7aa0e9442c9846def1f6f04ee5012ea.bin'
DBD6 = SCR + 'p_56/files/00_c0_59dfa74a178a60141d102bd463e0a02c.bin'
VERSIONS = {  # later archives override earlier ones, as the engine loads them
    '1.0000': BASE,
    '1.0001': BASE + [SCR + 'p_10001/files/02_c0_de5c76f62ba7b5984538e42e1e685c7c.bin'],
    '1.0003': BASE + [SCR + 'v10003/gamedata.dbb'],
    '1.0004': BASE + [DBB4],
    '1.0005': BASE + [DBB4, DBC5],  # 1.0005 ships the same gamedata.dbb as 1.0004
    '1.0006': BASE + [DBB4, DBC5, DBD6],
}
DATES = {'1.0004': '2007-08-15', '1.0005': '2007-10-29', '1.0006': '2008-03-07'}  # newest file in each installer
TAIL_FROM, TAIL_TO = 'refs/original-tags/build-2947-patch3', 'refs/original-tags/build-2947-tail'
OUT = 'analysis/post_vss'
BLOBS = {}

def git(*a, raw=False):
    r = subprocess.run(['git', '-C', REPO, *a], capture_output=True)
    return r.stdout if raw else r.stdout.decode('utf-8', 'replace')

def blob_bytes(h):
    return BLOBS[h] if h in BLOBS else git('cat-file', 'blob', h, raw=True)

def lines(h, norm=False):
    if h is None or h == '0' * 40: return []
    t = blob_bytes(h).decode('cp1251', 'replace').replace('\r\n', '\n').split('\n')
    return [' '.join(l.split()) for l in t if l.strip()] if norm else t

def gpath(n):
    top, rest = n.split('\\', 1)
    return ('xrstalker/config/' if top == 'config' else 'xrstalker/scripts/') + rest.replace('\\', '/')

def gname(p):
    p = p.lower()
    for pre, g in (('xrstalker/config/', 'config\\'), ('xrstalker/scripts/', 'scripts\\')):
        if p.startswith(pre): return g + p[len(pre):].replace('/', '\\')

def load_versions():
    cache, man = {}, {}
    for v, arcs in VERSIONS.items():
        eff = {}
        for a in arcs:
            if a not in cache:
                b = open(a, 'rb').read()
                cache[a] = {e[0].lower(): (a, e) for e in xrdb.entries(b)
                            if e[2] and e[0].lower().startswith(('config\\', 'scripts\\'))}
            eff.update(cache[a])
        m = {}
        for name, (a, e) in eff.items():
            d = xrdb.read_file(open(a, 'rb'), e)
            h = hashlib.sha1(b'blob %d\0' % len(d) + d).hexdigest()
            BLOBS[h] = d; m[name] = h
        man[v] = m
    return man

def vss_history():
    hist = collections.defaultdict(list); cur = None
    log = git('log', TAIL_TO, '--raw', '--no-abbrev', '--format=C %H', '--', 'xrStalker/Config', 'xrStalker/Scripts')
    for l in log.splitlines():
        if l.startswith('C '): cur = l[2:]; continue
        if l.startswith(':'):
            meta, path = l.split('\t')[0], l.split('\t')[-1]
            if meta.split()[3] != '0' * 40: hist[path.lower()].append((cur, meta.split()[3]))
    return hist

def nchanged(a, b):
    return sum(1 for x in difflib.ndiff(a, b) if x[:1] in '+-')

def tail_fates(man, hist):
    out = []
    for c in git('rev-list', '--reverse', f'{TAIL_FROM}..{TAIL_TO}').split():
        files = []
        for l in git('diff-tree', '-r', '--no-abbrev', '--no-commit-id', c).splitlines():
            meta, path = l.split('\t', 1); _, _, old, new, _ = meta.split()
            n = gname(path)
            if not n: continue
            after = set(git('rev-list', f'{c}..{TAIL_TO}', '--', path).split())
            later = {b for h, b in hist.get(path.lower(), []) if h in after}
            o, w = lines(old, True), lines(new, True)
            add = collections.Counter(x[2:] for x in difflib.ndiff(o, w) if x.startswith('+ '))
            rem = collections.Counter(x[2:] for x in difflib.ndiff(o, w) if x.startswith('- '))
            fate = {}
            for v in ('1.0004', '1.0005', '1.0006'):
                h = man[v].get(n)
                if h is None: f = 'absent'
                elif h == new: f = 'exact'
                elif h in later: f = 'later-vss-version'
                elif h == old: f = 'before'
                elif h in {b for _, b in hist.get(path.lower(), [])}: f = 'earlier-vss-version'
                else:
                    have = collections.Counter(lines(h, True))
                    a_in = sum(min(k, have[x]) for x, k in add.items())
                    f = f'lines {a_in}/{sum(add.values())} added present'
                fate[v] = f
            files.append({'file': n, 'fate': fate})
        out.append({'sha': c, 'files': files})
    return out

def residuals(man, hist):
    os.makedirs(OUT, exist_ok=True); res = []; vs = list(VERSIONS)
    for a, b in zip(vs, vs[1:]):
        chunks = []
        for n in sorted(man[b]):
            h = man[b][n]
            if man[a].get(n) == h or n.startswith('config\\text\\') or not n.endswith(('.ltx', '.xml', '.script')): continue
            known = {bl for _, bl in hist.get(gpath(n), [])}
            if h in known: continue  # this version is in VSS
            new = lines(h, True); prev = man[a].get(n)
            best = min(((nchanged(lines(bl, True), new), c, bl) for c, bl in hist.get(gpath(n), [])), default=None)
            dprev = nchanged(lines(prev, True), new)
            if best and best[0] <= dprev: base, label, left = best[2], 'VSS ' + best[1][:10], best[0]
            else: base, label, left = prev, 'patch ' + a, dprev
            d = [l for l in difflib.unified_diff([' '.join(x.split()) for x in lines(base)], [' '.join(x.split()) for x in lines(h)], lineterm='', n=2)][2:]
            chunks.append(f'##### {n}  (base: {label}; {left} changed lines)\n' + '\n'.join(d))
            res.append({'from': a, 'to': b, 'file': n, 'base': label, 'changed_lines': left})
        open(f'{OUT}/{a}_{b}.diff', 'w', encoding='utf-8').write('\n\n'.join(chunks) + '\n')
    return res

def text_changes(man):
    def strings(h):
        t = blob_bytes(h).decode('cp1251', 'replace')
        return {m.group(1): ' '.join(m.group(2).split()) for m in re.finditer(r'<string\s+id="([^"]+)"\s*>(.*?)</string>', t, re.S)}
    out = {}; vs = list(VERSIONS)
    for a, b in zip(vs, vs[1:]):
        per = collections.defaultdict(collections.Counter)
        for n, h in man[b].items():
            if not n.startswith('config\\text\\') or man[a].get(n) == h: continue
            lang = n.split('\\')[2]; old = strings(man[a][n]) if n in man[a] else {}; new = strings(h)
            if n not in man[a]: per[lang]['new_files'] += 1
            per[lang]['added'] += len(new.keys() - old.keys()); per[lang]['removed'] += len(old.keys() - new.keys())
            per[lang]['changed'] += sum(1 for k in new.keys() & old.keys() if new[k] != old[k])
        out[f'{a}->{b}'] = {l: {k: v for k, v in c.items() if v} for l, c in per.items()}
    return out

def main():
    man = load_versions(); hist = vss_history()
    data = {'versions': {v: len(m) for v, m in man.items()}, 'dates': DATES,
            'tail': tail_fates(man, hist), 'outside_vss': residuals(man, hist), 'text': text_changes(man)}
    json.dump(data, open('analysis/post_vss.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print({k: (len(v) if isinstance(v, list) else v) for k, v in data.items() if k != 'text'})

if __name__ == '__main__':
    main()
