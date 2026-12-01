# ---- gl52: N52 (the people drawn natively on the ME) ----
print('== N52 (gl52, MGS2_N52_CYCLE a turn = M51 bit 8): the people\'s np6 groups drawn natively by the ME\'s walk (ge/xlate.c xl_n52_group: '
      'the texture by its record, the GE state, matrices and streams handed to today\'s flush xc_lit_c2; no VIF/VU registration, no A+D '
      'decode, no CLUT load or drawn mark a group: the PS2 state is made once at each native run\'s end).  Proven on the PC twin: @@N52TWIN@@  '
      'Each N52 turn against the mean of its two neighbours (word 0, the same rate, dry and R); ms a PICTURE.  ME levers have given 0.5-0.7x '
      'of their model figures on the PSP.')
NRE = re.compile(r'n52 vb (\d+)-(\d+) turn word ([0-9a-f]+) me (\d) \(gl52.*?\): (.*)$')
NNM = ('groups', 'runs', 'not now', "today's way", 'VIF', 'path 1', 'entry', 'streams', 'A+D', 'VU areas', 'stream list', 'host', 'CLUT asked',
       'CLUT made', 'CLD 4/5', 'drawn at once', 'drawn at the end', 'drawn by a register', 'VU writes at ends', 'tex by record', 'with the rows',
       'recorded', 'looked up', 'memo', 'CLUT flushes')
NL = {}
for s in la:
    m = NRE.match(s)
    if m: NL[int(m.group(1))] = (int(m.group(3), 16), int(m.group(4)), [int(x) for x in re.findall(r'(?<![\w/])(\d+)(?![\w/])', m.group(5).replace('CLD 4/5', 'CLD').replace('path 1 ', 'pathone '))])
NX = {a: (w, v) for a, w, v in NEXP}
print('   n52 lines: %d (the emulator\'s run: %d).  By turn: vb t | word logged (schedule) | groups native in runs (not drawn now) | today\'s way '
      '(VIF path1 entry streams A+D areas list host) | CLUT asked made CLD4/5 | drawn once end reg | tex by record: covered, rows check; recorded looked-up memo  '
      '[the emulator\'s run: groups, today\'s way]' % (len(NL), len(NX)))
nbad = []; NG = []
for a in sorted(NL):
    t = (a - 24000) // 100; w, me_, v = NL[a]
    if t < 55 or t > 79 or len(v) < 25: continue
    e = NX.get(a); ws = M51T.get(t, 0)
    print('     %d t%d | %x (%x) | %d in %d (%d) | %d (%s) | %d %d %d | %d %d %d | %d, %d; %d %d %d  [%s]' % (a, t, w, ws, v[0], v[1], v[2], v[3], ' '.join(str(x) for x in v[4:12]),
          v[12], v[13], v[14], v[15], v[16], v[17], v[19], v[20], v[21], v[22], v[23], '-' if e is None else '%d, %d' % (e[1][0], e[1][3])))
    if (w & 8) != (ws & 8): nbad.append((a, 'word %x, the schedule %x' % (w, ws)))
    if ws & 8: NG.append(v[0])
    if ws & 8 and v[0] == 0 and t >= 1: nbad.append((a, 'an N52 turn with no native group'))
mg = sum(NG) / len(NG) if NG else 0
for a in sorted(NL):
    t = (a - 24000) // 100; w, me_, v = NL[a]
    if 55 <= t <= 79 and not M51T.get(t, 0) & 8 and v and v[0] > 0.05 * mg: nbad.append((a, '%d native groups in a turn without N52 (more than a boundary picture)' % v[0]))
tot = [sum(NL[a][2][i] for a in NL if len(NL[a][2]) >= 25) for i in range(25)]; tex = [sum(NX[a][1][i] for a in NX if len(NX[a][1]) >= 25) for i in range(25)]
ask = tot[19] + tot[20] + tot[22] + tot[23]
print('   totals: native groups %d in %d runs; today\'s way %d (%.2f %% of the people\'s groups in N52 turns); textures by record %d of %d asked (%.1f %%; '
      'memo %d, looked up %d)  [the emulator\'s run: %d groups, %d today\'s way] %s' % (tot[0], tot[1], tot[3], 100.0 * tot[3] / (tot[0] + tot[3]) if tot[0] + tot[3] else 0,
      tot[19] + tot[20], ask, 100.0 * (tot[19] + tot[20]) / ask if ask else 0, tot[23], tot[22], tex[0], tex[3],
      'EQUAL' if tot == tex else 'DIFFERENT (a turn boundary or a picture the ME did not walk: look at the turns above)'))
