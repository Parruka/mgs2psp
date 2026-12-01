"""sched53.py (gl53; attic/gl53/state.md): gl52's turn table (build_gl52/tools/sched52.py: gl51's pokes, dry words, digests, pad and
lever R turns t70-t74) with a word a turn of M51 (MGS2_M51_CYCLE, hex: 1 texture by record, 2 A+D in line, 0x10 S53 = the ship from
cooked states, 0x40 the ship left out: MODEL ONLY) and N52 (MGS2_N52_CYCLE: the people natively, M51 bit 8):
  delivery (cfg/mgs2_gl53.cfg):
    half rate, plain, R off:  t65 H m0   t66 H S    t67 H m0   t68 H S    t69 H m0
    half rate, dry,  R on:    t70 DHR m0 t71 DHR S  t72 DHR m0 t73 DHR S  t74 DHR m0
    full rate, plain, R off:  t75 F m0   t76 F S    t77 F m0
    the walk (digests):       t78 F m0   t79 DF S+N3 (M51 0x13 + N52: every bit, the lists against the twin's arm n1b)
  model (cfg/mgs2_gl53m.cfg): the same with X (0x40, the ship left out) in t68 and t73 in place of S: ship = S - X.
(S = 0x10 alone.)  Pairs: each lever turn against the mean of its two neighbours (m0, same rate, dry and R).  t0-t64: gl50's words.
sched53.py keys|keysm|table"""
import sys
sys.path.insert(0, '/home/claude/main/build_gl52/tools'); sys.path.insert(0, '/home/claude/main/build_gl51/tools'); sys.path.insert(0, '/home/claude/main/build_gl50/tools'); sys.path.insert(0, '/home/claude/main/build_gl49/tools'); sys.path.insert(0, '/home/claude/main/build_gl48/tools'); sys.path.insert(0, '/home/claude/main/build_gl45/tools')
import sched52 as S52
S51 = S52.S51; S50 = S52.S50; N = S52.N; word = S52.word; lever = S52.lever
M51D = {66: 0x10, 68: 0x10, 71: 0x10, 73: 0x10, 76: 0x10, 79: 0x13}
M51M = dict(M51D); M51M[68] = 0x40; M51M[73] = 0x40
N52 = {79: 1}
def m51(t, model=False): return (M51M if model else M51D).get(t, 0)
def n52(t): return N52.get(t, 0)
def name(t, model=False):
    if t < S50.P0: return '-'
    w = m51(t, model)
    k = 'X' if w & 0x40 else 'S' if w == 0x10 else ('S+N%d' % (w & 3)) if w & 0x10 and n52(t) else ('m%x' % w)
    return ('D' if S50.dry(t) else '') + ('H' if S50.rate(t) == 'half' else 'F') + ('R' if lever(t) else '') + ' ' + k
def pairs(model=False):
    return [(t, [t - 1, t + 1]) for t in sorted(set(M51M if model else M51D)) if t < 78]
def keys(model=False):
    out = [l for l in S52.keys() if not l.startswith('MGS2_M51_CYCLE=') and not l.startswith('MGS2_N52_CYCLE=')]
    return out + ['MGS2_M51_CYCLE=' + ','.join('%x' % m51(t, model) for t in range(N)), 'MGS2_N52_CYCLE=' + ','.join('%d' % n52(t) for t in range(N))]
for md in (False, True):
    for t, nb in pairs(md):
        for u in nb: assert m51(u, md) == 0 and n52(u) == 0 and lever(u) == lever(t) and S50.rate(u) == S50.rate(t) and S50.dry(u) == S50.dry(t), (t, u)
if __name__ == '__main__':
    m = sys.argv[1] if len(sys.argv) > 1 else 'keys'
    if m == 'keys': print('\n'.join(keys()))
    elif m == 'keysm': print('\n'.join(keys(True)))
    elif m == 'table':
        print('turn | vblanks | MGS2_OPT2_CYCLE word | M51 delivery | M51 model | N52 | turn | scene')
        for t in range(60, N): print('t%-2d | %d-%d | %s | %x | %x | %d | %s | %s' % (t, 24000 + 100 * t, 24099 + 100 * t, word(t), m51(t), m51(t, True), n52(t), name(t), S50.scene(t)))
