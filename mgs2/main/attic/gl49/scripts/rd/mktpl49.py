"""mktpl49.py (python3 -I; gl49): rd/rd49pc.tpl.py from build_gl48/rd/rd48pc.tpl.py by exact replacements (each must match once) and two
new sections (DRY, GL49).  Run once; mkpc49.py then fills the template from the emulator's run."""
src = open('/home/claude/main/build_gl48/rd/rd48pc.tpl.py').read()
HEAD = '''# rd49pc.py: read an MGS2 harness gl49 PSP run on the PC.   python -I rd49pc.py <LOGS\\gl49 folder>
# gl49 = gl48 + (1) FREEZE GUARDS in the EBOOT (every thread we make runs with the FPU's exception enables off; the FPU flags each thread
# raised are logged every window, 'fpu49' lines, and at the end; our 64-bit divisions answer a zero divisor without a trap, 'div49'
# lines; our code's division checks no longer trap), (2) the crash catcher's END TEST at the end screen (MGS2_ENDTEST=1, endtest.txt:
# an FPU 0/0 and a 'break' in a helper thread, after every log is closed), (3) DRY-DECK turns after gl48's probe: no rain, no sea,
# still lamps and ropes, no thunder flash or chimney smoke (MGS2_HALF_CYCLE 3eb) at full rate (t65 t67 t69) and half rate (t72 t74 t76;
# the wait word 2 from vb 31,100 to 31,800), each between plain turns of its rate, and t79 on the walk (t78 plain, both with digests).
# The pad's events after vb 30,500 are 1,300 vblanks later than gl48's (Snake stands to 31,800).  The run ends at vb 32,000 (t79).
# THE HASHES ARE COMPARED WITH gl48's REFERENCE TO vb 30,500 (= gl45's to 29,500, gl48's probe after it); the later hash lines, the
# digests and the content (t78, t79) with gl49's own (the PC twin with gl49's keys and pad; the emulator's run equals it).
# New sections: DRY (each dry turn against the mean of its plain neighbours of the same rate, ms a PICTURE and a STEP, main CPU and ME;
# the dry counters by turn against the emulator's run) and GL49 (the threads' FPU flags, the zero divisors, the pokes, the end test).
# rd48pc.py's notes:
'''
def rep(a, b):
    global src
    assert src.count(a) == 1, a[:80]; src = src.replace(a, b)
rep('# rd48pc.py: read an MGS2 harness gl48 PSP run on the PC.   python -I rd48pc.py <LOGS\\gl48 folder>\n', HEAD)
rep("EH0, NH0 = '@@EH0@@', @@NH0@@       # gl48: the lines to vb 29,500 (PVB) of gl47's emulator run = hashref_gl45's lines",
    "EH0, NH0 = '@@EH0@@', @@NH0@@       # gl49: the lines to vb 30,500 (SVB) of gl48's emulator run = hashref_gl48's (gl45's to 29,500)")
rep("EH1, NH1 = '@@EH1@@', @@NH1@@       # gl48: the lines after vb 29,500 of gl48's emulator run (= gl48's twin reference)",
    "EH1, NH1 = '@@EH1@@', @@NH1@@       # gl49: the lines after vb 30,500 of gl49's emulator run (= gl49's twin reference)\n"
    "SVB = @@SVB@@                       # gl49: the last vblank of gl48's route (the pad's events after it are 1,300 vblanks later)\n"
    "HP = @@HP@@                        # gl49: gl48's probe's half-rate turns (its pairs)\n"
    "DF, DH, DPAIRS = @@DF@@, @@DH@@, @@DPAIRS@@   # gl49: the dry turns at full / half rate; each dry turn's plain neighbours of its rate\n"
    "DRYEXP = @@DRYEXP@@   # gl49: the emulator run's 'dry49 turn' lines (vb a, acts skipped, sea builder calls, returned, sheets) and its 'dry49:' end line")
rep("HT, POKES = @@HT@@, @@POKES@@       # gl48: the half-rate turns; the pokes (vb, word) of the wait word 0x18db74",
    "HT, POKES = @@HT@@, @@POKES@@       # gl49: every half-rate turn (gl48's probe, the plain and the dry ones of t71-t77); the pokes (vb, word) of the wait word 0x18db74")
