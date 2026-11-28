#!/usr/bin/env python3
"""score45.py [MODEL-DIR] (gl45's scoring [C model], after model45.sh; python3 -I; build_gl44/tools/score44.py's method and sides):
  ms a PSP step = (1.65 x instructions + 68 x I-misses + 86 x D-misses) / 333,000 / 80 (a window = vblanks 10-90 of a turn = 80 steps).
Sides by the build's own symbols: main = game + runtime + the copy plan (ge_xlme) + the reuse hash + other; ME = the picture code (ge_*
but ge_fxthin and the plan) with the digest.  P = max(main, 0.8 x ME) [I: gl39's rule]; the PSP's rain is main-CPU-bound, so main is
the figure.  gl45's levers (tools/sched45.py): each lever turn MINUS THE MEAN OF ITS TWO BASE NEIGHBOURS (K-N2 on the deck, K-N2BV in
the rain), by stretch and lever: the pairs, their mean and range, main and ME apart; then the spread (base minus base two turns on:
what a difference moves by with no lever), gl45 minus gl44 on the same turn and kind (t57 K-N2B the anchor; t58, t60, t62 K-N2BV;
the guard windows), the guard windows against gl36's caps, and the expected PSP gain (x 0.87 [I]: the model's ms to the PSP's, gl44).
Single differences of whole windows have been wrong by 2x; turn-to-turn content moves by about 1 ms.  X= the tags' prefix (model45.sh
X=); PSPD / U45: the build whose symbols name the model's addresses (default build_gl45/psp, build_gl45/u)."""
import sys, os, re, glob, bisect, subprocess
NM = '/home/claude/pspsdk/pspdev/bin/psp-nm'
R = '/home/claude/main/build_gl45'; d = sys.argv[1] if len(sys.argv) > 1 else R + '/model'; G44 = '/home/claude/main/build_gl44'
PD = os.environ.get('PSPD', R + '/psp')
BUILD = {'45': (PD, os.environ.get('U45', R + '/u')), '44': (os.environ.get('PSPD44', G44 + '/psp'), G44 + '/u')}
_sym = {}
def syms(b):
    if b in _sym: return _sym[b]
    P, O = BUILD[b]; S = []
    for elf in (P + '/MGS2T.elf', P + '/ovl_w00a.elf'):
        for l in subprocess.run([NM, '-S', '--defined-only', elf], capture_output=True, text=True).stdout.split('\n'):
            f = l.split()
            if len(f) == 4 and f[2] in 'tTwW': S.append((int(f[0], 16), int(f[1], 16), f[3]))
    S.sort(); OBJ = {}
    for o in glob.glob(O + '/*.o'):
        for l in subprocess.run([NM, '--defined-only', o], capture_output=True, text=True).stdout.split('\n'):
            f = l.split()
            if len(f) == 3 and f[1] in 'tTwW': OBJ.setdefault(f[2], os.path.basename(o)[:-2])
    _sym[b] = (S, [s[0] for s in S], OBJ); return _sym[b]
GAME = re.compile(r'^(?:S_\w+?_)?P[0-9a-f]{6}(\..*)?$')
def side(b, n):
    if n is None: return 'other'
    if n in ('hw', 'gl_digest', 'gl_digest_c'): return 'dig'
    if n.split('.')[0] in ('n6_csum', 'n6_csum2', 'n6_same'): return 'hash'
    if GAME.match(n): return 'game'
    OBJ = syms(b)[2]; o = OBJ.get(n, OBJ.get(n.split('.')[0], '?'))
    if o == 'ge_xlme': return 'main-pic'
    return 'ME' if o.startswith('ge_') and o != 'ge_fxthin' else 'main-rt'
