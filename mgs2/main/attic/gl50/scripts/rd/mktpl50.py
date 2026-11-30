"""mktpl50.py (python3 -I; gl50): rd/rd50pc.tpl.py from build_gl49/rd/rd49pc.tpl.py by exact replacements (each must match once): the
DRY section becomes DRY COUNTERS + LEVER R + PEOPLE NP6 SPLIT + ME BY CHAIN (rdme49.py's summary, gl50's turn groups) + MEMORY AT START;
the hashes split at vb 30,500 against gl49's emulator run; the OPT2 word check knows bit 30 (lever R).  Run once; mkpc50.py then fills
the template from the emulator's run."""
src = open('/home/claude/main/build_gl49/rd/rd49pc.tpl.py').read()
HEAD = '''# rd50pc.py: read an MGS2 harness gl50 PSP run on the PC.   python -I rd50pc.py <LOGS\\gl50 folder>
# Standard library only, one file; reads the folder's log.txt, steps.csv, crash.txt, endtest.txt, battery.txt; writes nothing.
# gl50 = gl49 + (1) LEVER R (OPT2 bit 30): the ME's walk passes the chain-10 stage program's items (the radar lines) whose VU writes a later
# item of the same half writes again, calling the converter exactly as before (the GE words are the same, proven on the PC twin); in
# alternate turns of the rain wait: t66 t68 (half rate, plain), t71 t73 (half rate, dry), t76 (full rate), each against the mean of its two
# neighbours of the same rate and kind; (2) the PEOPLE TIMERS on the GE-native path (np6 records): one np6 group in ~16 timed at the walk
# and at its flush by the path it took (today's vertex loop, N-ref, N-copy), 'people np6 split' lines; (3) MEMORY AT START lines (the
# user partition's free memory and largest block, newlib's break, every module's segments) and MGS2_GE2_EARLY (off here); (4) the end
# test OFF (MGS2_ENDTEST=0).  Lever S (ship groups' state cooked) was dropped (README.txt).  gl49's freeze guards, half-rate probe and
# dry turns are kept: t55-t64 gl48's probe, t65-t69 half rate plain, t70-t74 half rate dry, t75-t77 full rate, t78 / t79 the walk with
# digests.  The pad's events after vb 30,500 are 1,300 vblanks later than gl48's (gl49's pad); the run ends at vb 32,000.
# THE HASHES ARE COMPARED WITH gl49's EMULATOR RUN TO vb 30,500 (= hashref_gl49's: gl45's to 29,500, gl48's probe to 30,500); the later
# hash lines, the digests and the content (t78, t79) with gl50's own (the PC twin with gl50's keys; the emulator's run equals it).
# New sections: LEVER R (pairs, ms a PICTURE, main CPU and ME; chain 10's walk by turn; the R counters against the emulator's run),
# PEOPLE NP6 SPLIT, ME BY CHAIN (rdme49.py's summary by turn group), MEMORY AT START.
# rd49pc.py's notes:
'''
def rep(a, b):
    global src
    assert src.count(a) == 1, a[:90]; src = src.replace(a, b)
rep('# rd49pc.py: read an MGS2 harness gl49 PSP run on the PC.   python -I rd49pc.py <LOGS\\gl49 folder>\n', HEAD)
rep("EH0, NH0 = '@@EH0@@', @@NH0@@       # gl49: the lines to vb 30,500 (SVB) of gl48's emulator run = hashref_gl48's (gl45's to 29,500)",
    "EH0, NH0 = '@@EH0@@', @@NH0@@       # gl50: the lines to vb 30,500 (SVB) of gl49's emulator run = hashref_gl49's (gl45's to 29,500)")
rep("EH1, NH1 = '@@EH1@@', @@NH1@@       # gl49: the lines after vb 30,500 of gl49's emulator run (= gl49's twin reference)",
    "EH1, NH1 = '@@EH1@@', @@NH1@@       # gl50: the lines after vb 30,500 of gl50's emulator run (= gl50's twin reference)")
rep("SVB = @@SVB@@                       # gl49: the last vblank of gl48's route (the pad's events after it are 1,300 vblanks later)",
    "SVB = @@SVB@@                       # gl50: the last vblank of gl49's schedule (gl50's turns differ after it)")