rep("H0 = [h for h in H if int(h.split()[0]) <= PVB]; H1 = [h for h in H if int(h.split()[0]) > PVB]",
    "H0 = [h for h in H if int(h.split()[0]) <= SVB]; H1 = [h for h in H if int(h.split()[0]) > SVB]")
rep("print('== HASHES TO THE PROBE\\'S START, vb 500-%d (the game\\'s state against gl45\\'s reference, hashref_gl45 298f4eab, as gl45-gl47; THE COMPARISON '\n"
    "      'WITH gl45 STOPS HERE): %d lines, %s (expected %d, %s): %s' % (PVB, len(H0), md(H0), NH0, EH0, 'EQUAL' if md(H0) == EH0 and len(H0) == NH0 else 'DIFFERENT'))",
    "print('== HASHES TO vb %d, gl48\\'s route (the game\\'s state against gl48\\'s reference hashref_gl48: gl45\\'s to 29,500, gl48\\'s probe to 30,500; '\n"
    "      'THE COMPARISON WITH gl48 STOPS HERE): %d lines, %s (expected %d, %s): %s' % (SVB, len(H0), md(H0), NH0, EH0, 'EQUAL' if md(H0) == EH0 and len(H0) == NH0 else 'DIFFERENT'))")
rep("print('== HASHES OF THE PROBE STRETCH, after vb %d (against gl48\\'s own reference: the PC twin with these keys, the emulator equal): %d lines, %s (expected %d, %s): %s' % (\n"
    "      PVB, len(H1), md(H1), NH1, EH1,",
    "print('== HASHES AFTER vb %d: the dry turns, the half-rate stretch, the walk (against gl49\\'s own reference: the PC twin with these keys and pad, the emulator equal): %d lines, %s (expected %d, %s): %s' % (\n"
    "      SVB, len(H1), md(H1), NH1, EH1,")
rep("print('== DIGESTS (the pictures\\' lists in the digest-on turn t67, K-N2BV + ALL at full rate after the probe, against gl48\\'s own reference; t73 is not run)",
    "print('== DIGESTS (the pictures\\' lists in the digest-on turns t78 plain and t79 DRY, K-N2BV + ALL at full rate on the walk, against gl49\\'s own reference)")
rep("print('== CONTENT (the pictures\\' content of t67, a native batch hashed as today\\'s; gl48\\'s twin\\'s lines)",
    "print('== CONTENT (the pictures\\' content of t78 and t79, a native batch hashed as today\\'s; gl49\\'s twin\\'s lines)")
rep("    PT[t] = (a, b, 'H' if t in HT else 'F')", "    PT[t] = (a, b, ('D' if t in DF or t in DH else '') + ('H' if t in HT else 'F'))")
rep("    print('   t%d %s | %d %d (%d, %d) %d | %s %s %s %s | %s %s %s %s | %s | %s %s %s | %s | %s' % (t, r, st_,",
    "    print('   t%d %-2s | %d %d (%d, %d) %d | %s %s %s %s | %s %s %s %s | %s | %s %s %s | %s | %s' % (t, r, st_,")
rep("print('   PAIRS (ms a PICTURE): each half-rate turn against the mean of its two full-rate neighbours: H, F, H - F, H / F for ' + ', '.join(n for _, n in KS))",
    "print('   PAIRS (ms a PICTURE; gl48\\'s probe t56 t58 t60 t62): each half-rate turn against the mean of its two full-rate neighbours: H, F, H - F, H / F for ' + ', '.join(n for _, n in KS))")
