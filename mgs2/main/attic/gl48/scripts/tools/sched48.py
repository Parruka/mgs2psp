"""sched48.py (gl48, the SPEED PROBE; attic/gl48/state.md): gl45's turn table (build_gl45/tools/sched45.py) to t54, then the probe.
The probe starts at vb 29,500 (t55), right after that vblank's state hash (boot.c: the hash is taken in the vblank hook before ee_poke), so
the hashes to vb 29,500 are gl45's (hashref_gl45, 298f4eab) and every later check is against gl48's own twin reference.
From t55 every turn is K-N2BV + ALL (kind 'L', MGS2_OPT2 effff9ff = e07ff9ff + the cuts 0f800000: every cut on, as gl45's rain ALL turns).
The game's own wait word 0x18db74 (the minimum vblanks a step) is set by MGS2_POKE (boot.c ee_poke: at most 8 entries) at the start of
these vblanks: 2 (half rate: one logic step a picture, NO half-rate site fixes: the game runs slow) in t56, t58, t60, t62; 0 (the deck's
full-rate word, gl47's steps.csv 'wait' column in the rain) from t57, t59, t61, t63 on.  So in the rain wait:
  t55 F (the common point: the full-rate game's state at 29,500)  t56 H  t57 F  t58 H  t59 F  t60 H  t61 F  t62 H  t63 F  t64 F
and full rate to the end (t65-t73 F; t65 is where Snake starts to walk: pad press at 30,501).  Pairs: each H turn against the mean of its
two F neighbours (t56: t55 t57; t58: t57 t59; t60: t59 t61; t62: t61 t63).  Digests in t67 and t73 as gl45 (full rate, after the probe).
sched48.py keys | table | pokes | py"""
import sys
sys.path.insert(0, '/home/claude/main/build_gl45/tools')
import sched45 as S45
from sched45 import N, BOUND, NGE, root, opt2, dig, xp, SHOTS, KN, LBITS, LEV, DIGON, NOBASE
P0 = 55                          # the probe's first turn (vb 29,500)
PVB = 24000 + 100 * P0           # 29,500: the last hash compared with hashref_gl45 is this vblank's
HT = (56, 58, 60, 62)            # half-rate turns (wait word 2)
FT = (55, 57, 59, 61, 63, 64)    # full-rate probe turns of the rain wait (t64 the last before Snake walks)
WAIT_ADDR = 0x18db74
POKES = []
for t in HT: POKES += [(24000 + 100 * t, 2), (24000 + 100 * (t + 1), 0)]
assert len(POKES) <= 8           # boot.c ee_poke takes 8
K = dict(S45.K)
for t in range(P0, N): K[t] = 'L'
def rate(t): return 'half' if t in HT else 'full'
def pairs(): return [(t, [t - 1, t + 1]) for t in HT]
def scene(t): return S45.scene(t)
def stretch(t): return S45.stretch(t)
def keys():
    ks = [K[t] for t in range(N)]
    return ['MGS2_OPT_CYCLE=24000:100:' + ','.join(['ffffffff'] * N),
            'MGS2_OPT2_CYCLE=' + ','.join(opt2(k) for k in ks),
            'MGS2_HALF_CYCLE=' + ','.join(['b'] * N),
            'MGS2_BOUND_CYCLE=' + ''.join(str(BOUND[root(k)]) for k in ks),
            'MGS2_NGE_CYCLE=' + ''.join(str(NGE[root(k)]) for k in ks),
            'MGS2_NAT_F1_CYCLE=' + '1' * N,
            'MGS2_DIG_CYCLE=' + ''.join(str(dig(t)) for t in range(N)),
            'MGS2_XP_CYCLE=' + ''.join(str(xp(t)) for t in range(N)),
            'MGS2_POKE=' + ','.join('%d:%x:%x' % (vb, WAIT_ADDR, w) for vb, w in POKES)]
if __name__ == '__main__':
    m = sys.argv[1] if len(sys.argv) > 1 else 'keys'
    if m == 'keys': print('\n'.join(keys()))
    elif m == 'pokes': print(POKES)
    elif m == 'table':
        print('turn | vblanks | kind | MGS2_OPT2_CYCLE word | rate (wait word) | digests | shots | scene')
        for t in range(N):
            lo = 24000 + 100 * t; sh = ' '.join(str(s) for s in SHOTS if lo <= s < lo + 100) or '-'
            print('t%-2d | %d-%d | %s | %s | %s | %s | %s | %s' % (t, lo, lo + 99, KN[K[t]], opt2(K[t]), ('half (2)' if t in HT else 'full (0)') if t >= P0 else '-',
                  S45.digtxt(t), sh, scene(t)))
    elif m == 'py': print(repr([(t, 24000 + 100 * t, K[t], BOUND[root(K[t])], NGE[root(K[t])], opt2(K[t]), dig(t), xp(t), scene(t), stretch(t), rate(t) if t >= P0 else '') for t in range(N)]))
