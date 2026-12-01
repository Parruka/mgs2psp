"""turnchk51.py LOG (gl51: turnchk50.py with the OPT2 words of tools/sched51.py: bit 30 = lever R set in t70-t74 only).
turnchk50.py LOG (gl50: turnchk49.py against tools/sched50.py: the OPT2 word of each turn is sched50.word(t) (bit 30 = lever R set
in t66 t68 t71 t73 t76 only); every half-rate turn, plain (t56 t58 t60 t62 t65-t69) or dry (t70-t74), must show no P / S returns.
turnchk49.py: (gl49: turnchk48.py against tools/sched49.py: 80 turns, the run ends at vb 32,000 (t79's lines would come at
t80); every half-rate turn, plain (t56 t58 t60 t62 t71 t73 t75 t77) or dry (t72 t74 t76), must show no P / S returns; the dry turns' own
counters are the 'dry49 turn' lines (rd49pc.py).  turnchk48.py: (gl48: turnchk45.py against tools/sched48.py: from t55 every turn K-N2BV + ALL; the run ends at vb 30,800, so its last turn
is t67, whose lines would come at the next turn; in the HALF-RATE turns t56 t58 t60 t62 every step is shown, so P's builder returns and
S's StoreMatrixObjs returns must be 0 there (a check that the wait word held), > 0 in the full-rate rain turns as before.  gl45's notes: turnchk45.py LOG (gl45, python3 -I): each of gl45's 74 turns in a log (the PSP's, the emulator's, or the twin's) against tools/sched45.py:
the OPT2 word in force ('gl41 levers vb 24100+100t: opt2 W', the PSP only), and the turn lines of B ('b43 turn vb a-b: B on/off'), V44
('v44 turn vb a-b: V44 on/off; line_sph stubbed S, by G0 G; rain.c entries skipped K, in place and run R; short tails T, placed first P')
and gl45's cuts ('g45 turn vb a-b: F on/off, PA .., PB .., S sm .. sea ..; F stores N, transfers N, given to the general path N; P builder
calls returned on reduced calls N, run there N; S returns: StoreMatrixObjs N, sea N'; printed only for a turn with a cut on or a counter
moved), with a = 24001 + 100 t (t73's lines come at the next turn: the PSP's run ends at 31,400 without them).
A V turn must show V44 on, S > 0, G = 0, K > 0, R = 0; a turn without V: V44 off, S = 0, K = 0; T = 0 always.  A B turn must show B on,
a turn without B (rain turns) B off.  A turn with F: F on, stores > 0, transfers > 0; with P: PA on and PB on, returned > 0 (its people
are native); with S: sm on and sea on, StoreMatrixObjs returns > 0 (the sea's may be 0: no sea in the steady deck); a turn without a
lever: no g45 line, or one with everything off and 0.  The returns must be > 0 only in the rain (t50 on): the steady deck's
pipeline has no call on a step that is not shown, so P's and S's returns are 0 there.  Prints the table and the mismatches."""
import sys, os, re, gzip
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, '/home/claude/main/build_gl50/tools'); import sched50 as S
sys.path.insert(0, '/home/claude/main/build_gl51/tools'); import sched51 as S51; S.word = S51.word   # gl51
LAST = 79
HALF = tuple(S.HT) + tuple(S.DH)
p = sys.argv[1]; f = gzip.open(p, 'rt', errors='replace') if p.endswith('.gz') else open(p, errors='replace')
LV = {}; B = {}; V = {}; G = {}
for l in f:
    m = re.match(r'gl41 levers vb (\d+): opt2 ([0-9a-f]{8})', l)
    if m: LV[int(m.group(1))] = m.group(2); continue
    m = re.match(r'b43 turn vb (\d+)-(\d+): B (on|off)', l)
    if m: B[int(m.group(1))] = m.group(3); continue
    m = re.match(r'v44 turn vb (\d+)-(\d+): V44 (on|off); line_sph stubbed (\d+), by G0 (\d+); rain.c entries skipped (\d+), in place and run (\d+); short tails (\d+), placed first (\d+)', l)
    if m: V[int(m.group(1))] = (m.group(3),) + tuple(int(x) for x in m.group(4, 5, 6, 7, 8, 9)); continue
    m = re.match(r'g45 turn vb (\d+)-(\d+): F (on|off), PA (on|off), PB (on|off), S sm (on|off) sea (on|off); F stores (\d+), transfers (\d+), given to the general path (\d+); '
                 r'P builder calls returned on reduced calls (\d+), run there (\d+); S returns: StoreMatrixObjs (\d+), sea (\d+)', l)
    if m: G[int(m.group(1))] = (m.group(3, 4, 5, 6, 7), tuple(int(x) for x in m.group(8, 9, 10, 11, 12, 13, 14)))
