#!/usr/bin/env python3
"""score51.py (gl51, attic/gl51/state.md 3: score50.py's cost and sides; gl51 = the refresh-fix link build_gl51/psp of gl50's objects u50n, windows r1 r2 in build_gl51/model,
against gl50 e1 e2 and gl49 g1 g2 in build_gl50/model).  score50.py [MODEL-DIR] (gl50's [C model] of lever R and of the code refresh, after model50.sh e1 e2 g1 g2; python3 -I).
score49.py's cost, unchanged: ms = (1.65 x instructions + 68 x I-misses + 86 x D-misses) / 333,000; a window = vblanks 10-90 of a turn (80
vblanks); a PICTURE = 2 vblanks at both rates.  Sides by each build's own symbols (gl50: build_gl50/psp and u50n; gl49: build_gl49/psp and
u49): main = game + runtime + the copy plan + the reuse hash + other; ME = the picture code (ge_* but ge_fxthin) with the digest.  gl50's
change to score49's sides: ge_xlme's copy plan (xm_copy, xc_*: the main CPU's) stays main, the rest of ge_xlme (the ME's walk lw_*, r50_*,
xm_walk, xm_call ...) is ME (score49 put all of ge_xlme on the main side; its 'ME (score49 sides)' column is printed too).
  e1 / e2: gl50's final build, t65-t69 (H HR H HR H) and t70-t77 (DH DHR DH DHR DH F FR F): lever R's pairs (sched50.pairs()).
  g1 / g2: gl49's final build on the same windows with gl50's cfg (bit 30 means nothing there: the 'pairs' are a CONTROL: their difference
  is the turns' own spread); each window gl50 - gl49 = the code refresh (PGO + code order) on the same work.
The model's PSP factor (gl44/gl45: the PSP's gain = model x 0.87 [I]) is shown beside; the model has been off by 2x on single differences."""
import sys, os, re, glob, bisect, subprocess
NM = '/home/claude/pspsdk/pspdev/bin/psp-nm'
R = '/home/claude/main/build_gl50'; d = sys.argv[1] if len(sys.argv) > 1 else R + '/model'
sys.path.insert(0, R + '/tools'); import sched50 as S50
BUILDS = {'gl51': ('/home/claude/main/build_gl51/psp', R + '/u50n'), 'gl50': (R + '/psp', R + '/u50n'), 'gl49': ('/home/claude/main/build_gl49/psp', '/home/claude/main/build_gl49/u49')}
def syms(PD, UD):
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
GAME = re.compile(r'^(?:S_\w+?_)?P[0-9a-f]{6}(\..*)?$')
def side(n, SY):
    if n is None: return 'other'
    if n in ('hw', 'gl_digest', 'gl_digest_c'): return 'dig'
    if n.split('.')[0] in ('n6_csum', 'n6_csum2', 'n6_same'): return 'hash'
    if GAME.match(n): return 'game'
    b = n.split('.')[0]; o = SY[2].get(n, SY[2].get(b, '?'))
    if o == 'ge_xlme': return 'main-pic' if b == 'xm_copy' or b.startswith('xc_') else 'ME-walk'
    return 'ME' if o.startswith('ge_') and o != 'ge_fxthin' else 'main-rt'
SIDES = ('game', 'main-rt', 'main-pic', 'hash', 'other', 'ME', 'ME-walk', 'dig')
def win(p, SY):
    if not os.path.isfile(p): return None
    S, st, _ = SY; F = {s: [0.0, 0.0, 0.0] for s in SIDES}; cache = {}; hd = None
    for ln in open(p):
        if ln[0] == '#':
            m = re.match(r'# total (\d+) imiss (\d+) dmiss (\d+)', ln)
            if m: hd = [int(x) for x in m.groups()]
            continue
        f = ln.split()
        if len(f) < 4: continue
        pc = int(f[0], 16); k = bisect.bisect_right(st, pc) - 1
        n = S[k][2] if k >= 0 and pc < S[k][0] + S[k][1] else None
        s = cache.get(n)
        if s is None: s = cache[n] = side(n, SY)
        x = F[s]; x[0] += int(f[1]) / 80.0; x[1] += int(f[2]) / 80.0; x[2] += int(f[3]) / 80.0
    F['hd'] = hd; return F
