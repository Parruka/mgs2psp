"""sched49.py (gl49; attic/gl49/state.md): gl48's turn table (build_gl48/tools/sched48.py: gl45's to t54, the half-rate probe t55-t63, t64 F)
unchanged to t64 (vb 30,500), then the DRY-DECK turns, the run to vb 32,000 (t79; 80 turns).
The pad: every event after vb 30,500 moved 1,300 vblanks later (build_gl49/pad/pad_s1300.txt, the twin's x1300 arm: lines to 30,500 =
gl48's, the twin runs to 32,057), so Snake stands in the rain wait to 31,800 (gl48: to 30,500) and walks from 31,801.
Every turn from t55 is K-N2BV + ALL (kind 'L', MGS2_OPT2 effff9ff) as gl48's.  A dry turn adds DRY (MGS2_HALF_CYCLE 3eb = gl48's 'b' + the
dry bits 0x3e0 of boot/dry49.h: still ropes, fixed lamps, no sea, no rain, no thunder flash or chimney smoke; 'b' keeps the trail off).
The rate is the game's wait word 0x18db74 (MGS2_POKE: gl48's 8 entries, then 31,100 = 2 and 31,800 = 0; entries 9-10 by psp/fpg49.c).
  rain wait, Snake standing:  t55 F  t56 H  t57 F  t58 H  t59 F  t60 H  t61 F  t62 H  t63 F  t64 F        (gl48's probe)
                              t65 DF t66 F  t67 DF t68 F  t69 DF t70 F                                     (dry, full rate)
                              t71 H  t72 DH t73 H  t74 DH t75 H  t76 DH t77 H                              (dry, half rate)
  the walk (pad from 31,801): t78 F with digests, t79 DF with digests
Pairs: each DF / DH against the mean of its plain neighbours of the same rate (t65: t64 t66; t67: t66 t68; t69: t68 t70; t72: t71 t73;
t74: t73 t75; t76: t75 t77); gl48's H pairs as before.  Shots: gl48's to 29,502 (the later ones were the walk's, which now starts at
31,801), then 31,850 (t78) and 31,950 (t79).
sched49.py keys | table | pokes | py"""
import sys
sys.path.insert(0, '/home/claude/main/build_gl48/tools'); sys.path.insert(0, '/home/claude/main/build_gl45/tools')
import sched48 as S48
import sched45 as S45
from sched45 import BOUND, NGE, root, opt2, KN, LBITS
N = 80
P0, PVB, WAIT_ADDR = S48.P0, S48.PVB, S48.WAIT_ADDR
SHIFT_VB, SHIFT = 30500, 1300            # the pad's events after vb 30,500 moved 1,300 vblanks later
HT = S48.HT + (71, 73, 75, 77)           # plain half-rate turns
DF = (65, 67, 69, 79)                    # dry, full rate (t79 with digests)
DH = (72, 74, 76)                        # dry, half rate
DIGON = (78, 79)
DRYW, PLAINW = '3eb', 'b'
POKES = list(S48.POKES) + [(31100, 2), (31800, 0)]
assert len(POKES) <= 32                  # boot.c ee_poke 8 + psp/fpg49.c 24 (the twin's boot_x86.c ee_poke 32)
K = dict(S45.K)
for t in range(P0, N): K[t] = 'L'
def rate(t): return 'half' if t in HT or t in DH else 'full'
def dry(t): return t in DF or t in DH
def name(t):
    if t < P0: return '-'
    return ('D' if dry(t) else '') + ('H' if rate(t) == 'half' else 'F')
def pairs():                             # (dry turn, its plain neighbours of the same rate), digest turns out
    out = []
    for t in DF + DH:
        if t in DIGON: continue
        out.append((t, [u for u in (t - 1, t + 1) if P0 <= u < N and not dry(u) and rate(u) == rate(t) and u not in DIGON]))
    return out
def hpairs(): return S48.pairs()         # gl48's probe pairs (H against its F neighbours)
def scene(t):
    if t < 65: return S45.scene(t)
    if t <= 77: return 'rain wait (Snake standing; gl48: the walk)'
    return 'the walk (pad from 31,801)'
def stretch(t): return S45.stretch(t) if t < 65 else 'dry rain wait' if t <= 77 else 'walk'
def dig(t): return 0 if t in DIGON else 1
def xp(t): return 7 if t in DIGON else 3
SHOTS = tuple(s for s in S45.SHOTS if s <= 29502) + (31850, 31950)
def keys():
    ks = [K[t] for t in range(N)]
    return ['MGS2_OPT_CYCLE=24000:100:' + ','.join(['ffffffff'] * N),
            'MGS2_OPT2_CYCLE=' + ','.join(opt2(k) for k in ks),
            'MGS2_HALF_CYCLE=' + ','.join(DRYW if dry(t) else PLAINW for t in range(N)),
            'MGS2_BOUND_CYCLE=' + ''.join(str(BOUND[root(k)]) for k in ks),
            'MGS2_NGE_CYCLE=' + ''.join(str(NGE[root(k)]) for k in ks),
            'MGS2_NAT_F1_CYCLE=' + '1' * N,
            'MGS2_DIG_CYCLE=' + ''.join(str(dig(t) if t >= 65 else S45.dig(t)) for t in range(N)),
            'MGS2_XP_CYCLE=' + ''.join(str(xp(t) if t >= 65 else S45.xp(t)) for t in range(N)),
            'MGS2_POKE=' + ','.join('%d:%x:%x' % (vb, WAIT_ADDR, w) for vb, w in POKES)]
if __name__ == '__main__':
    m = sys.argv[1] if len(sys.argv) > 1 else 'keys'
    if m == 'keys': print('\n'.join(keys()))
    elif m == 'pokes': print(POKES)
    elif m == 'table':
        print('turn | vblanks | kind | MGS2_OPT2_CYCLE word | turn (rate, dry) | MGS2_HALF_CYCLE | digests | shots | scene')
        for t in range(N):
            lo = 24000 + 100 * t; sh = ' '.join(str(s) for s in SHOTS if lo <= s < lo + 100) or '-'
            print('t%-2d | %d-%d | %s | %s | %s | %s | %s | %s | %s' % (t, lo, lo + 99, KN[K[t]], opt2(K[t]), name(t), DRYW if dry(t) else PLAINW,
                  ('on' if t in DIGON else 'off') if t >= 65 else S45.digtxt(t), sh, scene(t)))
    elif m == 'py': print(repr([(t, 24000 + 100 * t, K[t], BOUND[root(K[t])], NGE[root(K[t])], opt2(K[t]), dig(t) if t >= 65 else S45.dig(t),
                                xp(t) if t >= 65 else S45.xp(t), scene(t), stretch(t), rate(t) if t >= P0 else '', dry(t)) for t in range(N)]))
