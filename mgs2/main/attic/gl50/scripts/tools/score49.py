#!/usr/bin/env python3
"""score49.py [MODEL-DIR] (gl49's [C model] of the DRY turns, after model49.sh d1 d2; python3 -I; score48.py with gl49's psp and u49, the
batches d1 = t64-t70 (F DF F DF F DF F) and d2 = t71-t77 (H DH H DH H DH H), each dry window against the mean of its plain neighbours of
the same rate (tools/sched49.py pairs).  score48.py's notes: build_gl45/tools/score45.py's cost and sides,
unchanged: ms = (1.65 x instructions + 68 x I-misses + 86 x D-misses) / 333,000, a window = vblanks 10-90 of a turn (80 vblanks);
main = game + runtime + the copy plan + the reuse hash + other, ME = the picture code (ge_* but ge_fxthin and the plan) with the digest;
symbols from gl48's psp and u.  gl48: the figures are given a VBLANK (score45's 'a step', its windows were all
full rate), a PICTURE (x 2 at both rates: a picture every 2 vblanks) and a STEP (x 1 full rate, x 2 half rate), for each window, and each
half-rate window against the mean of its full-rate neighbours.  The model's PSP factor (gl44/gl45: the PSP's gain = model x 0.87 [I]) is
shown beside it; the model has been off by 2x on single differences."""
import sys, os, re, glob, bisect, subprocess
NM = '/home/claude/pspsdk/pspdev/bin/psp-nm'
R = '/home/claude/main/build_gl49'; d = sys.argv[1] if len(sys.argv) > 1 else R + '/model'
PD, UD = '/home/claude/main/build_gl49/psp', '/home/claude/main/build_gl49/u49'
sys.path.insert(0, R + '/tools'); import sched49 as S49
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
B = (('d1', [64, 65, 66, 67, 68, 69, 70]), ('d2', [71, 72, 73, 74, 75, 76, 77]))
V = {}
print('== gl49 DRY TURNS [C model]: every window (vb 10-90 of the turn), ms a PICTURE (main CPU: all | game | copy plan | runtime+other; ME) and ms a STEP (main)')
for tag, TS in B:
    for i, t in enumerate(TS):
        F = win(os.path.join(d, tag + ('' if i == 0 else '.%d' % i)))
        if F is None: print('  t%d NOT RUN' % t); continue
        m, g, pl, e = parts(F); h = S49.rate(t) == 'half'; spp = 1 if h else 2   # steps a picture
        V[t] = dict(main=2 * m, game=2 * g, plan=2 * pl, rt=2 * (m - g - pl), ME=2 * e, step=2 * m / spp, gstep=2 * g / spp)
        v = V[t]
        print('  t%d %-2s %s  a picture: main %6.2f (game %6.2f | plan %5.2f | rt+other %5.2f)  ME %6.2f  P %6.2f %-4s | a step: main %6.2f (game %6.2f)' % (
            t, S49.name(t), 'half' if h else 'full', v['main'], v['game'], v['plan'], v['rt'], v['ME'], max(v['main'], v['ME']), 'main' if v['main'] >= v['ME'] else 'ME', v['step'], v['gstep']))
print('== DRY PAIRS [C model]: each dry window minus the mean of its plain neighbours of the same rate, ms a PICTURE: main (game | plan | rt) ME; dry / plain')
PR = {}
for t, nb in S49.pairs():
    nb = [u for u in nb if u in V]
    if t not in V or len(nb) < 2: continue
    f = {k: sum(V[u][k] for u in nb) / len(nb) for k in V[t]}
    PR.setdefault(S49.rate(t), []).append((t, nb, f))
    print('  t%d %s vs %s: main %+6.2f (game %+6.2f | plan %+5.2f | rt %+5.2f)  ME %+6.2f | dry/plain main %.3f ME %.3f' % (t, S49.name(t), ' '.join('t%d' % u for u in nb),
          V[t]['main'] - f['main'], V[t]['game'] - f['game'], V[t]['plan'] - f['plan'], V[t]['rt'] - f['rt'], V[t]['ME'] - f['ME'], V[t]['main'] / f['main'], V[t]['ME'] / f['ME']))
for r, ps in sorted(PR.items()):
    md_ = sum(V[t]['main'] for t, _, _ in ps) / len(ps); mp = sum(f['main'] for _, _, f in ps) / len(ps)
    ed = sum(V[t]['ME'] for t, _, _ in ps) / len(ps); ep = sum(f['ME'] for _, _, f in ps) / len(ps)
    gd = sum(V[t]['game'] for t, _, _ in ps) / len(ps); gp = sum(f['game'] for _, _, f in ps) / len(ps)
    print('  MEAN of %d %s-rate pairs, ms a PICTURE [C model]: main dry %.2f plain %.2f (%.3f; game %.2f vs %.2f); ME dry %.2f plain %.2f (%.3f); P dry %.2f plain %.2f; fps dry %.2f plain %.2f' % (
          len(ps), r.upper(), md_, mp, md_ / mp, gd, gp, ed, ep, ed / ep, max(md_, ed), max(mp, ep), 1000 / max(md_, ed), 1000 / max(mp, ep)))
    print('    with the PSP factor x 0.87 [I] (gl44 / gl45: the PSP measured 0.87 x the model\'s differences): main dry %.2f plain %.2f; ME dry %.2f plain %.2f' % (0.87 * md_, 0.87 * mp, 0.87 * ed, 0.87 * ep))