SIDES = ('game', 'main-rt', 'main-pic', 'hash', 'other', 'ME', 'dig')
_win = {}
def win(b, p):
    if (b, p) in _win: return _win[(b, p)]
    if not os.path.isfile(p): _win[(b, p)] = None; return None
    S, st, _ = syms(b); F = {s: [0.0, 0.0, 0.0] for s in SIDES}; cache = {}
    for ln in open(p):
        if ln[0] == '#': continue
        f = ln.split()
        if len(f) < 4: continue
        pc = int(f[0], 16); k = bisect.bisect_right(st, pc) - 1
        n = S[k][2] if k >= 0 and pc < S[k][0] + S[k][1] else None
        s = cache.get(n)
        if s is None: s = cache[n] = side(b, n)
        x = F[s]; x[0] += int(f[1]) / 80.0; x[1] += int(f[2]) / 80.0; x[2] += int(f[3]) / 80.0
    _win[(b, p)] = F; return F
ms = lambda x: (1.65 * x[0] + 68 * x[1] + 86 * x[2]) / 333000.0
def parts(F):
    m = [sum(F[s][j] for s in ('game', 'main-rt', 'main-pic', 'hash', 'other')) for j in range(3)]; e = [F['ME'][j] + F['dig'][j] for j in range(3)]
    return ms(m), ms(e), ms(F['main-pic']), [m[j] + e[j] for j in range(3)]
def head(p):
    if not os.path.isfile(p): return None
    f = open(p).readline().split(); k = dict(zip(f[1::2], f[2::2])); return [int(k['total']) / 80.0, int(k['imiss']) / 80.0, int(k['dmiss']) / 80.0]

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import sched45 as S
def head(p):
    if not os.path.isfile(p): return None
    f = open(p).readline().split(); k = dict(zip(f[1::2], f[2::2])); return [int(k['total']) / 80.0, int(k['imiss']) / 80.0, int(k['dmiss']) / 80.0]
suf = lambda i: '' if i == 0 else '.%d' % i
PRE = os.environ.get('X', '')
BATCH = {'r1': [50, 51, 52, 53, 54, 55, 56, 57], 'r2': [58, 59, 60, 61, 62, 63, 64, 65], 'r3': [66, 68, 69, 70, 71, 72],
         'd1': [3, 4, 5, 6, 7, 8, 9, 10], 'd2': [11, 12, 13, 14, 15, 16, 17, 18], 'd3': [22, 23, 24, 25, 26, 27, 28, 29], 'd4': [30, 31, 32, 33, 34, 35, 36, 37]}
TW = {t: (b, i) for b, ts in BATCH.items() for i, t in enumerate(ts)}       # turn -> (tag, window)
GD = ['16,110 guard cfg main-drawing', '21,110 guard cfg main-drawing', '23,110 guard cfg main-drawing', '27,510 guard cfg main-drawing']
M44 = os.environ.get('M44', G44 + '/model')
G44W = {57: ('ka44', 6), 58: ('ka44', 7), 60: ('kb44', 1), 62: ('kb44', 3)}     # gl44's windows of the same turn and kind
def P45(tag, i): return os.path.join(d, PRE + tag + suf(i))
def W45(t):
    if t not in TW: return None
    return win('45', P45(*TW[t]))
def pstep(m, e): return max(m, 0.8 * e)
def vals(F):   # main, game, runtime+plan+other, hash, ME, P
    m, e, pl, c = parts(F); return [m, ms(F['game']), m - ms(F['game']) - ms(F['hash']), ms(F['hash']), e, pstep(m, e)]
print('== 1. EVERY WINDOW, ms a PSP step [C model]: main (game, plan, hash) | ME (with the digest) | P = max(main, 0.8 ME) [I] || main + ME: instr, I-miss, D-miss a step')
for tag in ('d1', 'd2', 'd3', 'd4', 'r1', 'r2', 'r3'):
    for i, t in enumerate(BATCH[tag]):
        F = win('45', P45(tag, i)); n = '%s t%d %s (%s)' % ('{:,}'.format(24010 + 100 * t), t, S.KN[S.K[t]].split(' K-N2B + V44')[0], S.stretch(t))
        if F is None:
            if i == 0: print('  %-6s NOT RUN' % tag)
            continue
        m, e, pl, c = parts(F)
        print('  %-6s %-44s main %6.2f (game %6.2f, plan %5.2f, hash %5.2f)  ME %6.2f (0.8: %6.2f)  dig %5.2f  P %6.2f %-4s || %9.0f %6.0f %6.0f' % (
            tag + suf(i), n, m, ms(F['game']), pl, ms(F['hash']), e, 0.8 * e, ms(F['dig']), pstep(m, e), 'main' if m >= 0.8 * e else 'ME', *c))