print('   N52 CHECK: %s' % (nbad or 'none (each turn\'s word is the schedule\'s; N52 turns draw natively, the others do not)'))
RE6 = {}
for s in la:
    m = re.match(r'people np6 split vb (\d+)-.*?N52 run ends (\d+), us each ([\d.]+), us a turn.s picture-share ([\d.]+)', s)
    if m: RE6[(int(m.group(1)) - 24000) // 100] = (int(m.group(2)), float(m.group(3)), float(m.group(4)))
def ppl52(t):   # the people's ME time a picture [C]: gl51's ppl (groups a picture x us a timed group, walk + flush) + the runs' ends a picture
    p = ppl(t); c = MEC.get(t)
    if p is None or not c or not c[0]: return None
    return p + (RE6[t][2] / c[0] / 1000.0 if t in RE6 else 0.0)
print('   runs\' ends (timed whole, every run while the split is on): ' + (', '.join('t%d %d ends, %.1f us each, %.3f ms a picture' % (t, RE6[t][0], RE6[t][1],
      RE6[t][2] / MEC[t][0] / 1000.0 if MEC.get(t) and MEC[t][0] else 0) for t in sorted(RE6) if 55 <= t <= 79) or 'none'))
print('   PAIRS (ms a PICTURE): N52 turn, the mean of its neighbours, N52 - them, N52 / them for ' + ', '.join(n for _, n in KS) + '; then the people\'s ME time a picture (with the runs\' ends)')
NR = {}
for t, nb in MPAIRS:
    if not M51T.get(t, 0) & 8: continue
    r = dline(t, nb, pic, 'a picture')
    pt, pn = ppl52(t), [ppl52(u) for u in nb]
    print('      word %x: the people\'s ME time a picture %s, neighbours %s (%s)' % (M51T.get(t, 0), '-' if pt is None else '%.2f' % pt, '-' if None in pn else '%.2f' % (sum(pn) / len(pn)),
          '-' if pt is None or None in pn else '%+.2f' % (pt - sum(pn) / len(pn))))
    if r: NR.setdefault((M51T.get(t, 0), 'half' if t in HT else 'full'), []).append((t, r, pt, None if None in pn else sum(pn) / len(pn)))
for k in sorted(NR):
    ps = NR[k]
    gi = lambda i: (None, None) if any(p[1][i][1] is None or p[1][i][2] is None for p in ps) else (sum(p[1][i][1] for p in ps) / len(ps), sum(p[1][i][2] for p in ps) / len(ps))
    print('   MEAN OF THE %d WORD %x PAIRS AT %s RATE (ms a PICTURE): ' % (len(ps), k[0], k[1].upper()) + '; '.join('%s lever %s base %s lever-base %s' % (nm,
          *(('-',) * 3 if gi(i)[0] is None else ('%.2f' % gi(i)[0], '%.2f' % gi(i)[1], '%+.2f' % (gi(i)[0] - gi(i)[1])))) for i, (_, nm) in enumerate(KS)))
    pp2 = [(p[2], p[3]) for p in ps if p[2] is not None and p[3] is not None]
    if pp2: print('      the people\'s ME time a picture: lever %.2f, base %.2f (%+.2f)' % (sum(a for a, _ in pp2) / len(pp2), sum(b for _, b in pp2) / len(pp2), sum(a - b for a, b in pp2) / len(pp2)))
for wd, nm in ((8, 'N52 alone'), (0xb, 'N52 + M51 1+2')):
    SL = [(t, ppl52(t)) for t in sorted(M51T) if M51T[t] == wd and t in HT]
    v = [x for _, x in SL if x is not None]
    print('   STOP LINE (gl52): the people\'s ME time a picture at half rate with %s (%s) %s ms, against <= 18.3: %s' % (nm,
          ' '.join('t%d %s' % (t, '-' if x is None else '%.2f' % x) for t, x in SL), '-' if not v else '%.2f' % (sum(v) / len(v)),
          'NO DATA' if not v else 'MET' if sum(v) / len(v) <= 18.3 else 'NOT MET (%.2f over)' % (sum(v) / len(v) - 18.3)))
SB = [(t, ppl52(t)) for t in sorted(P6) if t in HT and t >= 65 and M51T.get(t, 0) == 0]; b = [x for _, x in SB if x is not None]
print('   the people\'s ME time a picture at half rate, word 0 (%s): %s ms' % (' '.join('t%d' % t for t, _ in SB), '-' if not b else '%.2f' % (sum(b) / len(b))))
