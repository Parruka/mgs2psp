"""sched50.py (gl50; attic/gl50/state.md): gl49's turn table (build_gl49/tools/sched49.py) unchanged to t64 (vb 30,500; the half-rate probe
t55-t63 and t64 F, every word with lever R OFF), then the rain wait (Snake standing to 31,800: the pad's events after vb 30,500 are 1,300
vblanks later, build_gl50/pad/pad_s1300.txt = gl49's) with LEVER R (runtime/host_time.h OPT2_R50, bit 30 = 0x40000000 of the
MGS2_OPT2_CYCLE word) in alternate turns, mostly at half rate, then gl49's walk t78 / t79 with digests.  Lever S was dropped (README).
  rain wait, Snake standing:  t55 F  t56 H  t57 F  t58 H  t59 F  t60 H  t61 F  t62 H  t63 F  t64 F      (gl48's probe, R off: as gl49)
                              t65 H  t66 HR t67 H  t68 HR t69 H                                           (half rate, plain)
                              t70 DH t71 DHR t72 DH t73 DHR t74 DH                                        (half rate, dry)
                              t75 F  t76 FR t77 F                                                          (full rate, plain)
  the walk (pad from 31,801): t78 F with digests, t79 DF with digests (R off; as gl49)
The rate: the game's wait word 0x18db74 (MGS2_POKE): gl48's 8 entries, then 30,500 = 2 (half rate from t65) and 31,500 = 0 (full from
t75); entries 9 and 10 by psp/fpg49.c as gl49's.  Pairs: each R turn against the mean of its two neighbours of the same rate and kind
(t66: t65 t67; t68: t67 t69; t71: t70 t72; t73: t72 t74; t76: t75 t77).  Ties to gl49: t0-t64 the same words but bit 30 (unused by gl49,
set in all its words), so hashes to vb 30,500 = gl49's hashref; t65, t67, t69 plain H and t70, t72, t74 DH against gl49's plain H t71
t73 t75 t77 and DH t72 t74 t76; t75 t77 F against gl49's F turns.
sched50.py keys | table | pokes | py"""
import sys
sys.path.insert(0, '/home/claude/main/build_gl49/tools'); sys.path.insert(0, '/home/claude/main/build_gl48/tools'); sys.path.insert(0, '/home/claude/main/build_gl45/tools')
import sched49 as S49
import sched48 as S48
import sched45 as S45
from sched45 import BOUND, NGE, root, opt2, KN
N = 80
P0, WAIT_ADDR = S48.P0, S48.WAIT_ADDR
R50 = 0x40000000
RT = (66, 68, 71, 73, 76)                       # lever R on
HT = S48.HT + (65, 66, 67, 68, 69)              # plain half rate (gl48's probe H turns, then t65-t69)
DH = (70, 71, 72, 73, 74)                       # dry, half rate
DF = (79,)                                      # dry, full rate (the walk, digests)
DIGON = (78, 79)
DRYW, PLAINW = '3eb', 'b'
POKES = list(S48.POKES) + [(30500, 2), (31500, 0)]
assert len(POKES) == 10                         # boot.c ee_poke 8 + psp/fpg49.c (24); the twin's 32
K = dict(S49.K)
def rate(t): return 'half' if t in HT or t in DH else 'full'
def dry(t): return t in DF or t in DH
def lever(t): return t in RT
def name(t):
    if t < P0: return '-'
    return ('D' if dry(t) else '') + ('H' if rate(t) == 'half' else 'F') + ('R' if lever(t) else '')
def word(t): return '%08x' % ((int(opt2(K[t]), 16) & ~R50) | (R50 if lever(t) else 0))
def pairs():
    out = []
    for t in RT:
        out.append((t, [u for u in (t - 1, t + 1) if not lever(u) and rate(u) == rate(t) and dry(u) == dry(t) and u not in DIGON]))
    return out
def hpairs(): return S48.pairs()
def scene(t):
    if t < 65: return S45.scene(t)
    if t <= 77: return 'rain wait (Snake standing)'
    return 'the walk (pad from 31,801)'
def stretch(t): return S45.stretch(t) if t < 65 else 'rain wait' if t <= 77 else 'walk'
def dig(t): return 0 if t in DIGON else 1 if t >= 65 else S45.dig(t)
def xp(t): return 7 if t in DIGON else 3 if t >= 65 else S45.xp(t)
SHOTS = S49.SHOTS
def keys():
    ks = [K[t] for t in range(N)]
    return ['MGS2_OPT_CYCLE=24000:100:' + ','.join(['ffffffff'] * N),
            'MGS2_OPT2_CYCLE=' + ','.join(word(t) for t in range(N)),
            'MGS2_HALF_CYCLE=' + ','.join(DRYW if dry(t) else PLAINW for t in range(N)),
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
        print('turn | vblanks | kind | MGS2_OPT2_CYCLE word | turn (rate, dry, R) | MGS2_HALF_CYCLE | digests | shots | scene')
        for t in range(N):
            lo = 24000 + 100 * t; sh = ' '.join(str(s) for s in SHOTS if lo <= s < lo + 100) or '-'
            print('t%-2d | %d-%d | %s | %s | %s | %s | %s | %s | %s' % (t, lo, lo + 99, KN[K[t]], word(t), name(t), DRYW if dry(t) else PLAINW,
                  ('on' if t in DIGON else 'off') if t >= 65 else S45.digtxt(t), sh, scene(t)))
    elif m == 'py': print(repr([(t, 24000 + 100 * t, K[t], BOUND[root(K[t])], NGE[root(K[t])], word(t), dig(t), xp(t), scene(t), stretch(t),
                                rate(t) if t >= P0 else '', dry(t), lever(t)) for t in range(N)]))
