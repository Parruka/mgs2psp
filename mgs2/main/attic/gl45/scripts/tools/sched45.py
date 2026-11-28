"""sched45.py (gl45; attic/gl45/state.md): the turn table of the measurement build gl45.  gl45's cuts, each behind its own bits of MGS2_OPT2
(runtime/host_time.h; a bit SET = the cut on in that turn):
  F  bit 23 (00800000)  the runtime's fast path for the scratchpad DMA (boot/f45_spr.h)
  P  bits 24, 25 (03000000)  a: the old people builder 0x12e8b8 returns at once on unshown steps of native-people turns; b: the cheaper
     reuse check of the native people
  S  bits 26, 27 (0c000000)  unshown-step returns of StoreMatrixObjs 0x120860 (26) and the sea's builder 0x13bf78 (27)
     (bit 28, DG_WritePrimPacks 0x12d910: DROPPED, never set)
Kinds (each lever kind is read against its base kind):
  A  K-A anchor (everything drawn, today's path; B, V, F, P, S off)        7  K7 anchor (nothing drawn)
  2  K-N2, the deck's base (ship + people native)                          f p s a  K-N2 + F / + P / + S / + all three
  C  K-N2B anchor (gl44's K-N2B: native + B, bound 4; V off)               c  K-N2BV, the rain's base (gl44's best kind)
  F P S L  K-N2BV + F / + P / + S / + all three
Words: e01ff9ff (B, V and the cuts off: gl44's ff9ff9ff with bits 23-28 clear); B e03ff9ff; B + V e07ff9ff; then the lever's bits.
The deck t0-t49: gl44's anchors K-A t0, t2 and K7 t19, t39, t49; every other turn K-N2, a lever in every second one where both
neighbours are K-N2 (t9, t10 both base so no lever sits in t10's change of scene): 20 lever turns, 'a' 6, 'f' 5, 'p' 5, 's' 4
(21 were asked; f's t21 and p's t47 are change-of-scene turns: weaker pairs).
The rain wait t50-t67: t57 the one K-N2B anchor (a K-N2B turn of gl44's), t67 K-N2BV with digests (t55 would cost a lever turn: with
t55 at most 6 lever turns have two neighbours, with t67 seven), the rest K-N2BV with a lever in every second turn: 7 lever
turns, 'L' 3 (t53, t59, t65), 'F' 2 (t51, t63), 'P' 1 (t55), 'S' 1 (t61) (9 were asked; ALL and the rain favoured).  t50 is no base
neighbour (NOBASE: the rain begins during it), so t51's pair has ONE neighbour (t52): F sits there, the lever with the most other pairs,
and ALL has three pairs with two neighbours.  The walk t68-t72: c L c L c; t73 'L' with digests.
The PGO training's cfg (pgokeys) keeps the table's first form in the rain (RAIN_PGO: ALL in t51, F in t53): the trainings ran with it.
sched45.py keys | pgokeys | table | pairs | count | py"""
import sys
DECK = ('A2A2a2f2p22s2a2f2p27'      # t0-t19
        '2f2a2s2p2a2f2s2a2p27'      # t20-t39
        '2a2f2s2p27')               # t40-t49
RAIN = ('cFcLcPc' + 'C' + 'cLcScFcLc' + 'c'   # t50-t67 (t57 the anchor, t67 digests)
        'cLcLc' + 'L')                        # t68-t73
