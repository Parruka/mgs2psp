#!/usr/bin/env python3
"""score53m.py (gl53 S53, attic/gl53/state.md): score52m.py on gl53's link build_gl53/p53 (objects u53), windows m1 m2 in build_gl53/model
(model53m.sh, the MODEL cfg: S = M51 0x10 in t66 t71 t76, X = 0x40 the ship left out in t68 t73), against gl50 e1 e2; the ship today
= -(X pair), the ship with S53 = (S pair) - (X pair); the GATE (lead, gl53 task): ship <= ~5 ms a picture AND ME total <= ~85 [C model].
Column 'shp': ME-side functions named for the ship (p04, s53, nat_p04, xl_nf, vc_xform_p, gu_blocks_sig: by name only).
score52m.py (gl52 N52 build, attic/gl52/state.md): score51m.py's cost and sides on gl52's link build_gl52/p52 (objects u52), windows m1 m2
in build_gl52/model (model52m.sh), against gl50 e1 e2 (build_gl50/model); the pairs of tools/sched52.py (N52 alone, N52 + M51 1+2, M51 1+2),
keyed by (M51 word, N52, rate).  New column 'ppl': the ME-side functions named for the people (p06, n52, n5_, np6, nat6, xc_hold,
xc_n52, tex52: by name only; N52 moves people work from unnamed functions (gif_qw, the VIF and GS code) into n52-named ones, so the\ncolumn GROWS in N52 turns and is no measure of the people's time there).
score51m.py: score51.py (gl51, attic/gl51/state.md 3: score50.py's cost and sides; gl51 = the refresh-fix link build_gl51/psp of gl50's objects u50n, windows r1 r2 in build_gl51/model,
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
BUILDS = {'gl53': ('/home/claude/main/build_gl53/p53', '/home/claude/main/build_gl53/u53'), 'gl50': (R + '/psp', R + '/u50n'), 'gl49': ('/home/claude/main/build_gl49/psp', '/home/claude/main/build_gl49/u49')}
def syms(PD, UD):
    S = []
    for elf in (PD + '/MGS2T.elf', PD + '/ovl_w00a.elf'):
        for l in subprocess.run([NM, '-S', '--defined-only', elf], capture_output=True, text=True).stdout.split('\n'):
            f = l.split()
            if len(f) == 4 and f[2] in 'tTwW': S.append((int(f[0], 16), int(f[1], 16), f[3]))
    S.sort(); OBJ = {}; OSZ = {}   # OSZ (gl51 fix, state.md 9): a name defined in two objects (gif_qw: boot_rt.o and ge_xlate.o) by its size
    for o in sorted(glob.glob(UD + '/*.o')):
        for l in subprocess.run([NM, '-S', '--defined-only', o], capture_output=True, text=True).stdout.split('\n'):
            f = l.split()
            if len(f) == 4 and f[2] in 'tTwW': OBJ.setdefault(f[3], os.path.basename(o)[:-2]); OSZ.setdefault((f[3], int(f[1], 16)), os.path.basename(o)[:-2])
            elif len(f) == 3 and f[1] in 'tTwW': OBJ.setdefault(f[2], os.path.basename(o)[:-2])
    return S, [s[0] for s in S], OBJ, OSZ
GAME = re.compile(r'^(?:S_\w+?_)?P[0-9a-f]{6}(\..*)?$')
def side(n, SY, z=None):
    if n is None: return 'other'
    if n in ('hw', 'gl_digest', 'gl_digest_c'): return 'dig'
    if n.split('.')[0] in ('n6_csum', 'n6_csum2', 'n6_same'): return 'hash'
    if GAME.match(n): return 'game'
    b = n.split('.')[0]; o = SY[3].get((n, z)) or SY[2].get(n, SY[2].get(b, '?'))
    if o == 'ge_xlme': return 'main-pic' if b == 'xm_copy' or b.startswith('xc_') else ('ME-shp' if SHP.search(b) else 'ME-walk')
    if o.startswith('ge_') and o != 'ge_fxthin': return 'ME-shp' if SHP.search(b) else 'ME'
    return 'main-rt'
SHP = re.compile(r'p04|s53|xl_nf|vc_xform_p|gu_blocks_sig')
SIDES = ('game', 'main-rt', 'main-pic', 'hash', 'other', 'ME', 'ME-walk', 'ME-shp', 'dig')
def win(p, SY):
    if not os.path.isfile(p): return None
    S, st = SY[0], SY[1]; F = {s: [0.0, 0.0, 0.0] for s in SIDES}; cache = {}; hd = None
    for ln in open(p):
        if ln[0] == '#':
            m = re.match(r'# total (\d+) imiss (\d+) dmiss (\d+)', ln)
            if m: hd = [int(x) for x in m.groups()]
            continue
        f = ln.split()
        if len(f) < 4: continue
        pc = int(f[0], 16); k = bisect.bisect_right(st, pc) - 1
        n, z = (S[k][2], S[k][1]) if k >= 0 and pc < S[k][0] + S[k][1] else (None, None)
        s = cache.get((n, z))
        if s is None: s = cache[(n, z)] = side(n, SY, z)
        x = F[s]; x[0] += int(f[1]) / 80.0; x[1] += int(f[2]) / 80.0; x[2] += int(f[3]) / 80.0
    F['hd'] = hd; return F
ms = lambda x: (1.65 * x[0] + 68 * x[1] + 86 * x[2]) / 333000.0
def parts(F):   # ms a VBLANK
    m = [sum(F[s][j] for s in ('game', 'main-rt', 'main-pic', 'hash', 'other')) for j in range(3)]
    e = [F['ME'][j] + F['ME-walk'][j] + F['ME-shp'][j] + F['dig'][j] for j in range(3)]
    return dict(main=ms(m), ME=ms(e), walk=ms(F['ME-walk']), shp=ms(F['ME-shp']), ME49=ms([F['ME'][j] + F['dig'][j] for j in range(3)]), im=F['hd'][1] / 80.0 if F['hd'] else None,
                ime=e[1], imm=m[1])

sys.path.insert(0, '/home/claude/main/build_gl53/tools'); import sched53 as S53
G53 = '/home/claude/main/build_gl53/model'
B = (('gl53', G53, [('m1', [65, 66, 67, 68, 69]), ('m2', [70, 71, 72, 73, 74, 75, 76, 77])]),
     ('gl50', d, [('e1', [65, 66, 67, 68, 69]), ('e2', [70, 71, 72, 73, 74, 75, 76, 77])]))
V = {}
for b, dd, bs in B:
    SY = syms(*BUILDS[b])
    for tag, TS in bs:
        for i, t in enumerate(TS):
            F = win(os.path.join(dd, tag + ('' if i == 0 else '.%d' % i)), SY)
            if F is None: continue
            p = parts(F); V[(b, t)] = {q: (2 * v if v is not None else None) for q, v in p.items()}
nm = lambda t: S53.name(t, True)
print('== gl53 S53 [C model]: every window (vb 10-90), ms a PICTURE: main | ME (walk, ship-named) | I-misses a picture (ME side, main side)')
for t in range(65, 78):
    for b in ('gl53', 'gl50'):
        v = V.get((b, t))
        if v is None: print('  t%d %s NOT RUN' % (t, b)); continue
        print('  t%d %-9s %s  main %6.2f | ME %6.2f (walk %5.2f, shp %5.2f) | I-misses %8.0f (ME %8.0f, main %8.0f)' % (t, nm(t) if b == 'gl53' else S50.name(t), b,
              v['main'], v['ME'], v['walk'], v['shp'], v['im'] or 0, v['ime'], v['imm']))
def mean(b, ts, q): return sum(V[(b, t)][q] for t in ts) / len(ts)
print('== PAIRS (gl53 run): each lever turn minus the mean of its two m0 neighbours (same rate, dry, R) [C model]; the PSP has given 0.5-0.7x of ME model figures')
PR = {}; BASE = {}
for t, nb in S53.pairs(True):
    if (('gl53', t) not in V) or any(('gl53', u) not in V for u in nb): print('  t%d: not run' % t); continue
    dm = {q: V[('gl53', t)][q] - mean('gl53', nb, q) for q in ('ME', 'main', 'walk', 'shp', 'ime', 'imm')}
    print('  t%d %-9s vs t%d t%d: ME %+.2f (walk %+.2f, shp %+.2f), main %+.2f ms a picture; I-misses ME side %+.0f, main side %+.0f' % (t, nm(t), nb[0], nb[1], dm['ME'], dm['walk'], dm['shp'], dm['main'], dm['ime'], dm['imm']))
    k = ('X' if S53.m51(t, True) & 0x40 else 'S', 'half' if t <= 74 else 'full', 'dry R' if S53.S50.dry(t) else 'rain')
    PR.setdefault(k, []).append(dm); BASE.setdefault(k[1:], []).append(mean('gl53', nb, 'ME'))
print('== THE SHIP [C model], ms a PICTURE (today = -X pair; with S53 = S pair - X pair; ME with S53 = the m0 neighbours\' ME + S pair)')
for kind in (('half', 'rain'), ('half', 'dry R'), ('full', 'rain')):
    s, x = PR.get(('S',) + kind), PR.get(('X',) + kind)
    if not s: continue
    ds = sum(p['ME'] for p in s) / len(s); b0 = sum(BASE[kind]) / len(BASE[kind])
    if x:
        dx = sum(p['ME'] for p in x) / len(x); ship0, ship1 = -dx, ds - dx; me1 = b0 + ds
        gate = 'MET' if ship1 <= 5.0 and me1 <= 85.0 else 'NOT MET'
        print('  %s rate, %s: ship today %.2f, with S53 %.2f (S pair %+.2f, X pair %+.2f); ME today %.2f, with S53 %.2f%s' % (kind[0], kind[1], ship0, ship1, ds, dx, b0, me1,
              ('  GATE (ship <= ~5 AND ME <= ~85): %s' % gate) if kind == ('half', 'rain') else ''))
    else:
        print('  %s rate, %s: S pair %+.2f; ME today %.2f, with S53 %.2f (no X turn: ship not split)' % (kind[0], kind[1], ds, b0, b0 + ds))
SAME = [t for t in (65, 67, 69, 75, 77) if ('gl53', t) in V and ('gl50', t) in V]   # m0 and the same R state in both builds: the code's own cost
if SAME:
    print('  gl53 - gl50 on the %d windows with the same work (m0, R as gl50: %s) [C model]: ME %+.2f (walk %+.2f), main %+.2f ms a picture; I-misses ME side %+.0f, main side %+.0f' % (
          len(SAME), ' '.join('t%d' % t for t in SAME), mean('gl53', SAME, 'ME') - mean('gl50', SAME, 'ME'), mean('gl53', SAME, 'walk') - mean('gl50', SAME, 'walk'),
          mean('gl53', SAME, 'main') - mean('gl50', SAME, 'main'), mean('gl53', SAME, 'ime') - mean('gl50', SAME, 'ime'), mean('gl53', SAME, 'imm') - mean('gl50', SAME, 'imm')))