for i, n in enumerate(GD):
    F = win('45', P45('gd', i))
    if F is None: print('  %-6s %-44s NOT RUN' % ('gd' + suf(i), n)); continue
    m, e, pl, c = parts(F)
    print('  %-6s %-44s main %6.2f (game %6.2f, plan %5.2f, hash %5.2f)  ME %6.2f (0.8: %6.2f)  dig %5.2f  P %6.2f      || %9.0f %6.0f %6.0f' % (
        'gd' + suf(i), n, m, ms(F['game']), pl, ms(F['hash']), e, 0.8 * e, ms(F['dig']), pstep(m, e), *c))
print('== 2. THE LEVERS: each lever turn minus the mean of its two base neighbours (ms a PSP step): main (game | runtime, plan and other | hash)  ME  P')
SUM = {}
for st in ('deck', 'rain wait', 'walk'):
    for lv in ('F', 'P', 'S', 'ALL'):
        rows = []; one = []
        for t in range(S.N):
            k = S.K[t]
            if k not in S.BASE or S.LNAME[k] != lv or S.stretch(t) != st or t in S.DIGON: continue
            nb = [u for u in (t - 1, t + 1) if 0 <= u < S.N and S.K[u] == S.BASE[k] and u not in S.DIGON and u not in S.NOBASE and S.stretch(u) == st]
            F = W45(t); FN = [W45(u) for u in nb]
            if F is None or not nb or any(x is None for x in FN): continue
            if len(nb) == 1:
                dd = [x - y for x, y in zip(vals(F), vals(FN[0]))]; one.append((t, nb, dd)); continue
            a = vals(F); b = [(x + y) / 2 for x, y in zip(vals(FN[0]), vals(FN[1]))]; dd = [x - y for x, y in zip(a, b)]
            rows.append((t, nb, dd))
        for t, nb, dd in one:
            print('  -- %s, %s: t%-2d - t%d, ONE neighbour (t50 is no base turn: the rain begins in it), not in a mean: main %+6.2f (game %+6.2f | rt %+6.2f | hash %+6.2f)  ME %+6.2f  P %+6.2f' % (st, lv, t, nb[0], dd[0], dd[1], dd[2], dd[3], dd[4], dd[5]))
        if not rows: continue
        print('  -- %s, %s (%s minus %s): %d pairs' % (st, lv, S.KN[[k for k in S.BASE if S.LNAME[k] == lv and (S.BASE[k] == '2') == (st == 'deck')][0]], 'K-N2' if st == 'deck' else 'K-N2BV', len(rows)))
        for t, nb, dd in rows:
            print('     t%-2d - (t%d + t%d)/2: main %+6.2f (game %+6.2f | rt %+6.2f | hash %+6.2f)  ME %+6.2f  P %+6.2f' % (t, nb[0], nb[1], dd[0], dd[1], dd[2], dd[3], dd[4], dd[5]))
        n = len(rows); mean = [sum(r[2][j] for r in rows) / n for j in range(6)]; lo = min(r[2][0] for r in rows); hi = max(r[2][0] for r in rows)
        print('     MEAN of %d: main %+6.2f (range %+.2f .. %+.2f; game %+6.2f | rt %+6.2f | hash %+6.2f)  ME %+6.2f (range %+.2f .. %+.2f)  P %+6.2f' % (
            n, mean[0], lo, hi, mean[1], mean[2], mean[3], mean[4], min(r[2][4] for r in rows), max(r[2][4] for r in rows), mean[5]))
        SUM[(st, lv)] = (n, mean, lo, hi)