RAIN_PGO = 'cLcFcPc' + 'C' + 'cLcScFcLc' + 'c' + 'cLcLc' + 'L'   # the PGO training's rain turns: the table's first form (F and ALL in each other's place in t51 / t53), kept because the trainings ran with it
NOBASE = (50,)                 # t50: the rain begins during it (the model's main 55 ms a step against 94 in t52): not a base neighbour of a pair
DIGON = (67, 73)               # whole turns with digests: t67 K-N2BV (base), t73 K-N2BV + all
N = 74
assert len(DECK) == 50 and len(RAIN) == 24
K = {t: DECK[t] for t in range(50)}; K.update({50 + i: c for i, c in enumerate(RAIN)}); assert sorted(K) == list(range(N))
KP = dict(K); KP.update({50 + i: c for i, c in enumerate(RAIN_PGO)}); assert len(RAIN_PGO) == 24
# the PGO training's turns past t73 (to vb 37,800): the deck's kinds, the new code in the counts
PGOX = 'a2ARaN'
def scene(t):
    if t == 0 or t == 10 or t in (20, 21): return 'deck, change of scene'
    if 1 <= t <= 9: return 'first deck scene'
    if 11 <= t <= 19: return 'deck (first play)'
    if 22 <= t <= 46: return 'steady deck'
    if 47 <= t <= 49: return 'change of scene'
    if t == 50: return 'rain begins'
    if 51 <= t <= 54: return 'rain wait, first turns'
    if 55 <= t <= 65: return 'rain wait'
    if t in (66, 67): return 'rain wait (heavier)'
    if 68 <= t <= 72: return 'rain walk'
    return 'the walk ends'
def stretch(t): return 'deck' if t < 50 else 'rain wait' if t < 68 else 'walk'
LEV = {'f': 0x00800000, 'p': 0x03000000, 's': 0x0c000000, 'a': 0x0f800000}            # the lever's bits
BASE = {'f': '2', 'p': '2', 's': '2', 'a': '2', 'F': 'c', 'P': 'c', 'S': 'c', 'L': 'c'}   # the kind each is read against
LBITS = {'f': LEV['f'], 'p': LEV['p'], 's': LEV['s'], 'a': LEV['a'], 'F': LEV['f'], 'P': LEV['p'], 'S': LEV['s'], 'L': LEV['a']}
LNAME = {'f': 'F', 'p': 'P', 's': 'S', 'a': 'ALL', 'F': 'F', 'P': 'P', 'S': 'S', 'L': 'ALL'}
ALLK = 'A72fpsaNRCcFPSL'
def root(k): return BASE.get(k, k)        # the kind without the lever
BOUND = {'A': 0, 'N': 0, '2': 0, 'R': 9, '7': 7, 'C': 4, 'c': 4}
NGE = {'A': 0, 'N': 1, '2': 2, 'R': 2, '7': 0, 'C': 2, 'c': 2}
W0, WB, WBV = 0xe01ff9ff, 0xe03ff9ff, 0xe07ff9ff
ALLOWED = set('%08x' % (b | l) for b in (W0, WB, WBV) for l in (0, LEV['f'], LEV['p'], LEV['s'], LEV['a']))
def opt2(k):
    w = WBV if root(k) == 'c' else WB if root(k) == 'C' else W0
    return '%08x' % (w | LBITS.get(k, 0))
KN = {'A': 'K-A all drawn, today', 'N': 'K-N1 ship native', '2': 'K-N2 ship+people native', 'R': 'K-N2R native, bound 9', '7': 'K7 nothing drawn',
      'C': 'K-N2B native + B, bound 4', 'c': 'K-N2BV K-N2B + V44',
      'f': 'K-N2 + F', 'p': 'K-N2 + P', 's': 'K-N2 + S', 'a': 'K-N2 + ALL', 'F': 'K-N2BV + F', 'P': 'K-N2BV + P', 'S': 'K-N2BV + S', 'L': 'K-N2BV + ALL'}
def dig(t): return 0 if t in DIGON else 1
def xp(t): return 7 if t in DIGON else 3
def digtxt(t):
    lo = 24000 + 100 * t
    if lo + 99 < 29490: return 'none (before 29,490)'
    return 'on' if t in DIGON else 'off'