rep("DF, DH, DPAIRS = @@DF@@, @@DH@@, @@DPAIRS@@   # gl49: the dry turns at full / half rate; each dry turn's plain neighbours of its rate",
    "DF, DH = @@DF@@, @@DH@@   # gl50: the dry turns at full / half rate\n"
    "RT, RPAIRS = @@RT@@, @@RPAIRS@@   # gl50: lever R's turns; each R turn's neighbours of the same rate and kind\n"
    "REXP = @@REXP@@   # gl50: the emulator run's 'lever r' lines (vb a, R, runs, items, passed, STROW tags, runs with none passed, out of form)\n"
    "R50 = 0x40000000                    # gl50: lever R's bit in the OPT2 word")
rep("HT, POKES = @@HT@@, @@POKES@@       # gl49: every half-rate turn (gl48's probe, the plain and the dry ones of t71-t77); the pokes (vb, word) of the wait word 0x18db74",
    "HT, POKES = @@HT@@, @@POKES@@       # gl50: every half-rate turn (gl48's probe, t65-t74); the pokes (vb, word) of the wait word 0x18db74")
rep("print('== HASHES TO vb %d, gl48\\'s route (the game\\'s state against gl48\\'s reference hashref_gl48: gl45\\'s to 29,500, gl48\\'s probe to 30,500; '\n"
    "      'THE COMPARISON WITH gl48 STOPS HERE)",
    "print('== HASHES TO vb %d, gl49\\'s schedule (the game\\'s state against gl49\\'s emulator run = hashref_gl49: gl45\\'s to 29,500, gl48\\'s probe to 30,500; '\n"
    "      'THE COMPARISON WITH gl49 STOPS HERE)")
rep("print('== HASHES AFTER vb %d: the dry turns, the half-rate stretch, the walk (against gl49\\'s own reference",
    "print('== HASHES AFTER vb %d: lever R\\'s turns, the dry turns, the walk (against gl50\\'s own reference")
rep("print('== DIGESTS (the pictures\\' lists in the digest-on turns t78 plain and t79 DRY, K-N2BV + ALL at full rate on the walk, against gl49\\'s own reference)",
    "print('== DIGESTS (the pictures\\' lists in the digest-on turns t78 plain and t79 DRY, K-N2BV + ALL at full rate on the walk, R off, against gl50\\'s own reference)")
rep("print('== CONTENT (the pictures\\' content of t78 and t79, a native batch hashed as today\\'s; gl49\\'s twin\\'s lines)",
    "print('== CONTENT (the pictures\\' content of t78 and t79, a native batch hashed as today\\'s; gl50\\'s twin\\'s lines)")
rep("    PT[t] = (a, b, ('D' if t in DF or t in DH else '') + ('H' if t in HT else 'F'))",
    "    PT[t] = (a, b, ('D' if t in DF or t in DH else '') + ('H' if t in HT else 'F') + ('R' if t in RT else ''))")
rep("    if w is not None and w != OPT2W(k): bad.append((vb, 'OPT2 word %s, the table\\'s %s' % (w, OPT2W(k))))",
    "    w50 = '%08x' % ((int(OPT2W(k), 16) & ~R50) | (R50 if t in RT else 0))   # gl50: bit 30 = lever R, set in its turns only\n"
    "    if w is not None and w != w50: bad.append((vb, 'OPT2 word %s, the table\\'s %s' % (w, w50)))")
rep("print('   title: %r (%s)' % (tl[:60], 'gl49' if 'gl49' in tl else 'NOT gl49'))",
    "print('   title: %r (%s)' % (tl[:60], 'gl50' if 'gl50' in tl else 'NOT gl50'))")