bad = []; nw = nb = nv = ng = 0; tot = [0] * 6; gt = [0] * 7
print('turn kind word(sched) word(log) B(log) V44(log) [stubbed byG0 skipped run tails first] | F PA PB sm sea [stores transfers general returned run-there SM sea]')
for t in range(LAST + 1):
    k = S.K[t]; w = S.word(t); a = 24001 + 100 * t; lw = LV.get(a + 99, '-'); b = B.get(a, '-'); v = V.get(a); g = G.get(a)
    if lw != '-':
        nw += 1
        if lw != w: bad.append((t, 'word %s, the schedule %s' % (lw, w)))
    isB = S.root(k) in 'Cc'; isV = S.root(k) == 'c'; lb = S.S45.LBITS.get(k, 0)
    want = tuple('on' if lb & m else 'off' for m in (0x00800000, 0x01000000, 0x02000000, 0x04000000, 0x08000000))
    if b != '-':
        nb += 1
        if (b == 'on') != isB: bad.append((t, 'B %s' % b))
    if v:
        nv += 1; tot = [x + y for x, y in zip(tot, v[1:])]
        if (v[0] == 'on') != isV: bad.append((t, 'V44 %s' % v[0]))
        if isV and not (v[1] > 0 and v[2] == 0 and v[3] > 0 and v[4] == 0): bad.append((t, 'V turn counters %s' % (v[1:],)))
        if not isV and (v[1] or v[3]): bad.append((t, 'stubbed or skipped without V %s' % (v[1:],)))
        if v[5]: bad.append((t, 'short tails %d' % v[5]))
    elif isV and t >= 50 and t < LAST: bad.append((t, 'no v44 turn line'))   # (the last turn's line comes at the next turn: none on the PSP, whose run ends at 31,400)
    if g:
        ng += 1; gt = [x + y for x, y in zip(gt, g[1])]; c = g[1]
        if g[0] != want: bad.append((t, 'g45 switches %s, the schedule %s' % (g[0], want)))
        if lb & 0x00800000 and not (c[0] > 0 and c[1] > 0): bad.append((t, 'F on, counters %s' % (c[:3],)))
        if not lb & 0x00800000 and (c[0] or c[1] or c[2]): bad.append((t, 'F off, counters %s' % (c[:3],)))
        if lb & 0x01000000 and t >= 50 and t not in HALF and not c[3] > 0: bad.append((t, 'P on in the rain, returned %d' % c[3]))
        if t in HALF and (c[3] or c[5] or c[6]): bad.append((t, 'a half-rate turn with returns on steps not shown: P %d, S %d %d' % (c[3], c[5], c[6])))
        if not lb & 0x01000000 and (c[3] or c[4]): bad.append((t, 'P off, counters %s' % (c[3:5],)))
        if lb & 0x04000000 and t >= 50 and t not in HALF and not c[5] > 0: bad.append((t, 'S on in the rain, StoreMatrixObjs returns %d' % c[5]))
        if not lb & 0x04000000 and c[5]: bad.append((t, 'S off, StoreMatrixObjs returns %d' % c[5]))
        if not lb & 0x08000000 and c[6]: bad.append((t, 'S off, sea returns %d' % c[6]))
    elif lb and t < LAST: bad.append((t, 'no g45 turn line'))
    if t >= 49 or v or g: print('t%-3d %s %s %s %-3s %-3s [%s] | %s [%s]' % (t, k, w, lw, b, v[0] if v else '-', ' '.join(str(x) for x in v[1:]) if v else '',
                                                                   ' '.join(g[0]) if g else '-', ' '.join(str(x) for x in g[1]) if g else ''))
print('turns with the OPT2 word logged %d, with a b43 line %d, with a v44 line %d, with a g45 line %d; v44 totals: stubbed %d, by G0 %d, skipped %d, in place and run %d, short tails %d, placed first %d' % ((nw, nb, nv, ng) + tuple(tot)))
print('g45 totals: F stores %d, transfers %d, given to the general path %d; P returned %d, run there %d; S StoreMatrixObjs %d, sea %d' % tuple(gt))
print('turnchk50: %s' % ('PASS' if not bad else 'FAIL %d: %s' % (len(bad), bad[:20])))
