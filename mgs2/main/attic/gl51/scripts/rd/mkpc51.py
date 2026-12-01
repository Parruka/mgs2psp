"""mkpc51.py (gl51: mkpc50.py with rd51pc.tpl.py and tools/sched51.py; the hash lines to vb 30,500 checked equal to gl50's emulator run (=
gl49's); lever R's turns t70-t74 with no pairs; M51's words, pairs and the emulator run's 'm51' lines as the expected ones)
mkpc50.py (gl50: mkpc49.py with rd51pc.tpl.py and tools/sched50.py) mkpc50.py <emulator log.txt of the gl50 package> <out rd50pc.py>:
fills the template's fingerprints (the emulator run's hash lines, digest lines and content lines; the hash lines split at vb 30,500, the
lines to it checked equal to gl49's emulator run, = hashref_gl49's), the schedule (t0-t79; from t55 the stretch 'probe', the scene marked
H / F, D for a dry turn, R for a lever R turn), the dry turns, lever R's turns and pairs, and the emulator run's 'dry49' and 'lever r'
lines as the expected ones."""
import sys, os, re, hashlib
sys.path.insert(0, '/home/claude/main/build_gl50/tools'); import sched50 as S50
sys.path.insert(0, '/home/claude/main/build_gl51/tools'); import sched51 as S51
G49 = '/home/claude/main/build_gl50/emu_f2/log.txt'   # gl51: gl50's emulator run (its lines to 30,500 = gl49's)
LAST = 79; SVB = 30500
def md(x): return hashlib.md5('\n'.join(x).encode()).hexdigest()[:12]
def lines(p):
    H, D, C, DT, DE, RL, ML = [], [], [], [], '', [], []
    for s in open(p, encoding='latin-1').read().splitlines():
        m = re.match(r'hash: vb (\d+) ee ([0-9a-f]+) iop ([0-9a-f]+)', s)
        if m: H.append('%s %s %s' % m.groups()); continue
        m = re.match(r'picture: vb (\d+) buffer \d+ list ([0-9a-f]+) frame ([0-9a-f]+):.*?; dz (.*)$', s)
        if m: D.append(('%s %s %s' % m.groups()[:3], m.group(4).strip())); continue
        m = re.match(r'picture: vb (\d+) content ([0-9a-f]+)$', s)
        if m: C.append('%s %s' % m.groups()); continue
        m = re.match(r'dry49 turn vb (\d+)-\d+: acts skipped (\d+), sea builder calls (\d+) \(returned at entry (\d+)\), near sheet blocks left out (\d+)', s)
        if m: DT.append((int(m.group(1)), [int(x) for x in m.group(2, 3, 4, 5)])); continue
        if s.startswith('dry49:'): DE = s; continue
        m = re.match(r'lever r vb (\d+)-(\d+) me turn R (\d) .*?: runs (\d+), their items (\d+), items passed (\d+), STROW tags in runs (\d+), runs with none passed (\d+), items out of form (\d+)', s)
        if m: RL.append((int(m.group(1)), int(m.group(3)), [int(x) for x in m.groups()[3:]])); continue
        m = re.match(r'm51 vb (\d+)-(\d+) turn word ([0-9a-f]+) me (\d) \(gl51.*?\): tex look-ups (\d+), answered (\d+), recorded (\d+), not in the table (\d+), '
                     r'stale: mode (\d+), generation (\d+), entries (\d+), CLUT rows (\d+), CLUT id (\d+); A\+D packets in line (\d+), the generic way (\d+)', s)
        if m: ML.append((int(m.group(1)), int(m.group(3), 16), [int(x) for x in m.groups()[4:]]))
    return H, D, C, DT, DE, RL, ML
H, D, C, DT, DE, RL, ML = lines(sys.argv[1])
H49 = lines(G49)[0]
H0 = [h for h in H if int(h.split()[0]) <= SVB]; H1 = [h for h in H if int(h.split()[0]) > SVB]
G0 = [h for h in H49 if int(h.split()[0]) <= SVB]
assert H0 == G0, 'gl51 emulator hash lines to vb 30,500 differ from gl50 emulator run'
assert ML, 'no m51 lines in the emulator run'
assert DT and DE, 'no dry49 lines in the emulator run'
assert RL, 'no lever r lines in the emulator run'
t = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'rd51pc.tpl.py')).read()
def st(t_): return 'probe' if t_ >= S50.P0 else S50.stretch(t_)
def sc(t_): return ((('D' if S50.dry(t_) else '') + ('H half rate' if S50.rate(t_) == 'half' else 'F full rate') + (' R' if S51.lever(t_) else '') + (' M51 %x' % S51.m51(t_) if S51.m51(t_) else '')) + ', ' + S50.scene(t_)) if t_ >= S50.P0 else S50.scene(t_)
K = S50.K
sched = repr([(t_, 24000 + 100 * t_, K[t_], S50.NGE[S50.root(K[t_])], S50.BOUND[S50.root(K[t_])], S50.dig(t_), S50.xp(t_), sc(t_), st(t_)) for t_ in range(LAST + 1)])
HTALL = tuple(sorted(S50.HT + S50.DH))
for k, v in (('@@EH@@', md(H)), ('@@NH@@', str(len(H))), ('@@EH0@@', md(G0)), ('@@NH0@@', str(len(G0))), ('@@EH1@@', md(H1)), ('@@NH1@@', str(len(H1))),
             ('@@PVB@@', str(S50.S48.PVB)), ('@@SVB@@', str(SVB)), ('@@HT@@', repr(HTALL)), ('@@HP@@', repr(tuple(S50.S48.HT))), ('@@POKES@@', repr(S50.POKES)),
             ('@@DF@@', repr(S50.DF)), ('@@DH@@', repr(S50.DH)), ('@@RT@@', repr(S51.RT)), ('@@RPAIRS@@', '[]'), ('@@REXP@@', repr(RL)), ('@@M51T@@', repr(dict(S51.M51))), ('@@MPAIRS@@', repr(S51.pairs())), ('@@MEXP@@', repr(ML)),
             ('@@DRYEXP@@', repr((DT, DE))), ('@@ED@@', md([a for a, _ in D])), ('@@EDZ@@', md([a + ' ' + z for a, z in D])), ('@@ND@@', str(len(D))),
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
assert '@@' not in t, 'a placeholder left'
open(sys.argv[2], 'w').write(t)
print('hashes', len(H), md(H), '(to vb 30,500', len(G0), md(G0), '= gl49\'s; after it', len(H1), md(H1), ') digests', len(D), md([a for a, _ in D]), 'content', len(C), md(C),
      'dry49 turn lines', len(DT), 'lever r lines', len(RL), 'm51 lines', len(ML))