ms = lambda x: (1.65 * x[0] + 68 * x[1] + 86 * x[2]) / 333000.0
def parts(F):   # ms a VBLANK
    m = [sum(F[s][j] for s in ('game', 'main-rt', 'main-pic', 'hash', 'other')) for j in range(3)]
    e = [F['ME'][j] + F['ME-walk'][j] + F['dig'][j] for j in range(3)]
    return dict(main=ms(m), ME=ms(e), walk=ms(F['ME-walk']), ME49=ms([F['ME'][j] + F['dig'][j] for j in range(3)]), im=F['hd'][1] / 80.0 if F['hd'] else None,
                ime=e[1], imm=m[1])

G51 = '/home/claude/main/build_gl51/model'
B = (('gl51', G51, [('r1', [65, 66, 67, 68, 69]), ('r2', [70, 71, 72, 73, 74, 75, 76, 77])]),
     ('gl50', d, [('e1', [65, 66, 67, 68, 69]), ('e2', [70, 71, 72, 73, 74, 75, 76, 77])]),
     ('gl49', d, [('g1', [65, 66, 67, 68, 69]), ('g2', [70, 71, 72, 73, 74, 75, 76, 77])]))
V = {}
for b, dd, bs in B:
    SY = syms(*BUILDS[b])
    for tag, TS in bs:
        for i, t in enumerate(TS):
            F = win(os.path.join(dd, tag + ('' if i == 0 else '.%d' % i)), SY)
            if F is None: continue
            p = parts(F); V[(b, t)] = {q: (2 * v if v is not None else None) for q, v in p.items()}
print('== gl51 refresh fix [C model]: every window (vb 10-90), ms a PICTURE: main | ME (walk) | I-misses a picture (ME side, main side)')
for t in range(65, 78):
    for b in ('gl51', 'gl50', 'gl49'):
        v = V.get((b, t))
        if v is None: print('  t%d %s NOT RUN' % (t, b)); continue
        print('  t%d %-4s %s  main %6.2f | ME %6.2f (walk %5.2f) | I-misses %8.0f (ME %8.0f, main %8.0f)' % (t, S50.name(t) if b != 'gl49' else S50.name(t).replace('R', '') + ' ', b,
              v['main'], v['ME'], v['walk'], v['im'] or 0, v['ime'], v['imm']))
def mean(b, ts, q): return sum(V[(b, t)][q] for t in ts) / len(ts)
ALL = [t for t in range(65, 78) if all((b, t) in V for b in ('gl51', 'gl50'))]
OFF = [t for t in (65, 67, 69, 70, 72, 74, 75, 77) if all((b, t) in V for b in ('gl51', 'gl50', 'gl49'))]
HALF = [t for t in ALL if t <= 74]; FULL = [t for t in ALL if t >= 75]
for nm, ts in (('all 13 windows', ALL), ('half rate t65-t74', HALF), ('full rate t75-t77', FULL)):
    if ts: print('  gl51 - gl50, %s [C model]: ME %+.2f (walk %+.2f), main %+.2f ms a picture; I-misses ME side %+.0f, main side %+.0f a picture' % (nm,
        mean('gl51', ts, 'ME') - mean('gl50', ts, 'ME'), mean('gl51', ts, 'walk') - mean('gl50', ts, 'walk'), mean('gl51', ts, 'main') - mean('gl50', ts, 'main'),
        mean('gl51', ts, 'ime') - mean('gl50', ts, 'ime'), mean('gl51', ts, 'imm') - mean('gl50', ts, 'imm')))
if OFF:
    for b in ('gl51', 'gl50'):
        print('  %s - gl49, the %d R-off windows [C model]: ME %+.2f, main %+.2f ms a picture; I-misses ME side %+.0f, main side %+.0f' % (b, len(OFF),
            mean(b, OFF, 'ME') - mean('gl49', OFF, 'ME'), mean(b, OFF, 'main') - mean('gl49', OFF, 'main'), mean(b, OFF, 'ime') - mean('gl49', OFF, 'ime'), mean(b, OFF, 'imm') - mean('gl49', OFF, 'imm')))