SHOTS = (8762, 10518, 15763, 23265, 24246, 24786, 29502, 30502, 30548, 30646, 30724, 30826, 30926, 31048, 31114, 31264)
def onoff(k, bits): return 'on' if LBITS.get(k, 0) & bits == bits else 'off'
# the pairs to read: (lever turn, kind, its neighbours of the base kind in the same stretch), digest turns left out
def pairs():
    out = []
    for t in range(N):
        k = K[t]
        if k in BASE and t not in DIGON:
            nb = [u for u in (t - 1, t + 1) if 0 <= u < N and K[u] == BASE[k] and u not in DIGON and u not in NOBASE and stretch(u) == stretch(t)]
            out.append((t, k, nb))
    return out
def keys(n=N):
    ks = [(K[t] if n == N else KP[t]) if t < N else PGOX[(t - N) % len(PGOX)] for t in range(n)]
    for k in ks: assert opt2(k) in ALLOWED
    return ['MGS2_OPT_CYCLE=24000:100:' + ','.join(['ffffffff'] * N),
            'MGS2_OPT2_CYCLE=' + ','.join(opt2(k) for k in ks),
            'MGS2_HALF_CYCLE=' + ','.join(['b'] * N),
            'MGS2_BOUND_CYCLE=' + ''.join(str(BOUND[root(k)]) for k in ks),
            'MGS2_NGE_CYCLE=' + ''.join(str(NGE[root(k)]) for k in ks),
            'MGS2_NAT_F1_CYCLE=' + '1' * N,
            'MGS2_DIG_CYCLE=' + ''.join(str(dig(t)) for t in range(N)),
            'MGS2_XP_CYCLE=' + ''.join(str(xp(t)) for t in range(N))]
if __name__ == '__main__':
    m = sys.argv[1] if len(sys.argv) > 1 else 'keys'
    if m == 'keys': print('\n'.join(keys()))
    elif m == 'pgokeys': print('\n'.join(keys(128)))
    elif m == 'table':
        print('turn | vblanks | kind | MGS2_OPT2_CYCLE word | B | V44 | F | P | S | MGS2_NGE_CYCLE | MGS2_BOUND_CYCLE | XP | digests | shots | scene')
        for t in range(N):
            lo = 24000 + 100 * t; sh = ' '.join(str(s) for s in SHOTS if lo <= s < lo + 100) or '-'; k = K[t]
            print('t%-2d | %d-%d | %s | %s | %s | %s | %s | %s | %s | %d | %d | %d | %s | %s | %s' % (t, lo, lo + 99, KN[k], opt2(k), 'on' if root(k) in 'Cc' else 'off',
                  'on' if root(k) == 'c' else 'off', onoff(k, LEV['f']), onoff(k, LEV['p']), onoff(k, LEV['s']), NGE[root(k)], BOUND[root(k)], xp(t), digtxt(t), sh, scene(t)))
    elif m == 'pairs':
        for t, k, nb in pairs(): print('t%-2d %-16s %-24s next to %s %s' % (t, KN[k], scene(t), KN[BASE[k]].split(' ')[0], ' '.join('t%d' % u for u in nb) or '-'))
    elif m == 'count':
        for part in ('deck', 'rain wait', 'walk'):
            c = {}; cp = {}; c1 = {}
            for t in range(N):
                if stretch(t) != part: continue
                c[K[t]] = c.get(K[t], 0) + 1
            for t, k, nb in pairs():
                if stretch(t) != part: continue
                if len(nb) == 2: cp[k] = cp.get(k, 0) + 1
                elif nb: c1[k] = c1.get(k, 0) + 1
            print('%-9s turns: %s; lever turns between two base turns (digest turns out): %s; with one: %s' % (part, ', '.join('%s %d' % (k, c[k]) for k in ALLK if k in c),
                  ', '.join('%s %d' % (k, cp[k]) for k in ALLK if k in cp) or '-', ', '.join('%s %d' % (k, c1[k]) for k in ALLK if k in c1) or '-'))
    elif m == 'py': print(repr([(t, 24000 + 100 * t, K[t], BOUND[root(K[t])], NGE[root(K[t])], opt2(K[t]), dig(t), xp(t), scene(t), stretch(t)) for t in range(N)]))