print('== 3. THE SPREAD: a base turn minus the base turn two turns before (no lever between the kinds: what a difference moves by)')
for st in ('deck', 'rain wait', 'walk'):
    out = []
    for t in range(S.N):
        if S.K[t] not in '2c' or S.stretch(t) != st or t in S.DIGON or t - 2 < 0 or S.K[t - 2] != S.K[t] or S.stretch(t - 2) != st: continue
        A, B = W45(t), W45(t - 2)
        if A is None or B is None: continue
        a, b = vals(A), vals(B); out.append((t, a[0] - b[0], a[4] - b[4]))
    if out: print('  %-9s %d differences: main %s | mean of |main| %.2f, of |ME| %.2f' % (st, len(out), ' '.join('t%d %+.2f' % (t, m) for t, m, _ in out), sum(abs(m) for _, m, _ in out) / len(out), sum(abs(e) for _, _, e in out) / len(out)))
print('== 4. gl45 MINUS gl44, the same turn and kind (no lever: the new code, the cfg (MGS2_NGE_HPROBE=0) and the new profile / order)')
for t in sorted(G44W):
    A = W45(t); B = win('44', os.path.join(M44, G44W[t][0] + suf(G44W[t][1])))
    if A is None or B is None: print('  t%d NOT RUN' % t); continue
    a, b = vals(A), vals(B)
    print('  t%d %-8s gl45 main %6.2f ME %6.2f | gl44 main %6.2f ME %6.2f | main %+6.2f (game %+5.2f | rt %+5.2f | hash %+5.2f)  ME %+6.2f' % (
        t, S.KN[S.K[t]].split(' ')[0], a[0], a[4], b[0], b[4], a[0] - b[0], a[1] - b[1], a[2] - b[2], a[3] - b[3], a[4] - b[4]))
print('== 5. THE GUARD WINDOWS (gl38\'s guard cfg, B, V44 and gl45\'s cuts off), whole windows: gl45 | gl44 | gl36 (exp40 x36); I-misses <= gl36 + 2 %?')
X36 = '/home/claude/main/exp40/model/'
for i, n in enumerate(GD):
    a_, b_, c_ = head(P45('gd', i)), head(os.path.join(M44, 'gd44' + suf(i))), head(X36 + 'x36' + suf(i))
    if not (a_ and c_): print('  %-34s NOT RUN' % n); continue
    print('  %-34s gl45 %6.2f gl44 %s gl36 %6.2f | gl45 - gl36 %+5.2f | I a step %6.0f / %6.0f (gl45/gl36 %+5.1f %%: %s) | D %6.0f / %6.0f' % (
        n, ms(a_), '%6.2f' % ms(b_) if b_ else '   -  ', ms(c_), ms(a_) - ms(c_), a_[1], c_[1], 100.0 * (a_[1] - c_[1]) / c_[1], 'PASS' if a_[1] <= 1.02 * c_[1] else 'OVER', a_[2], c_[2]))
print('== 6. EXPECTED GAIN on the PSP, ms a step: [C model] mean of the pairs, main CPU (the rain is main-CPU-bound) | x 0.87 [I] (the model\'s ms to the PSP\'s)')
for st in ('rain wait', 'walk', 'deck'):
    for lv in ('F', 'P', 'S', 'ALL'):
        if (st, lv) not in SUM: continue
        n, mean, lo, hi = SUM[(st, lv)]
        print('   %-9s %-3s n %d: main %+6.2f (range %+.2f .. %+.2f)  ME %+6.2f | PSP main [I] %+6.2f' % (st, lv, n, mean[0], lo, hi, mean[4], 0.87 * mean[0]))
    if all((st, l) in SUM for l in ('F', 'P', 'S', 'ALL')):
        print('   %-9s F + P + S = %+.2f against ALL %+.2f (main)' % (st, sum(SUM[(st, l)][1][0] for l in 'FPS'), SUM[(st, 'ALL')][1][0]))