rep("for h in HT:\n    nb = [u for u in (h - 1, h + 1) if u in PT and PT[u][2] == 'F']", "for h in HP:\n    nb = [u for u in (h - 1, h + 1) if u in PT and PT[u][2] == 'F']")
DRY = r'''# ---- gl49: THE DRY TURNS ----
print('== DRY (gl49): turns with no rain, no sea, still lamps and ropes, no thunder flash or chimney smoke (MGS2_HALF_CYCLE 3eb; the game\'s '
      'own logic for every other actor), against the mean of their plain neighbours of the same rate; ms a PICTURE (main = the main CPU, ME = '
      'the ME busy, P = max) and ms a STEP.  A ceiling of the "smaller version": what the main CPU and the ME save when the rain\'s and '
      'the sea\'s work and the lamps, ropes and weather are gone.  On the PC twin the dry turns\' GE lists are only ~0.3 % smaller (the '
      'sea is not in this camera\'s picture; the rain was already out of the picture but its near sheets), so the saving is mostly the main CPU\'s.')
DT = [(int(m.group(1)), [int(x) for x in m.group(2, 3, 4, 5, 6)]) for m in (re.match(r'dry49 turn vb (\d+)-\d+: acts skipped (\d+), sea builder calls (\d+) \(returned at entry (\d+)\), near sheet blocks left out (\d+)', s) for s in la) if m]
DTE = {a: v for a, v in DRYEXP[0]}
print('   dry49 turn lines (vb: acts skipped, sea builder calls, returned at entry, near sheet blocks left out; the emulator\'s run of this package in brackets):')
for a, v in DT: print('     vb %d (t%d%s): %s  [%s]' % (a, (a - 24001) // 100, ' dry' if (a - 24001) // 100 in DF + DH else ' NOT A DRY TURN', ' '.join(str(x) for x in v[:4]), ' '.join(str(x) for x in DTE.get(a, ['-']))))
dtv = {a: v[:4] for a, v in DT}
print('   DRY CHECK: %s' % ('the dry turns\' counters equal the emulator\'s run, and only the dry turns have a line' if dtv == {a: v[:4] for a, v in DRYEXP[0]} else
      'DIFFERENT from the emulator\'s run (or the run ended early): look at the lines above'))
de = [s for s in la if s.startswith('dry49:')]
print('   end line: %s' % (de[-1][:600] if de else 'NONE (the run did not reach its summary)'))
print('   the emulator\'s end line: %s' % DRYEXP[1][:600])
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
print('   PAIRS (ms a PICTURE): dry turn, the mean of its plain neighbours, dry - plain, dry / plain for ' + ', '.join(n for _, n in KS))
DR = {}
for t, nb in DPAIRS:
    r = dline(t, nb, pic, 'a picture')
    if r: DR.setdefault('H' if t in DH else 'F', []).append((t, nb, r))
print('   PAIRS (ms a STEP, the main CPU): main, logic, pipe')
for t, nb in DPAIRS:
    if t in PT and all(u in PT for u in nb):
        print('   t%d %s vs %s: ' % (t, PT[t][2], ' '.join('t%d' % u for u in nb)) + '; '.join('%s %s %s %s' % (k, '-' if stp(t, k) is None else '%.2f' % stp(t, k),
              '-' if any(stp(u, k) is None for u in nb) else '%.2f' % (sum(stp(u, k) for u in nb) / len(nb)),
              '-' if stp(t, k) is None or any(stp(u, k) is None for u in nb) else '%+.2f' % (stp(t, k) - sum(stp(u, k) for u in nb) / len(nb))) for k in ('main', 'logic', 'dg')))
for r in ('F', 'H'):
    ps = DR.get(r)
    if not ps: continue
    print('   MEAN OF THE %d %s-RATE DRY PAIRS (ms a PICTURE): ' % (len(ps), 'FULL' if r == 'F' else 'HALF') + '; '.join('%s dry %s plain %s dry/plain %s' % (nm,
          *(('-',) * 3 if any(p[2][i][1] is None or p[2][i][2] is None for p in ps) else
            ('%.2f' % (sum(p[2][i][1] for p in ps) / len(ps)), '%.2f' % (sum(p[2][i][2] for p in ps) / len(ps)), '%.3f' % (sum(p[2][i][1] for p in ps) / sum(p[2][i][2] for p in ps))))) for i, (k, nm) in enumerate(KS)))
    g = lambda i: (sum(p[2][i][1] for p in ps) / len(ps), sum(p[2][i][2] for p in ps) / len(ps)) if not any(p[2][i][1] is None or p[2][i][2] is None for p in ps) else (None, None)
    (wd, wp), (md_, mp), (ed, ep) = g(0), g(1), g(2)
    if None not in (wd, wp, md_, mp, ed, ep):
        print('   READING, %s rate: a dry picture takes %.1f ms (%.2f fps) against %.1f ms plain (%.2f fps); main CPU %.1f vs %.1f ms a picture (%+.1f %%), ME %.1f vs %.1f '
              '(%+.1f %%); the dry picture is %s-BOUND (main %.1f, ME %.1f).' % ('FULL' if r == 'F' else 'HALF', wd, 1000 / wd, wp, 1000 / wp, md_, mp, 100 * (md_ / mp - 1),
              ed, ep, 100 * (ed / ep - 1), 'ME' if ed > md_ else 'MAIN-CPU', md_, ed))
if 79 in PT and 78 in PT:
    print('   ON THE WALK (both with digests, one neighbour only, the scene moves: a hint, not a pair):'); dline(79, [78], pic, 'a picture')
'''
rep("print('== GL46 / GL47 WITNESS AND BLACK BOX", DRY + "print('== GL46 / GL47 WITNESS AND BLACK BOX")
GL49 = r'''print('== GL49 FREEZE GUARDS AND END TEST:')
tl = la[0] if la else ''
print('   title: %r (%s)' % (tl[:60], 'gl49' if 'gl49' in tl else 'NOT gl49'))
F49 = [s for s in la if s.startswith('fpu49 vb')]
print('   fpu49 window lines: %d (a line when a thread was made or a thread raised a flag it had not raised before)' % len(F49))
for s in F49[:6]: print('     ', s[:600])
if len(F49) > 6:
    print('      ...'); [print('     ', s[:600]) for s in F49[-3:]]
FE = [s for s in la if s.startswith('fpu49 ')and not s.startswith('fpu49 vb')]
print('   fpu49 at the end (%s):' % ('NONE: the run did not reach its summary; the window lines above are what there is' if not FE else '%d lines' % len(FE)))
for s in FE: print('     ', s[:300])
print('   the main thread (the game\'s, crt0\'s slot 0) must show FCR31 ... > ... with bits 7-11 clear, then 0x01000001 from main(); every other thread '
      'bits 7-11 clear after the guard.  Flags: I U O Z V counts; the game\'s own thread raises I and O routinely (no trap: its enables are off).')
D49 = [s for s in la if s.startswith('div49')]
print('   div49 lines (zero divisors in our 64-bit divisions; expected none): %s' % ('none' if not D49 else ''))
for s in D49: print('     ', s[:400])
P49 = [s for s in la if s.startswith('poke49')]
for s in P49: print('   ', s[:300], '(expected: 10 entries, 2 applied here)')
ET = rd(A, 'endtest.txt')
print('   endtest.txt (%d lines):' % len(ET))
for s in ET: print('     ', s[:500])
t1 = [s for s in ET if s.startswith('test 1')]; t2 = [s for s in ET if s.startswith('test 2')]
def ok_(s, c): return 'TOOK it' in s and 'Cause code %d (as expected)' % c in s and 'the same' in s and 'suspended by the writer' in s
if not ET: v = 'NO FILE (the run did not reach bb_start: look at log.txt)'
elif any('not run: the run has not reached its end screen' in s for s in ET): v = 'NOT RUN: the run did not reach its end screen (a stop or HOME before it)'
elif any('skipped' in s for s in ET): v = 'SKIPPED: ' + [s for s in ET if 'skipped' in s][0].split('skipped: ', 1)[1][:200]
elif any(': off' in s for s in ET): v = 'OFF (MGS2_ENDTEST not 1)'
else:
    v = 'test 1 (FPU, Cause 15): %s; test 2 (break, Cause 9): %s; %s' % ('PASS' if t1 and ok_(t1[0], 15) else 'FAIL' if t1 else 'NO LINE',
        'PASS' if t2 and ok_(t2[0], 9) else 'NOT RUN' if any('test 2 not run' in s for s in ET) else 'FAIL' if t2 else 'NO LINE (the PSP may have stopped in test 2)',
        'finished' if any(s.startswith('gl49 end test: done') for s in ET) else 'NO "done" LINE: the PSP stopped in the test (acceptable: every file was closed)')
print('   END TEST: %s' % v)
'''
rep("print('== PROBLEM COUNTERS (all should be none / 0):')", GL49 + "print('== PROBLEM COUNTERS (all should be none / 0):')")
src = src.replace('gl48\'s run ends at 30,800: t67\'s lines would come at t68', 'gl49\'s run ends at 32,000: t79\'s lines would come at t80')
open('/home/claude/main/build_gl49/rd/rd49pc.tpl.py', 'w').write(src)
print('rd49pc.tpl.py', len(src), 'bytes')
