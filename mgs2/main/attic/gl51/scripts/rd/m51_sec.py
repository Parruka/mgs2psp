# ---- gl51: M51 ----
print('== M51 (gl51, MGS2_M51_CYCLE a turn): bit 1 the textures answered by their record within a picture (ge/gelive.c gl_tex), bit 2 the '
      'native groups\' A+D packets decoded in line (ge/xlate.c kick_ad); bit 4 left out.  Each proven on the PC twin (the same game state, '
      'every frame\'s GE list).  Each M51 turn against the mean of its two neighbours (M51 0, the same rate, dry and R); ms a PICTURE.  '
      'Expected [C model] / [I] figures: README.txt; ME levers have given 0.5-0.7x of their model figures on the PSP.')
ML = {}
for s in la:
    m = re.match(r'm51 vb (\d+)-(\d+) turn word ([0-9a-f]+) me (\d) \(gl51.*?\): tex look-ups (\d+), answered (\d+), recorded (\d+), not in the table (\d+), '
                 r'stale: mode (\d+), generation (\d+), entries (\d+), CLUT rows (\d+), CLUT id (\d+); A\+D packets in line (\d+), the generic way (\d+)', s)
    if m: ML[int(m.group(1))] = (int(m.group(3), 16), int(m.group(4)), [int(x) for x in m.groups()[4:]])
MEX = {a: (w, v) for a, w, v in MEXP}
print('   m51 lines: %d (the emulator\'s run: %d).  By turn: vb t | word logged (schedule) | look-ups, answered (%%), recorded, not in the table, stale '
      '(mode gen entries rows id) | A+D packets in line, generic  [the emulator\'s run]' % (len(ML), len(MEX)))
mbad = []
for a in sorted(ML):
    t = (a - 24000) // 100; w, me_, v = ML[a]
    if t < 55 or t > 79: continue
    e = MEX.get(a); ws = M51T.get(t, 0)
    print('     %d t%d | %x (%x) | %d %d (%s) %d %d %s | %d %d  [%s]' % (a, t, w, ws, v[0], v[1], '%.0f %%' % (100.0 * v[1] / v[0]) if v[0] else '-', v[2], v[3],
          ' '.join(str(x) for x in v[4:9]), v[9], v[10], '-' if e is None else '%x: %s' % (e[0], ' '.join(str(x) for x in e[1]))))
    if w != ws: mbad.append((a, 'word %x, the schedule %x' % (w, ws)))
    if ws & 1 and v[1] == 0: mbad.append((a, 'a bit-1 turn with no texture answered'))
    if ws & 2 and v[9] == 0: mbad.append((a, 'a bit-2 turn with no A+D packet in line'))
    if not ws & 1 and v[1] > 400: mbad.append((a, 'answers %d in a turn without bit 1 (more than a boundary picture)' % v[1]))
    if not ws & 2 and v[9] > 400: mbad.append((a, 'A+D in line %d in a turn without bit 2 (more than a boundary picture)' % v[9]))
tot = [sum(ML[a][2][i] for a in ML) for i in range(11)]; tex = [sum(MEX[a][1][i] for a in MEX) for i in range(11)]
print('   totals: look-ups %d, answered %d (%.1f %%), A+D in line %d, generic %d  [the emulator\'s run: %d, %d, %d, %d] %s' % (tot[0], tot[1], 100.0 * tot[1] / tot[0] if tot[0] else 0,
      tot[9], tot[10], tex[0], tex[1], tex[9], tex[10], 'EQUAL' if tot == tex else 'DIFFERENT (a turn boundary or a picture the ME did not walk: look at the turns above)'))
print('   M51 CHECK: %s' % (mbad or 'none (each turn\'s word is the schedule\'s; bit turns answer, the others do not)'))
def ppl(t):   # the people's ME time a picture [C]: np6 groups seen in the timed walks / the lists read x (walk + the flush by path) us a timed group
    d = P6.get(t); c = MEC.get(t)
    if not d or not c or not c[0] or not d['walk']: return None
    wk = sum(v for _, v in d['w']); nf = sum(d['pf']); fl = 0.0
    for i, pn in enumerate(("today's path", 'N-ref', 'N-copy')):
        if nf and d['pf'][i]: fl += d['pf'][i] / nf * sum(v for _, v in d['f'].get(pn, []))
    return d['seen'] / c[0] * (wk + fl) / 1000.0
print('   PAIRS (ms a PICTURE): M51 turn, the mean of its neighbours, M51 - them, M51 / them for ' + ', '.join(n for _, n in KS) + '; then the people\'s ME time a picture')
MR = {}
for t, nb in MPAIRS:
    r = dline(t, nb, pic, 'a picture')
    pt, pn = ppl(t), [ppl(u) for u in nb]
    print('      M51 %x: the people\'s ME time a picture %s, neighbours %s (%s)' % (M51T.get(t, 0), '-' if pt is None else '%.2f' % pt, '-' if None in pn else '%.2f' % (sum(pn) / len(pn)),
          '-' if pt is None or None in pn else '%+.2f' % (pt - sum(pn) / len(pn))))
    if r: MR.setdefault((M51T.get(t, 0), 'half' if t in HT else 'full'), []).append((t, r, pt, None if None in pn else sum(pn) / len(pn)))
for k in sorted(MR):
    ps = MR[k]
    gi = lambda i: (None, None) if any(p[1][i][1] is None or p[1][i][2] is None for p in ps) else (sum(p[1][i][1] for p in ps) / len(ps), sum(p[1][i][2] for p in ps) / len(ps))
    print('   MEAN OF THE %d M51 %x PAIRS AT %s RATE (ms a PICTURE): ' % (len(ps), k[0], k[1].upper()) + '; '.join('%s M51 %s base %s M51-base %s' % (nm,
          *(('-',) * 3 if gi(i)[0] is None else ('%.2f' % gi(i)[0], '%.2f' % gi(i)[1], '%+.2f' % (gi(i)[0] - gi(i)[1])))) for i, (_, nm) in enumerate(KS)))
    pp2 = [(p[2], p[3]) for p in ps if p[2] is not None and p[3] is not None]
    if pp2: print('      the people\'s ME time a picture: M51 %.2f, base %.2f (%+.2f)' % (sum(a for a, _ in pp2) / len(pp2), sum(b for _, b in pp2) / len(pp2), sum(a - b for a, b in pp2) / len(pp2)))
SL = [(t, ppl(t)) for t in sorted(M51T) if M51T[t] == 3 and t in HT]
SB = [(t, ppl(t)) for t in sorted(P6) if t in HT and t >= 65 and M51T.get(t, 0) == 0]
v = [x for _, x in SL if x is not None]; b = [x for _, x in SB if x is not None]
print('   STOP LINE (gl51): the people\'s ME time a picture at half rate with every bit (M51 3: %s) %s ms, against <= 18.3: %s;  M51 0 at half rate (%s): %s ms' % (
      ' '.join('t%d %s' % (t, '-' if x is None else '%.2f' % x) for t, x in SL), '-' if not v else '%.2f' % (sum(v) / len(v)),
      'NO DATA' if not v else 'MET' if sum(v) / len(v) <= 18.3 else 'NOT MET (%.2f over)' % (sum(v) / len(v) - 18.3), ' '.join('t%d' % t for t, _ in SB), '-' if not b else '%.2f' % (sum(b) / len(b))))
