"""mkpc48.py (gl48: mkpc47.py with rd48pc.tpl.py and tools/sched48.py) mkpc48.py <emulator log.txt of the gl48 package> <out rd48pc.py>:
fills the template's fingerprints (the emulator run's hash lines, digest lines and content lines, as rd47pc.py computes them; gl48: the hash
lines split at the probe's start, the lines to it from gl47's emulator run = hashref_gl45's, checked equal to gl48's own) and the schedule
(the turns the run has, t0-t67; from t55 the stretch 'probe', the scene marked H half rate / F full rate)."""
import sys, os, re, hashlib
sys.path.insert(0, '/home/claude/main/build_gl48/tools'); import sched48 as S48
G47 = '/home/claude/main/build_gl47/emu_f2/log.txt'
LAST = 67
def md(x): return hashlib.md5('\n'.join(x).encode()).hexdigest()[:12]
def lines(p):
    H, D, C = [], [], []
    for s in open(p, encoding='latin-1').read().splitlines():
        m = re.match(r'hash: vb (\d+) ee ([0-9a-f]+) iop ([0-9a-f]+)', s)
        if m: H.append('%s %s %s' % m.groups()); continue
        m = re.match(r'picture: vb (\d+) buffer \d+ list ([0-9a-f]+) frame ([0-9a-f]+):.*?; dz (.*)$', s)
        if m: D.append(('%s %s %s' % m.groups()[:3], m.group(4).strip())); continue
        m = re.match(r'picture: vb (\d+) content ([0-9a-f]+)$', s)
        if m: C.append('%s %s' % m.groups())
    return H, D, C
H, D, C = lines(sys.argv[1])
H47 = lines(G47)[0]
H0 = [h for h in H if int(h.split()[0]) <= S48.PVB]; H1 = [h for h in H if int(h.split()[0]) > S48.PVB]
G0 = [h for h in H47 if int(h.split()[0]) <= S48.PVB]
assert H0 == G0, 'gl48 emulator hash lines to the probe start differ from gl47 emulator run'
t = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'rd48pc.tpl.py')).read()
def st(t_): return 'probe' if t_ >= S48.P0 else S48.stretch(t_)
def sc(t_): return (('H half rate' if t_ in S48.HT else 'F full rate') + ', ' + S48.scene(t_)) if t_ >= S48.P0 else S48.scene(t_)
K = S48.K
sched = repr([(t_, 24000 + 100 * t_, K[t_], S48.NGE[S48.root(K[t_])], S48.BOUND[S48.root(K[t_])], S48.dig(t_), S48.xp(t_), sc(t_), st(t_)) for t_ in range(LAST + 1)])
for k, v in (('@@EH@@', md(H)), ('@@NH@@', str(len(H))), ('@@EH0@@', md(G0)), ('@@NH0@@', str(len(G0))), ('@@EH1@@', md(H1)), ('@@NH1@@', str(len(H1))),
             ('@@PVB@@', str(S48.PVB)), ('@@HT@@', repr(S48.HT)), ('@@POKES@@', repr(S48.POKES)),
             ('@@ED@@', md([a for a, _ in D])), ('@@EDZ@@', md([a + ' ' + z for a, z in D])), ('@@ND@@', str(len(D))),
             ('@@EC@@', md(C)), ('@@NC@@', str(len(C))), ('@@SCHED@@', sched)):
    assert k in t, k; t = t.replace(k, v)
import subprocess, re as _re
nop = '[]'
tmp = sys.argv[2] + '.pass1.py'; open(tmp, 'w').write(t.replace('@@EXPNOP@@', '[]'))
r = subprocess.run([sys.executable, '-I', tmp, os.path.dirname(os.path.abspath(sys.argv[1]))], capture_output=True, text=True); os.remove(tmp)
if r.returncode: print(r.stderr[-3000:]); sys.exit(1)
for l in r.stdout.splitlines():
    if l.startswith('== SCHEDULE CHECK'):
        nop = repr(sorted(int(v) for v in _re.findall(r"\((\d+), 'K-N2 / K-N2R without people records'\)", l)))
t = t.replace('@@EXPNOP@@', nop); print('no-people turns (the emulator run):', nop)
open(sys.argv[2], 'w').write(t)
print('hashes', len(H), md(H), '(to the probe start', len(G0), md(G0), '= gl47\'s; after it', len(H1), md(H1), ') digests', len(D), md([a for a, _ in D]), 'content', len(C), md(C))
