#!/usr/bin/env python3
"""score48.py [MODEL-DIR] (gl48's [C model] of the probe, after model48.sh p1; python3 -I): build_gl45/tools/score45.py's cost and sides,
unchanged: ms = (1.65 x instructions + 68 x I-misses + 86 x D-misses) / 333,000, a window = vblanks 10-90 of a turn (80 vblanks);
main = game + runtime + the copy plan + the reuse hash + other, ME = the picture code (ge_* but ge_fxthin and the plan) with the digest;
symbols from gl48's psp and u.  gl48: the figures are given a VBLANK (score45's 'a step', its windows were all
full rate), a PICTURE (x 2 at both rates: a picture every 2 vblanks) and a STEP (x 1 full rate, x 2 half rate), for each window, and each
half-rate window against the mean of its full-rate neighbours.  The model's PSP factor (gl44/gl45: the PSP's gain = model x 0.87 [I]) is
shown beside it; the model has been off by 2x on single differences."""
import sys, os, re, glob, bisect, subprocess
NM = '/home/claude/pspsdk/pspdev/bin/psp-nm'
R = '/home/claude/main/build_gl48'; d = sys.argv[1] if len(sys.argv) > 1 else R + '/model'
PD, UD = '/home/claude/main/build_gl48/psp', '/home/claude/main/build_gl48/u'
sys.path.insert(0, R + '/tools'); import sched48 as S48
def syms():
    S = []
    for elf in (PD + '/MGS2T.elf', PD + '/ovl_w00a.elf'):
        for l in subprocess.run([NM, '-S', '--defined-only', elf], capture_output=True, text=True).stdout.split('\n'):
            f = l.split()
            if len(f) == 4 and f[2] in 'tTwW': S.append((int(f[0], 16), int(f[1], 16), f[3]))
    S.sort(); OBJ = {}
    for o in glob.glob(UD + '/*.o'):
        for l in subprocess.run([NM, '--defined-only', o], capture_output=True, text=True).stdout.split('\n'):
            f = l.split()
            if len(f) == 3 and f[1] in 'tTwW': OBJ.setdefault(f[2], os.path.basename(o)[:-2])
    return S, [s[0] for s in S], OBJ
SY = syms()
GAME = re.compile(r'^(?:S_\w+?_)?P[0-9a-f]{6}(\..*)?$')
def side(n):
    if n is None: return 'other'
    if n in ('hw', 'gl_digest', 'gl_digest_c'): return 'dig'
    if n.split('.')[0] in ('n6_csum', 'n6_csum2', 'n6_same'): return 'hash'
    if GAME.match(n): return 'game'
    o = SY[2].get(n, SY[2].get(n.split('.')[0], '?'))
    if o == 'ge_xlme': return 'main-pic'
    return 'ME' if o.startswith('ge_') and o != 'ge_fxthin' else 'main-rt'
SIDES = ('game', 'main-rt', 'main-pic', 'hash', 'other', 'ME', 'dig')
def win(p):
    if not os.path.isfile(p): return None
    S, st, _ = SY; F = {s: [0.0, 0.0, 0.0] for s in SIDES}; cache = {}
    for ln in open(p):
        if ln[0] == '#': continue
        f = ln.split()
        if len(f) < 4: continue
        pc = int(f[0], 16); k = bisect.bisect_right(st, pc) - 1
        n = S[k][2] if k >= 0 and pc < S[k][0] + S[k][1] else None
        s = cache.get(n)
        if s is None: s = cache[n] = side(n)
        x = F[s]; x[0] += int(f[1]) / 80.0; x[1] += int(f[2]) / 80.0; x[2] += int(f[3]) / 80.0
    return F
ms = lambda x: (1.65 * x[0] + 68 * x[1] + 86 * x[2]) / 333000.0
def parts(F):   # ms a VBLANK: main, game, main-pic (the copy plan), ME (+ digest)
    m = [sum(F[s][j] for s in ('game', 'main-rt', 'main-pic', 'hash', 'other')) for j in range(3)]; e = [F['ME'][j] + F['dig'][j] for j in range(3)]
    return ms(m), ms(F['game']), ms(F['main-pic']), ms(e)
TS = [56, 57, 58, 59, 60, 61, 62, 63]
V = {}
print('== gl48 PROBE [C model]: every window (vb 10-90 of the turn), ms a PICTURE (main CPU: all | game | copy plan | runtime+other; ME) and ms a STEP (main)')
for i, t in enumerate(TS):
    F = win(os.path.join(d, 'p1' + ('' if i == 0 else '.%d' % i)))
    if F is None: print('  t%d NOT RUN' % t); continue
    m, g, pl, e = parts(F); h = t in S48.HT; spp = 1 if h else 2   # steps a picture
    V[t] = dict(main=2 * m, game=2 * g, plan=2 * pl, rt=2 * (m - g - pl), ME=2 * e, step=2 * m / spp, gstep=2 * g / spp)
    v = V[t]
    print('  t%d %s  a picture: main %6.2f (game %6.2f | plan %5.2f | rt+other %5.2f)  ME %6.2f  P %6.2f %-4s | a step: main %6.2f (game %6.2f)' % (
        t, 'H half' if h else 'F full', v['main'], v['game'], v['plan'], v['rt'], v['ME'], max(v['main'], v['ME']), 'main' if v['main'] >= v['ME'] else 'ME', v['step'], v['gstep']))
print('== PAIRS [C model]: each half-rate window minus the mean of its full-rate neighbours, ms a PICTURE: main (game | plan | rt) ME; H / F')
PR = []
for h in S48.HT:
    nb = [u for u in (h - 1, h + 1) if u in V]
    if h not in V or not nb: continue
    f = {k: sum(V[u][k] for u in nb) / len(nb) for k in V[h]}
    PR.append((h, nb, f))
    print('  t%d vs %s: main %+6.2f (game %+6.2f | plan %+5.2f | rt %+5.2f)  ME %+6.2f | H/F main %.3f ME %.3f%s' % (h, ' '.join('t%d' % u for u in nb),
          V[h]['main'] - f['main'], V[h]['game'] - f['game'], V[h]['plan'] - f['plan'], V[h]['rt'] - f['rt'], V[h]['ME'] - f['ME'], V[h]['main'] / f['main'], V[h]['ME'] / f['ME'],
          '' if len(nb) == 2 else '  (one neighbour)'))
if PR:
    two = [p for p in PR if len(p[1]) == 2] or PR
    mh = sum(V[h]['main'] for h, _, _ in two) / len(two); mf = sum(f['main'] for _, _, f in two) / len(two)
    eh = sum(V[h]['ME'] for h, _, _ in two) / len(two); ef = sum(f['ME'] for _, _, f in two) / len(two)
    print('  MEAN of %d pairs with two neighbours, ms a PICTURE [C model]: main H %.2f F %.2f (H/F %.3f); ME H %.2f F %.2f (H/F %.3f); P H %.2f F %.2f; fps H %.2f F %.2f' % (
          len(two), mh, mf, mh / mf, eh, ef, eh / ef, max(mh, eh), max(mf, ef), 1000 / max(mh, eh), 1000 / max(mf, ef)))
    print('  with the PSP factor x 0.87 [I] (gl44 / gl45: the PSP measured 0.87 x the model\'s differences): main H %.2f F %.2f; ME H %.2f F %.2f' % (0.87 * mh, 0.87 * mf, 0.87 * eh, 0.87 * ef))
