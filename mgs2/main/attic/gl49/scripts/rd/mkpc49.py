"""mkpc49.py (gl49: mkpc48.py with rd49pc.tpl.py and tools/sched49.py) mkpc49.py <emulator log.txt of the gl49 package> <out rd49pc.py>:
fills the template's fingerprints (the emulator run's hash lines, digest lines and content lines; gl49: the hash lines split at vb 30,500,
the lines to it checked equal to gl48's emulator run, = hashref_gl48's), the schedule (t0-t79; from t55 the stretch 'probe', the scene
marked H / F and D for a dry turn), the dry turns and their pairs, and the emulator run's 'dry49' lines as the expected ones."""
import sys, os, re, hashlib
sys.path.insert(0, '/home/claude/main/build_gl49/tools'); import sched49 as S49
G48 = '/home/claude/main/build_gl48/emu_f2/log.txt'
LAST = 79; SVB = 30500
def md(x): return hashlib.md5('\n'.join(x).encode()).hexdigest()[:12]
def lines(p):
    H, D, C, DT, DE = [], [], [], [], ''
    for s in open(p, encoding='latin-1').read().splitlines():
        m = re.match(r'hash: vb (\d+) ee ([0-9a-f]+) iop ([0-9a-f]+)', s)
        if m: H.append('%s %s %s' % m.groups()); continue
        m = re.match(r'picture: vb (\d+) buffer \d+ list ([0-9a-f]+) frame ([0-9a-f]+):.*?; dz (.*)$', s)
        if m: D.append(('%s %s %s' % m.groups()[:3], m.group(4).strip())); continue
        m = re.match(r'picture: vb (\d+) content ([0-9a-f]+)$', s)
        if m: C.append('%s %s' % m.groups()); continue
        m = re.match(r'dry49 turn vb (\d+)-\d+: acts skipped (\d+), sea builder calls (\d+) \(returned at entry (\d+)\), near sheet blocks left out (\d+)', s)
        if m: DT.append((int(m.group(1)), [int(x) for x in m.group(2, 3, 4, 5)])); continue
        if s.startswith('dry49:'): DE = s
    return H, D, C, DT, DE
H, D, C, DT, DE = lines(sys.argv[1])
H48 = lines(G48)[0]
H0 = [h for h in H if int(h.split()[0]) <= SVB]; H1 = [h for h in H if int(h.split()[0]) > SVB]
G0 = [h for h in H48 if int(h.split()[0]) <= SVB]
assert H0 == G0, 'gl49 emulator hash lines to vb 30,500 differ from gl48 emulator run'
assert DT and DE, 'no dry49 lines in the emulator run'
t = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'rd49pc.tpl.py')).read()
def st(t_): return 'probe' if t_ >= S49.P0 else S49.stretch(t_)
def sc(t_): return ((('D' if S49.dry(t_) else '') + ('H half rate' if S49.rate(t_) == 'half' else 'F full rate')) + ', ' + S49.scene(t_)) if t_ >= S49.P0 else S49.scene(t_)
K = S49.K
def dig(t_): return S49.dig(t_) if t_ >= 65 else S49.S45.dig(t_)
def xp(t_): return S49.xp(t_) if t_ >= 65 else S49.S45.xp(t_)
sched = repr([(t_, 24000 + 100 * t_, K[t_], S49.NGE[S49.root(K[t_])], S49.BOUND[S49.root(K[t_])], dig(t_), xp(t_), sc(t_), st(t_)) for t_ in range(LAST + 1)])
HTALL = tuple(sorted(S49.HT + S49.DH))
for k, v in (('@@EH@@', md(H)), ('@@NH@@', str(len(H))), ('@@EH0@@', md(G0)), ('@@NH0@@', str(len(G0))), ('@@EH1@@', md(H1)), ('@@NH1@@', str(len(H1))),
             ('@@PVB@@', str(S49.PVB)), ('@@SVB@@', str(SVB)), ('@@HT@@', repr(HTALL)), ('@@HP@@', repr(tuple(S49.S48.HT))), ('@@POKES@@', repr(S49.POKES)),
             ('@@DF@@', repr(S49.DF)), ('@@DH@@', repr(S49.DH)), ('@@DPAIRS@@', repr(S49.pairs())), ('@@DRYEXP@@', repr((DT, DE))),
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
print('hashes', len(H), md(H), '(to vb 30,500', len(G0), md(G0), '= gl48\'s; after it', len(H1), md(H1), ') digests', len(D), md([a for a, _ in D]), 'content', len(C), md(C), 'dry49 turn lines', len(DT))
