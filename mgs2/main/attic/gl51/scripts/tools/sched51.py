"""sched51.py (gl51; attic/gl51/state.md 8): gl50's turn table (build_gl50/tools/sched50.py) with the same pokes, dry words, digests and
pad (so the game's state hash is gl50's hashref_gl50 everywhere: lever R and M51 are exact), lever R moved and M51 (MGS2_M51_CYCLE, new:
bit 1 texture by record, bit 2 the lane calls' A+D packets in line; bit 4 left out) added in the rain wait and the walk:
  half rate, plain, R off:  t65 H m0   t66 H m1   t67 H m0   t68 H m3   t69 H m0
  half rate, dry,  R on:    t70 DHR m0 t71 DHR m1 t72 DHR m0 t73 DHR m3 t74 DHR m0
  full rate, plain, R off:  t75 F m0   t76 F m3   t77 F m0
  the walk (digests):       t78 F m0   t79 DF m3   (R off; t79: the lists with every bit against the twin's on the PSP)
Pairs: each M51 turn against the mean of its two neighbours (m0, same rate, dry and R).  t0-t64: gl50's words (R off), m0.
sched51.py keys | table"""
import sys
sys.path.insert(0, '/home/claude/main/build_gl50/tools'); sys.path.insert(0, '/home/claude/main/build_gl49/tools'); sys.path.insert(0, '/home/claude/main/build_gl48/tools'); sys.path.insert(0, '/home/claude/main/build_gl45/tools')
import sched50 as S50
N = S50.N; R50 = S50.R50; W50 = S50.word   # (gl50's word, kept: turnchk51.py swaps S50.word)
M51 = {66: 1, 68: 3, 71: 1, 73: 3, 76: 3, 79: 3}
RT = (70, 71, 72, 73, 74)
def m51(t): return M51.get(t, 0)
def lever(t): return t in RT
def word(t): return '%08x' % ((int(W50(t), 16) & ~R50) | (R50 if lever(t) else 0))
def name(t):
    if t < S50.P0: return '-'
    return ('D' if S50.dry(t) else '') + ('H' if S50.rate(t) == 'half' else 'F') + ('R' if lever(t) else '') + ' m%d' % m51(t)
def pairs():
    return [(t, [t - 1, t + 1]) for t in sorted(M51) if t < 78]
def keys():
    out = []
    for l in S50.keys():
        if l.startswith('MGS2_OPT2_CYCLE='): l = 'MGS2_OPT2_CYCLE=' + ','.join(word(t) for t in range(N))
        out.append(l)
    return out + ['MGS2_M51_CYCLE=' + ','.join('%x' % m51(t) for t in range(N))]
for t, nb in pairs():
    for u in nb: assert m51(u) == 0 and lever(u) == lever(t) and S50.rate(u) == S50.rate(t) and S50.dry(u) == S50.dry(t), (t, u)
if __name__ == '__main__':
    m = sys.argv[1] if len(sys.argv) > 1 else 'keys'
    if m == 'keys': print('\n'.join(keys()))
    elif m == 'table':
        print('turn | vblanks | MGS2_OPT2_CYCLE word | MGS2_M51_CYCLE | turn (rate, dry, R, M51) | scene')
        for t in range(60, N): print('t%-2d | %d-%d | %s | %x | %s | %s' % (t, 24000 + 100 * t, 24099 + 100 * t, word(t), m51(t), name(t), S50.scene(t)))