rep("print('== GL49 FREEZE GUARDS AND END TEST:')", "print('== GL49 FREEZE GUARDS (kept in gl50) AND END TEST (OFF in gl50: MGS2_ENDTEST=0, expected \"OFF\"):')")
a = src.index('# ---- gl49: THE DRY TURNS ----'); b = src.index("print('== GL46 / GL47 WITNESS AND BLACK BOX")
NEW = r'''# ---- gl50: THE DRY TURNS' COUNTERS (gl49's dry cut, kept: t70-t74 half rate, t79 the walk) ----
print('== DRY COUNTERS (gl49\'s dry cut, MGS2_HALF_CYCLE 3eb, in gl50\'s t70-t74 (half rate, with lever R in t71 t73) and t79 (the walk); '
      'the turns\' figures are in LEVER R and PROBE above; gl49\'s dry pairs: gl49\'s reader):')
DT = [(int(m.group(1)), [int(x) for x in m.group(2, 3, 4, 5)]) for m in (re.match(r'dry49 turn vb (\d+)-\d+: acts skipped (\d+), sea builder calls (\d+) \(returned at entry (\d+)\), near sheet blocks left out (\d+)', s) for s in la) if m]
DTE = {a: v for a, v in DRYEXP[0]}
for a, v in DT: print('     vb %d (t%d%s): %s  [%s]' % (a, (a - 24001) // 100, ' dry' if (a - 24001) // 100 in DF + DH else ' NOT A DRY TURN', ' '.join(str(x) for x in v[:4]), ' '.join(str(x) for x in DTE.get(a, ['-']))))
print('   DRY CHECK: %s' % ('the dry turns\' counters equal the emulator\'s run, and only the dry turns have a line' if {a: v[:4] for a, v in DT} == {a: v[:4] for a, v in DRYEXP[0]} else
      'DIFFERENT from the emulator\'s run (or the run ended early): look at the lines above'))
de = [s for s in la if s.startswith('dry49:')]
print('   end line: %s' % (de[-1][:400] if de else 'NONE (the run did not reach its summary)'))
# ---- gl50: LEVER R ----
print('== LEVER R (gl50, OPT2 bit 30): the ME\'s walk passes the chain-10 stage program\'s items (the radar lines) whose VU writes a later item '
      'of their half writes again; the converter is called exactly as before (the GE words are the same: PC twin, every frame).  Each R turn '
      'against the mean of its two neighbours of the same rate and kind; ms a PICTURE (main = the main CPU, ME = the ME busy, P = max) and the '
      'ME\'s chain-10 walk a picture.  [C model] before this run: see README.txt.')
RL = {}
for s in la:
    m = re.match(r'lever r vb (\d+)-(\d+) me turn R (\d) .*?: runs (\d+), their items (\d+), items passed (\d+), STROW tags in runs (\d+), runs with none passed (\d+), items out of form (\d+)', s)
    if m: RL[int(m.group(1))] = (int(m.group(3)), [int(x) for x in m.groups()[3:]])
REX = {a: (r, v) for a, r, v in REXP}
print('   lever r lines: %d (the emulator\'s run: %d).  By turn: vb t | R logged | runs, items, passed, STROW tags, runs with none passed, out of form  [the emulator\'s run]' % (len(RL), len(REX)))
rbad = []
for a in sorted(RL):
    t = (a - 24000) // 100; r, v = RL[a]
    if t < 55 or t > 79: continue
    e = REX.get(a)
    print('     %d t%d%s | R %d | %s  [%s]' % (a, t, ' (R turn)' if t in RT else '', r, ' '.join(str(x) for x in v), '-' if e is None else 'R %d: %s' % (e[0], ' '.join(str(x) for x in e[1]))))
    if v[5]: rbad.append((a, 'items out of form %d' % v[5]))
    if t in RT and v[2] == 0: rbad.append((a, 'an R turn with no item passed'))
    if t not in RT and v[0] > 4: rbad.append((a, 'R runs %d in a turn without R (more than a boundary picture)' % v[0]))
tot = [sum(RL[a][1][i] for a in RL) for i in range(6)]; tex = [sum(REX[a][1][i] for a in REX) for i in range(6)]
print('   totals: runs %d, items %d, passed %d (%.1f %%), STROW tags %d, runs with none passed %d, out of form %d  [the emulator\'s run: %s] %s' % (
      tot[0], tot[1], tot[2], 100.0 * tot[2] / tot[1] if tot[1] else 0, tot[3], tot[4], tot[5], ' '.join(str(x) for x in tex),
      'EQUAL' if tot == tex else 'DIFFERENT (a turn boundary or a picture the ME did not walk: look at the turns above)'))
print('   R CHECK: %s' % (rbad or 'none (R turns pass items, the other turns none, nothing out of form)'))
MEC = {}
for s in la:
    m = re.match(r'me chains vb (\d+)-(\d+) .*?lists read (\d+).*?\(groups\):(.*) the ME.s walks ([\d.]+) ms', s)
    if m:
        d = {}
        for q in m.group(4).split(';'):
            n = re.match(r'\s*(\d+|the transfers. ends \(held calls\)|other transfers): (\d+), ([\d.]+), (\d+), ([\d.]+) \((\d+)\)', q)
            if n: d[int(n.group(1)) if n.group(1).isdigit() else ('ends' if 'ends' in n.group(1) else 'other')] = float(n.group(3))
        MEC[(int(m.group(1)) - 24000) // 100] = (int(m.group(3)), float(m.group(5)), d)
def c10(t): c = MEC.get(t); return None if not c or not c[0] else c[2].get(10, 0.0) / c[0]
def cwk(t): c = MEC.get(t); return None if not c or not c[0] else c[1] / c[0]
def dpair(t, nb, f):
    out = []
    for k, nm in KS:
        dv = f(t, k); fv = [f(u, k) for u in nb]
        fv = None if not fv or any(v is None for v in fv) else sum(fv) / len(fv)
        out.append((nm, dv, fv))
    return out
def dline(t, nb, f, unit):
    if t not in PT or any(u not in PT for u in nb) or not nb: print('   t%d: no pair (%s)' % (t, nb)); return None
    row = dpair(t, nb, f)
    print('   t%d %s vs %s (%s): ' % (t, PT[t][2], ' '.join('t%d %s' % (u, PT[u][2]) for u in nb), unit) + '; '.join('%s %s %s %s %s' % (nm, '-' if dv is None else '%.2f' % dv,
          '-' if fv is None else '%.2f' % fv, '-' if dv is None or fv is None else '%+.2f' % (dv - fv), '-' if dv is None or not fv else '%.3f' % (dv / fv)) for nm, dv, fv in row))
    return row
print('   PAIRS (ms a PICTURE): R turn, the mean of its neighbours, R - them, R / them for ' + ', '.join(n for _, n in KS))
RR = {}
for t, nb in RPAIRS:
    r = dline(t, nb, pic, 'a picture')
    cr, cn = c10(t), [c10(u) for u in nb]; wr, wn = cwk(t), [cwk(u) for u in nb]
    if cr is not None and None not in cn:
        print('      chain 10\'s walk a picture: R %.2f, neighbours %.2f (%+.2f); the ME\'s walks a picture: R %s, neighbours %s' % (cr, sum(cn) / len(cn), cr - sum(cn) / len(cn),
              '-' if wr is None else '%.2f' % wr, '-' if None in wn else '%.2f' % (sum(wn) / len(wn))))
    if r: RR.setdefault(PT[t][2].replace('R', ''), []).append((t, nb, r, cr, None if None in cn else sum(cn) / len(cn)))
for g in ('H', 'DH', 'F'):
    ps = RR.get(g)
    if not ps: continue
    gi = lambda i: (None, None) if any(p[2][i][1] is None or p[2][i][2] is None for p in ps) else (sum(p[2][i][1] for p in ps) / len(ps), sum(p[2][i][2] for p in ps) / len(ps))
    print('   MEAN OF THE %d %s PAIRS (ms a PICTURE): ' % (len(ps), {'H': 'HALF-RATE PLAIN', 'DH': 'HALF-RATE DRY', 'F': 'FULL-RATE'}[g]) + '; '.join('%s R %s base %s R-base %s' % (nm,
          *(('-',) * 3 if gi(i)[0] is None else ('%.2f' % gi(i)[0], '%.2f' % gi(i)[1], '%+.2f' % (gi(i)[0] - gi(i)[1])))) for i, (k, nm) in enumerate(KS)))
    (wr_, wb), (mr, mb), (er, eb) = gi(0), gi(1), gi(2)
    cc = [(p[3], p[4]) for p in ps if p[3] is not None and p[4] is not None]
    if None not in (wr_, wb, mr, mb, er, eb):
        print('   READING, %s: the ME %.1f vs %.1f ms a picture (%+.1f, %+.1f %%), chain 10\'s walk %s; the main CPU %.1f vs %.1f; a picture %.1f vs %.1f ms (%.2f vs %.2f fps), %s-BOUND with R.' % (
              g, er, eb, er - eb, 100 * (er / eb - 1), '%.2f vs %.2f' % (sum(a for a, _ in cc) / len(cc), sum(b for _, b in cc) / len(cc)) if cc else '-', mr, mb, wr_, wb, 1000 / wr_, 1000 / wb,
              'ME' if er > mr else 'MAIN-CPU'))
# ---- gl50: THE PEOPLE'S GE-NATIVE PATH (np6) BY STAGE ----
print('== PEOPLE NP6 SPLIT (gl50, ge/natsplit.h NS_B6W / NS_B6F: one np6 group in ~16 timed at the ME\'s walk (lw_nat6) and again at its flush '
      'by the path xc_lit_c2 took: today\'s vertex loop, N-ref (the cooked mesh referenced), N-copy (copied and redone); us a timed group by stage; '
      'each stage holds one clock read, ~0.5 us).  Turn groups as ME BY CHAIN below.')
def stg(seg):
    return [(n.strip(), float(v)) for n, v in re.findall(r'\s*(.+?) (-?\d+\.\d+),', seg)]
P6 = {}
for s in la:
    m = re.match(r'people np6 split vb (\d+)-(\d+) me turn .*?: np6 groups in the timed walks (\d+), of them timed at the walk (\d+), at their flush (\d+) '
                 r'\(today.s path (\d+), N-ref (\d+), N-copy (\d+); failed (\d+)\); us a timed group by stage \(each holds one read\); at the walk:(.*)$', s)
    if not m: continue
    rest = m.group(10); parts = rest.split('; ')
    d = dict(seen=int(m.group(3)), walk=int(m.group(4)), flush=int(m.group(5)), pf=[int(m.group(6)), int(m.group(7)), int(m.group(8))], bad=int(m.group(9)), w=stg(parts[0]), f={}, cook=None)
    for q in parts[1:]:
        n = re.match(r'at the flush, (today.s path|N-ref|N-copy):(.*)$', q)
        if n: d['f'][n.group(1).replace('’', "'")] = stg(n.group(2)); continue
        n = re.match(r'cook counts: converted with a cook (\d+), N-ref (\d+), N-copy (\d+), nothing drawn (\d+), declined \(no match\) (\d+), blended vertices redone (\d+), alpha redone (\d+), depth w from the cook (\d+)', q)
        if n: d['cook'] = [int(x) for x in n.groups()]
    P6[(int(m.group(1)) - 24000) // 100] = d
def tgrp(t):
    if t < 55 or t > 77: return None
    return ('R ' if t in RT else '') + ('dry ' if t in DF or t in DH else 'plain ') + ('half' if t in HT else 'full')
print('   lines: %d.  By turn: t group | np6 groups seen, timed at the walk, at the flush (today, N-ref, N-copy; failed) | walk sum us | flush sum us by path | cook: with a cook, N-ref, N-copy, nothing drawn, declined, blended redone, alpha redone, depth w' % len(P6))
for t in sorted(P6):
    if t < 55 or t > 79: continue
    d = P6[t]
    print('     t%d %s | %d %d %d (%s; %d) | %.1f | %s | %s' % (t, tgrp(t) or 'walk', d['seen'], d['walk'], d['flush'], ' '.join(str(x) for x in d['pf']), d['bad'], sum(v for _, v in d['w']),
          ' '.join('%s %.1f' % (k, sum(v for _, v in sv)) for k, sv in d['f'].items()) or '-', ' '.join(str(x) for x in d['cook']) if d['cook'] else '-'))
G6 = {}
for t, d in P6.items():
    g = tgrp(t)
    if g: G6.setdefault(g, []).append(d)
for g in sorted(G6):
    ds = G6[g]; nw = sum(d['walk'] for d in ds)
    if not nw: continue
    acc = {}
    for d in ds:
        for k, v in d['w']: acc[k] = acc.get(k, 0) + v * d['walk']
    print('   --- %s (%d turns): at the walk, us a timed group (%d timed): %s; sum %.1f' % (g, len(ds), nw, ', '.join('%s %.2f' % (k, v / nw) for k, v in acc.items()), sum(acc.values()) / nw))
    for i, pn in enumerate(("today's path", 'N-ref', 'N-copy')):
        nf = sum(d['pf'][i] for d in ds)
        if not nf: continue
        acc = {}
        for d in ds:
            for k, v in d['f'].get(pn, []): acc[k] = acc.get(k, 0) + v * d['pf'][i]
        print('       at the flush, %s (%d timed): %s; sum %.1f' % (pn, nf, ', '.join('%s %.2f' % (k, v / nf) for k, v in acc.items()), sum(acc.values()) / nf))
    ck = [sum(d['cook'][i] for d in ds if d['cook']) for i in range(8)]
    print('       cook counts over the group: converted with a cook %d, N-ref %d, N-copy %d, nothing drawn %d, declined %d, blended vertices redone %d, alpha redone %d, depth w from the cook %d' % tuple(ck))
# ---- gl50: THE MEDIA ENGINE BY CHAIN (rdme49.py's summary, gl50's turn groups) ----
print('== ME BY CHAIN (rdme49.py, gl50\'s groups: R / plain or dry / half or full; ms a PICTURE = ms in the turn / the lists the ME read in it)')
CHN = {2: 'people', 3: 'ship (opaque)', 5: 'sea', 6: 'sorted prims+meshes', 10: 'stage program (radar lines)'}
ME = {}
for s in la:
    m = re.match(r'me turn vb (\d+)-(\d+) \(([\d.]+) ms\): the ME.s own time \(ms\): records ([\d.]+), thinning ([\d.]+), fills ([\d.]+), walks ([\d.]+), hooks ([\d.]+) '
                 r'\(frame ends and lists ([\d.]+), GE waits ([\d.]+), the rest ([\d.]+)\), hand-over ([\d.]+), idle ([\d.]+), all ([\d.]+)', s)
    if m:
        g = [float(x) for x in m.groups()[2:]]
        ME[(int(m.group(1)) - 24000) // 100] = dict(rec=g[1], thin=g[2], fill=g[3], walk=g[4], lists=g[6], gew=g[7], hand=g[9], idle=g[10], all=g[11])
GM = {}
for t in sorted(set(MEC) | set(ME)):
    g = tgrp(t)
    if g: GM.setdefault(g, []).append(t)
for g in sorted(GM):
    tl = GM[g]
    def npic(t): return MEC[t][0] if t in MEC and MEC[t][0] else (100 if 'half' in g else 50)
    mp = [(ME[t], npic(t)) for t in tl if t in ME]
    print('   --- %s: %d turns (t%s), ms a PICTURE' % (g, len(tl), ' t'.join(str(t) for t in tl)))
    if mp:
        av = lambda k: sum(x[k] / p for x, p in mp) / len(mp)
        busy = sum((x['all'] - x['idle'] - x['gew']) / p for x, p in mp) / len(mp)
        print('     ME own time: busy %.1f = walks %.1f + records %.1f + fills %.1f + frame ends and lists %.1f + hand-over %.1f + thinning %.1f; GE waits %.1f, idle %.1f'
              % (busy, av('walk'), av('rec'), av('fill'), av('lists'), av('hand'), av('thin'), av('gew'), av('idle')))
    cc = [MEC[t] for t in tl if t in MEC and MEC[t][0]]
    if cc:
        ks = sorted({k for c in cc for k in c[2]}, key=lambda k: (isinstance(k, str), k if not isinstance(k, str) else 0, str(k)))
        wk = sum(c[1] / c[0] for c in cc) / len(cc)
        print('     ME walks by chain (sum %.1f; lists read a turn %.1f): %s' % (wk, sum(c[0] for c in cc) / len(cc), '; '.join(
              '%s %.2f' % (k if isinstance(k, str) else '%d %s' % (k, CHN.get(k, 'chain %d' % k)), sum(c[2].get(k, 0.0) / c[0] for c in cc) / len(cc)) for k in ks
              if sum(c[2].get(k, 0.0) / c[0] for c in cc) / len(cc) >= 0.05)))
print('   by turn (t55-t77): t group pictures: walks a picture | people / ship / sea / sorted / stage program (chain 10) / ends a picture')
for t in sorted(MEC):
    if tgrp(t) is None or not MEC[t][0]: continue
    c = MEC[t]; f_ = lambda k: c[2].get(k, 0.0) / c[0]
    print('     t%d %s %d: %.1f | %.1f / %.1f / %.1f / %.1f / %.2f / %.1f' % (t, tgrp(t), c[0], c[1] / c[0], f_(2), f_(3), f_(5), f_(6), f_(10), f_('ends')))
# ---- gl50: MEMORY AT START ----
print('== MEMORY AT START (gl50, logs only; the emulator\'s free memory is not the PSP\'s: an XMB start has ~4 MB less than a PC-link start):')
for s in la:
    if s.startswith(('memory at start (gl50)', 'picture (gl50)')): print('   ', s[:300])
for s in la:
    if 'second frame memory' in s or 'heap headroom' in s or s.startswith('newlib'): print('   ', s[:300]); break
'''
src = src[:a] + NEW + src[b:]
open('/home/claude/main/build_gl50/rd/rd50pc.tpl.py', 'w').write(src)
print('rd50pc.tpl.py', len(src), 'bytes')
