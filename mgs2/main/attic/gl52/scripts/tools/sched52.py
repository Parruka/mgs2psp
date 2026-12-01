"""sched52.py (gl52; attic/gl52/state.md): gl51's turn table (build_gl51/tools/sched51.py) with the same pokes, dry words, digests, pad
and lever R turns (t70-t74), and a word a turn of M51 (MGS2_M51_CYCLE: 1 texture by record, 2 A+D in line) and N52 (MGS2_N52_CYCLE, new:
the people groups drawn natively, M51 bit 8):
  half rate, plain, R off:  t65 H m0   t66 H m3   t67 H m0   t68 H N    t69 H m0
  half rate, dry,  R on:    t70 DHR m0 t71 DHR N  t72 DHR m0 t73 DHR N3 t74 DHR m0
  full rate, plain, R off:  t75 F m0   t76 F N3   t77 F m0
  the walk (digests):       t78 F m0   t79 DF N3   (R off; t79: the lists with every bit against the twin's on the PSP)
(m3 = M51 1+2; N = N52 alone; N3 = N52 + M51 1+2.)  Pairs: each lever turn against the mean of its two neighbours (m0, same rate, dry
and R).  t0-t64: gl50's words (R off), m0, N off.
sched52.py keys | table"""
import sys
sys.path.insert(0, '/home/claude/main/build_gl51/tools'); sys.path.insert(0, '/home/claude/main/build_gl50/tools'); sys.path.insert(0, '/home/claude/main/build_gl49/tools'); sys.path.insert(0, '/home/claude/main/build_gl48/tools'); sys.path.insert(0, '/home/claude/main/build_gl45/tools')
import sched51 as S51
S50 = S51.S50; N = S51.N; R50 = S51.R50; word = S51.word; lever = S51.lever
M51 = {66: 3, 73: 3, 76: 3, 79: 3}
N52 = {68: 1, 71: 1, 73: 1, 76: 1, 79: 1}
def m51(t): return M51.get(t, 0)
def n52(t): return N52.get(t, 0)
def name(t):
    if t < S50.P0: return '-'
    return ('D' if S50.dry(t) else '') + ('H' if S50.rate(t) == 'half' else 'F') + ('R' if lever(t) else '') + ' ' + ('N' if n52(t) else 'm') + ('%d' % m51(t) if m51(t) or not n52(t) else '')
def pairs():
    return [(t, [t - 1, t + 1]) for t in sorted(set(M51) | set(N52)) if t < 78]
def keys():
    out = [l for l in S51.keys() if not l.startswith('MGS2_M51_CYCLE=')]
    return out + ['MGS2_M51_CYCLE=' + ','.join('%x' % m51(t) for t in range(N)), 'MGS2_N52_CYCLE=' + ','.join('%d' % n52(t) for t in range(N))]
for t, nb in pairs():
    for u in nb: assert m51(u) == 0 and n52(u) == 0 and lever(u) == lever(t) and S50.rate(u) == S50.rate(t) and S50.dry(u) == S50.dry(t), (t, u)
if __name__ == '__main__':
    m = sys.argv[1] if len(sys.argv) > 1 else 'keys'
    if m == 'keys': print('\n'.join(keys()))
    elif m == 'table':
        print('turn | vblanks | MGS2_OPT2_CYCLE word | MGS2_M51_CYCLE | MGS2_N52_CYCLE | turn (rate, dry, R, lever) | scene')
        for t in range(60, N): print('t%-2d | %d-%d | %s | %x | %d | %s | %s' % (t, 24000 + 100 * t, 24099 + 100 * t, word(t), m51(t), n52(t), name(t), S50.scene(t)))
