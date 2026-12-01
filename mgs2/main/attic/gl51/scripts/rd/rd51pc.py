# rd51pc.py: read an MGS2 harness gl51 PSP run on the PC.   python -I rd51pc.py <LOGS\gl51 folder>
# gl51 = gl50 + (1) M51 (MGS2_M51_CYCLE, a hex digit a turn): bit 1 the picture's textures answered by their record (TEX0, CLAMP, TEXA)
# within a picture, with the texture cache's record of what it read; bit 2 the native groups' A+D packets decoded in line; bit 4 left
# out.  Both proven on the PC twin (game state and every frame's GE list equal).  M51 1 in t66 t71, 3 in t68 t73 t76 t79; (2) lever R
# moved to the dry half-rate turns t70-t74 (no R pairs in gl51; gl50 measured R).  The game's hashes, digests and content are gl50's.
# New section: M51 (the per-turn counters against the emulator's run, the pairs, the people's ME time a picture, the STOP LINE line:
# the people's ME time at half rate with every bit <= 18.3 ms a picture).
# rd50pc.py's notes:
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
# gl48 = gl47 (the same EBOOT and overlays, byte for byte) + a SPEED PROBE in its cfg (README.txt): from vb 29,500 (t55) every turn is
# K-N2BV + ALL (every cut on), and the game's own wait word 0x18db74 is set to 2 (HALF RATE: one game step a picture, none of the
# half-rate fixes) in t56, t58, t60, t62 and back to 0 (full rate) in t57, t59, t61, t63 (MGS2_POKE).  The run ends at vb 30,800.
# THE HASHES ARE COMPARED WITH gl45's REFERENCE (hashref_gl45, as gl45-gl47) ONLY TO vb 29,500, THE PROBE'S START; the later hash lines,
# the digests and the content (t67) are compared with gl48's own reference (the PC twin with gl48's keys; the emulator's run equals it).
# New section PROBE: per turn ms a PICTURE and ms a STEP (main CPU, ME, P = max), the logic / pipeline / rest split, the ME's walks,
# each half-rate turn against its two full-rate neighbours, and the draw pipeline's time on a shown and an unshown step (steps.csv).
# The old means and pairs (deck, rain wait, walk) leave the probe's turns out: they are gl47's sections for t0-t54.
# rd47pc.py's notes:
# gl47 = gl46 + ONE HARNESS-ONLY change (README.txt): the witness's boot self-test tries a list of the ME's views of video memory
# ('gl47 witness view' lines, one a view; the first view that reads the main CPU's pattern exactly is used) and starts the ME again
# when it stops on one of them (MGS2_WIT_RETRY).  The game, its turns, its OPT2 words and its hashref are gl45's / gl46's, so every
# check below is gl46's.  This reader is rd46pc.py with the gl47 lines in the GL46 WITNESS section and a VIEWS summary.
# gl46's notes:
# gl46 = gl45 + two HARNESS-ONLY changes (README.txt); the game, its turns, its OPT2 words and its hashref are gl45's, so every check below
# is gl45's.  (1) The Media Engine as a WITNESS of a stop (MGS2_WIT=1): a main-CPU thread ticks a shared word 4 times a second; the ME
# watches it, also through the main CPU's turns (a 1-ms poll in place of its HALT rest there); ticks stopped 2 s before the end screen ->
# the ME paints "MAIN CPU STOPPED" and its finding over the picture.  A boot self-test ('gl46 witness self-test') decides whether it may
# paint.  (2) The black box the cheaper way (MGS2_BBOX=2: the file kept open, one aligned 512-byte write a second).  This reader is
# rd45pc.py with a GL46 WITNESS AND BLACK BOX section (the self-test, the witness's report, the black box's write time).  Because the ME
# polls instead of resting in HALT through the main turns, the 'gl28 me rest' lines show few or no rests there: expected, not a fault.
# gl45's notes:
# rd45pc.py: read an MGS2 harness gl45 PSP run on the PC.   python -I rd45pc.py <LOGS\gl45 folder>
# gl45 = gl44 + three cuts of the main CPU's time, each in its own turns (README.txt): F (OPT2 bit 23: the runtime's short path for the
# scratchpad DMA), P (bits 24, 25: the game's people builder returns at once on a step that is not shown, in a native-people turn; a
# cheaper reuse check), S (bits 26, 27: StoreMatrixObjs and the sea's builder return at once on a step that is not shown).  New kinds:
# on the deck K-N2 + F, + P, + S, + ALL against K-N2; in the rain K-N2BV + F, + P, + S, + ALL against K-N2BV (gl44's best kind, the
# rain's base now); one K-N2B turn (t57) ties the run to gl44's.  This reader is rd44pc.py with the lever kinds in the table, the means
# and the pairs (each lever turn minus its two base neighbours), the cuts' counters by turn ('g45 turn' lines) and their check.
# The reuse check's timing probe is off in gl45 (MGS2_NGE_HPROBE=0): its columns show '-'.
# gl44's notes:
# rd44pc.py: read an MGS2 harness gl44 PSP run on the PC.
# gl44 = gl43 + V44 (OPT2 bit 22: line_sph's hidden prims as a stub, rain.c's hidden streak loops skipped; README.txt) in alternate
# turns of the rain, and option B on from t50 in every turn but the two anchors (t50 K-A, t56 K-N2).  New kinds: K-BV = K-B + V44,
# K-N2BV = K-N2B + V44, K7BV = K7B + V44, each read against its kind without V.  This reader is rd43pc.py with the V kinds in the table,
# the means and the pairs (K-BV minus K-B, K-N2BV minus K-N2B, K7BV minus K7B), the V44 turns' counters ('v44 turn' lines: prims
# stubbed, by G0, rain.c entries skipped, run in place, short tails, placed first) and the OPT2 word of each turn ('gl41 levers') in
# its SCHEDULE CHECK.  The black box (bbox.txt) has its own reader, rdbbox.py.  Files of the two starts before: *_prev1, *_prev2.
# gl43's notes:
# rd43pc.py: read an MGS2 harness gl43 PSP run on the PC.
# gl43 = gl42 + Ffm's rain option B in its own turns (K-B = K-A + B, K-N2B = K-N2 + B, K7B = K7 + B; README.txt): this reader is rd42pc.py
# with the B kinds in the table, the means and the pairs (K-B minus K-A, K-N2B minus K-N2, K7B minus K7), the B turns' counters
# ("b43 turn" lines: calls shadowed, calls run as translated because a poll was due or a guard held, calls with B off) and their check.
# gl42's notes: Standard library only, one file.  gl42 is the renderer checkpoint, a measurement build like gl39-gl41: from vb 24,000 each turn of 100
# vblanks has a KIND (README.txt has the table): K-A everything drawn, today's path; K-N1 the ship native (native step 1); K-N2 the ship
# and the people native (native step 2); K-N2R K-N2 with only chains 2-4 drawn (bound kind 9); K7 nothing drawn (the main CPU alone, the
# ME resting).  C2 on everywhere (DEVIATIONS.md B7); P1, P3, M5, F1 on; XP 3 (7 with the check in the digest turns t55, t73).
# Prints: the end and crash lines; the hash, digest and content fingerprints against the emulator run of the same package; HEAP; the
# carve after the opening (the growth); the turn table with a SCHEDULE CHECK; by stretch (deck, rain wait, walk) each kind's means and
# K-N1 / K-N2 / K-N2R minus K-A and K-A minus K7 with main, ME and P = max(main, ME); each lever turn against its K-A neighbours; the
# people by turn with the reuse content hash's time a step (MGS2_NGE_HPROBE); native step 1 by turn; the problem counters.
# main = the step minus the GE wait (the main CPU's own time a step, its waits for the ME included in the GE wait); ME = the ME's busy
# time a step (all but idle and GE waits); P = max(main, ME).  Every figure is ms a PSP step (a vblank) unless it says otherwise.
import sys, os, re, hashlib
A = sys.argv[1]
EH, NH = '9ec07ab5dd04', 66          # hash lines 'vb ee iop' of the emulator run (the whole run)
EH0, NH0 = '2bc5f0a051c6', 61       # gl50: the lines to vb 30,500 (SVB) of gl49's emulator run = hashref_gl49's (gl45's to 29,500)
EH1, NH1 = 'f293d1e5b065', 5       # gl50: the lines after vb 30,500 of gl50's emulator run (= gl50's twin reference)
SVB = 30500                       # gl50: the last vblank of gl49's schedule (gl50's turns differ after it)
HP = (56, 58, 60, 62)                        # gl49: gl48's probe's half-rate turns (its pairs)
DF, DH = (79,), (70, 71, 72, 73, 74)   # gl50: the dry turns at full / half rate
RT, RPAIRS = (70, 71, 72, 73, 74), []   # gl50: lever R's turns; each R turn's neighbours of the same rate and kind (gl51: R in t70-t74, no pairs)
REXP = [(24000, 0, [0, 0, 0, 0, 0, 0]), (24100, 0, [0, 0, 0, 0, 0, 0]), (24200, 0, [0, 0, 0, 0, 0, 0]), (24300, 0, [0, 0, 0, 0, 0, 0]), (24400, 0, [0, 0, 0, 0, 0, 0]), (24500, 0, [0, 0, 0, 0, 0, 0]), (24600, 0, [0, 0, 0, 0, 0, 0]), (24700, 0, [0, 0, 0, 0, 0, 0]), (24800, 0, [0, 0, 0, 0, 0, 0]), (24900, 0, [0, 0, 0, 0, 0, 0]), (25000, 0, [0, 0, 0, 0, 0, 0]), (25100, 0, [0, 0, 0, 0, 0, 0]), (25200, 0, [0, 0, 0, 0, 0, 0]), (25300, 0, [0, 0, 0, 0, 0, 0]), (25400, 0, [0, 0, 0, 0, 0, 0]), (25500, 0, [0, 0, 0, 0, 0, 0]), (25600, 0, [0, 0, 0, 0, 0, 0]), (25700, 0, [0, 0, 0, 0, 0, 0]), (25800, 0, [0, 0, 0, 0, 0, 0]), (26000, 0, [0, 0, 0, 0, 0, 0]), (26100, 0, [0, 0, 0, 0, 0, 0]), (26200, 0, [0, 0, 0, 0, 0, 0]), (26300, 0, [0, 0, 0, 0, 0, 0]), (26400, 0, [0, 0, 0, 0, 0, 0]), (26500, 0, [0, 0, 0, 0, 0, 0]), (26600, 0, [0, 0, 0, 0, 0, 0]), (26700, 0, [0, 0, 0, 0, 0, 0]), (26800, 0, [0, 0, 0, 0, 0, 0]), (26900, 0, [0, 0, 0, 0, 0, 0]), (27000, 0, [0, 0, 0, 0, 0, 0]), (27100, 0, [0, 0, 0, 0, 0, 0]), (27200, 0, [0, 0, 0, 0, 0, 0]), (27300, 0, [0, 0, 0, 0, 0, 0]), (27400, 0, [0, 0, 0, 0, 0, 0]), (27500, 0, [0, 0, 0, 0, 0, 0]), (27600, 0, [0, 0, 0, 0, 0, 0]), (27700, 0, [0, 0, 0, 0, 0, 0]), (27800, 0, [0, 0, 0, 0, 0, 0]), (28000, 0, [0, 0, 0, 0, 0, 0]), (28100, 0, [0, 0, 0, 0, 0, 0]), (28200, 0, [0, 0, 0, 0, 0, 0]), (28300, 0, [0, 0, 0, 0, 0, 0]), (28400, 0, [0, 0, 0, 0, 0, 0]), (28500, 0, [0, 0, 0, 0, 0, 0]), (28600, 0, [0, 0, 0, 0, 0, 0]), (28700, 0, [0, 0, 0, 0, 0, 0]), (28800, 0, [0, 0, 0, 0, 0, 0]), (29000, 0, [0, 0, 0, 0, 0, 0]), (29100, 0, [0, 0, 0, 0, 0, 0]), (29200, 0, [0, 0, 0, 0, 0, 0]), (29300, 0, [0, 0, 0, 0, 0, 0]), (29400, 0, [0, 0, 0, 0, 0, 0]), (29500, 0, [0, 0, 0, 0, 0, 0]), (29600, 0, [0, 0, 0, 0, 0, 0]), (29700, 0, [0, 0, 0, 0, 0, 0]), (29800, 0, [0, 0, 0, 0, 0, 0]), (29900, 0, [0, 0, 0, 0, 0, 0]), (30000, 0, [0, 0, 0, 0, 0, 0]), (30100, 0, [0, 0, 0, 0, 0, 0]), (30200, 0, [0, 0, 0, 0, 0, 0]), (30300, 0, [0, 0, 0, 0, 0, 0]), (30400, 0, [0, 0, 0, 0, 0, 0]), (30500, 0, [0, 0, 0, 0, 0, 0]), (30600, 0, [0, 0, 0, 0, 0, 0]), (30700, 0, [0, 0, 0, 0, 0, 0]), (30800, 0, [0, 0, 0, 0, 0, 0]), (30900, 0, [0, 0, 0, 0, 0, 0]), (31000, 1, [98, 20335, 19992, 637, 49, 0]), (31100, 1, [100, 20750, 20400, 650, 50, 0]), (31200, 1, [100, 20750, 20400, 650, 50, 0]), (31300, 1, [100, 20750, 20400, 650, 50, 0]), (31400, 1, [100, 20750, 20400, 650, 50, 0]), (31500, 0, [2, 415, 408, 13, 1, 0]), (31600, 0, [0, 0, 0, 0, 0, 0]), (31700, 0, [0, 0, 0, 0, 0, 0]), (31800, 0, [0, 0, 0, 0, 0, 0]), (31900, 0, [0, 0, 0, 0, 0, 0]), (32000, 0, [0, 0, 0, 0, 0, 0])]   # gl50: the emulator run's 'lever r' lines (vb a, R, runs, items, passed, STROW tags, runs with none passed, out of form)
M51T, MPAIRS = {66: 1, 68: 3, 71: 1, 73: 3, 76: 3, 79: 3}, [(66, [65, 67]), (68, [67, 69]), (71, [70, 72]), (73, [72, 74]), (76, [75, 77])]   # gl51: M51's word a turn (0 where not listed); each M51 turn's neighbours (M51 0, the same rate, dry and R)
MEXP = [(30600, 1, [38096, 32280, 5816, 5816, 0, 0, 0, 0, 0, 0, 0]), (30700, 0, [772, 655, 117, 117, 0, 0, 0, 0, 0, 0, 0]), (30800, 3, [37343, 31859, 5484, 5484, 0, 0, 0, 0, 0, 43855, 0]), (30900, 0, [767, 653, 114, 114, 0, 0, 0, 0, 0, 895, 0]), (31100, 1, [38924, 32454, 6470, 6470, 0, 0, 0, 0, 0, 0, 0]), (31200, 0, [796, 664, 132, 132, 0, 0, 0, 0, 0, 0, 0]), (31300, 3, [39612, 32899, 6713, 6713, 0, 0, 0, 0, 0, 48755, 0]), (31400, 0, [808, 671, 137, 137, 0, 0, 0, 0, 0, 995, 0]), (31600, 3, [39378, 32856, 6522, 6522, 0, 0, 0, 0, 0, 49730, 0]), (31900, 3, [41003, 34264, 6738, 6739, 0, 0, 0, 0, 0, 52214, 0])]   # gl51: the emulator run's 'm51' lines (vb a, word, look-ups, answered, recorded, not in the table, stale x5, A+D in line, generic)
R50 = 0x40000000                    # gl50: lever R's bit in the OPT2 word
DRYEXP = ([(31001, [2150, 100, 100, 50]), (31101, [2150, 100, 100, 50]), (31201, [2150, 100, 100, 50]), (31301, [2150, 100, 100, 50]), (31401, [2150, 100, 100, 50])], 'dry49: sea builder calls 11032, returned at entry 698; near sheet blocks left out 300; name misses 0; acts skipped: wave.c 349 fade_lgt.c 6980 ropemain.c 698 ropemain2.c 698 chim_smo.c 349 bonbori_yw.c 349 bonbori_red.c 1047 thund_flash.c 349 c_light.c 1396 body_sph.c 349 ft_splsh.c 349 rain_cm.c 349 rain_gas_pers.c 349 ripple.c 349 d_splash_camera.c 349 d_splash_motion.c 349 d_splash_parts_slow.c 396 wave2.c 349')   # gl49: the emulator run's 'dry49 turn' lines (vb a, acts skipped, sea builder calls, returned, sheets) and its 'dry49:' end line
PVB = 29500                       # gl48: the probe's start (its hash line is the state before the probe's first step)
HT, POKES = (56, 58, 60, 62, 65, 66, 67, 68, 69, 70, 71, 72, 73, 74), [(29600, 2), (29700, 0), (29800, 2), (29900, 0), (30000, 2), (30100, 0), (30200, 2), (30300, 0), (30500, 2), (31500, 0)]       # gl50: every half-rate turn (gl48's probe, t65-t74); the pokes (vb, word) of the wait word 0x18db74
ED, EDZ, ND = '800cffb5444b', '9acff06f5f0d', 100   # digest lines 'vb list frame' / with the dz text
EC, NC = '99c0907c9290', 100          # content lines 'vb content'
SCHED = [(0, 24000, 'A', 0, 0, 1, 3, 'deck, change of scene', 'deck'), (1, 24100, '2', 2, 0, 1, 3, 'first deck scene', 'deck'), (2, 24200, 'A', 0, 0, 1, 3, 'first deck scene', 'deck'), (3, 24300, '2', 2, 0, 1, 3, 'first deck scene', 'deck'), (4, 24400, 'a', 2, 0, 1, 3, 'first deck scene', 'deck'), (5, 24500, '2', 2, 0, 1, 3, 'first deck scene', 'deck'), (6, 24600, 'f', 2, 0, 1, 3, 'first deck scene', 'deck'), (7, 24700, '2', 2, 0, 1, 3, 'first deck scene', 'deck'), (8, 24800, 'p', 2, 0, 1, 3, 'first deck scene', 'deck'), (9, 24900, '2', 2, 0, 1, 3, 'first deck scene', 'deck'), (10, 25000, '2', 2, 0, 1, 3, 'deck, change of scene', 'deck'), (11, 25100, 's', 2, 0, 1, 3, 'deck (first play)', 'deck'), (12, 25200, '2', 2, 0, 1, 3, 'deck (first play)', 'deck'), (13, 25300, 'a', 2, 0, 1, 3, 'deck (first play)', 'deck'), (14, 25400, '2', 2, 0, 1, 3, 'deck (first play)', 'deck'), (15, 25500, 'f', 2, 0, 1, 3, 'deck (first play)', 'deck'), (16, 25600, '2', 2, 0, 1, 3, 'deck (first play)', 'deck'), (17, 25700, 'p', 2, 0, 1, 3, 'deck (first play)', 'deck'), (18, 25800, '2', 2, 0, 1, 3, 'deck (first play)', 'deck'), (19, 25900, '7', 0, 7, 1, 3, 'deck (first play)', 'deck'), (20, 26000, '2', 2, 0, 1, 3, 'deck, change of scene', 'deck'), (21, 26100, 'f', 2, 0, 1, 3, 'deck, change of scene', 'deck'), (22, 26200, '2', 2, 0, 1, 3, 'steady deck', 'deck'), (23, 26300, 'a', 2, 0, 1, 3, 'steady deck', 'deck'), (24, 26400, '2', 2, 0, 1, 3, 'steady deck', 'deck'), (25, 26500, 's', 2, 0, 1, 3, 'steady deck', 'deck'), (26, 26600, '2', 2, 0, 1, 3, 'steady deck', 'deck'), (27, 26700, 'p', 2, 0, 1, 3, 'steady deck', 'deck'), (28, 26800, '2', 2, 0, 1, 3, 'steady deck', 'deck'), (29, 26900, 'a', 2, 0, 1, 3, 'steady deck', 'deck'), (30, 27000, '2', 2, 0, 1, 3, 'steady deck', 'deck'), (31, 27100, 'f', 2, 0, 1, 3, 'steady deck', 'deck'), (32, 27200, '2', 2, 0, 1, 3, 'steady deck', 'deck'), (33, 27300, 's', 2, 0, 1, 3, 'steady deck', 'deck'), (34, 27400, '2', 2, 0, 1, 3, 'steady deck', 'deck'), (35, 27500, 'a', 2, 0, 1, 3, 'steady deck', 'deck'), (36, 27600, '2', 2, 0, 1, 3, 'steady deck', 'deck'), (37, 27700, 'p', 2, 0, 1, 3, 'steady deck', 'deck'), (38, 27800, '2', 2, 0, 1, 3, 'steady deck', 'deck'), (39, 27900, '7', 0, 7, 1, 3, 'steady deck', 'deck'), (40, 28000, '2', 2, 0, 1, 3, 'steady deck', 'deck'), (41, 28100, 'a', 2, 0, 1, 3, 'steady deck', 'deck'), (42, 28200, '2', 2, 0, 1, 3, 'steady deck', 'deck'), (43, 28300, 'f', 2, 0, 1, 3, 'steady deck', 'deck'), (44, 28400, '2', 2, 0, 1, 3, 'steady deck', 'deck'), (45, 28500, 's', 2, 0, 1, 3, 'steady deck', 'deck'), (46, 28600, '2', 2, 0, 1, 3, 'steady deck', 'deck'), (47, 28700, 'p', 2, 0, 1, 3, 'change of scene', 'deck'), (48, 28800, '2', 2, 0, 1, 3, 'change of scene', 'deck'), (49, 28900, '7', 0, 7, 1, 3, 'change of scene', 'deck'), (50, 29000, 'c', 2, 4, 1, 3, 'rain begins', 'rain wait'), (51, 29100, 'F', 2, 4, 1, 3, 'rain wait, first turns', 'rain wait'), (52, 29200, 'c', 2, 4, 1, 3, 'rain wait, first turns', 'rain wait'), (53, 29300, 'L', 2, 4, 1, 3, 'rain wait, first turns', 'rain wait'), (54, 29400, 'c', 2, 4, 1, 3, 'rain wait, first turns', 'rain wait'), (55, 29500, 'L', 2, 4, 1, 3, 'F full rate, rain wait', 'probe'), (56, 29600, 'L', 2, 4, 1, 3, 'H half rate, rain wait', 'probe'), (57, 29700, 'L', 2, 4, 1, 3, 'F full rate, rain wait', 'probe'), (58, 29800, 'L', 2, 4, 1, 3, 'H half rate, rain wait', 'probe'), (59, 29900, 'L', 2, 4, 1, 3, 'F full rate, rain wait', 'probe'), (60, 30000, 'L', 2, 4, 1, 3, 'H half rate, rain wait', 'probe'), (61, 30100, 'L', 2, 4, 1, 3, 'F full rate, rain wait', 'probe'), (62, 30200, 'L', 2, 4, 1, 3, 'H half rate, rain wait', 'probe'), (63, 30300, 'L', 2, 4, 1, 3, 'F full rate, rain wait', 'probe'), (64, 30400, 'L', 2, 4, 1, 3, 'F full rate, rain wait', 'probe'), (65, 30500, 'L', 2, 4, 1, 3, 'H half rate, rain wait (Snake standing)', 'probe'), (66, 30600, 'L', 2, 4, 1, 3, 'H half rate M51 1, rain wait (Snake standing)', 'probe'), (67, 30700, 'L', 2, 4, 1, 3, 'H half rate, rain wait (Snake standing)', 'probe'), (68, 30800, 'L', 2, 4, 1, 3, 'H half rate M51 3, rain wait (Snake standing)', 'probe'), (69, 30900, 'L', 2, 4, 1, 3, 'H half rate, rain wait (Snake standing)', 'probe'), (70, 31000, 'L', 2, 4, 1, 3, 'DH half rate R, rain wait (Snake standing)', 'probe'), (71, 31100, 'L', 2, 4, 1, 3, 'DH half rate R M51 1, rain wait (Snake standing)', 'probe'), (72, 31200, 'L', 2, 4, 1, 3, 'DH half rate R, rain wait (Snake standing)', 'probe'), (73, 31300, 'L', 2, 4, 1, 3, 'DH half rate R M51 3, rain wait (Snake standing)', 'probe'), (74, 31400, 'L', 2, 4, 1, 3, 'DH half rate R, rain wait (Snake standing)', 'probe'), (75, 31500, 'L', 2, 4, 1, 3, 'F full rate, rain wait (Snake standing)', 'probe'), (76, 31600, 'L', 2, 4, 1, 3, 'F full rate M51 3, rain wait (Snake standing)', 'probe'), (77, 31700, 'L', 2, 4, 1, 3, 'F full rate, rain wait (Snake standing)', 'probe'), (78, 31800, 'L', 2, 4, 0, 7, 'F full rate, the walk (pad from 31,801)', 'probe'), (79, 31900, 'L', 2, 4, 0, 7, 'DF full rate M51 3, the walk (pad from 31,801)', 'probe')]   # (turn, vb, kind, NGE digit, bound kind, digest off, XP, scene, stretch); gl48: the probe's turns have the stretch 'probe'
EXPNOP = [24400, 25100, 25200, 25300, 25400, 25500, 25600, 25700, 25800, 26000, 28800]   # K-N2 / K-N2R turns with no people records in the emulator run of this package (no people in the scene)
KN = {'A': 'K-A all drawn', 'N': 'K-N1 ship native', '2': 'K-N2 ship+people', 'R': 'K-N2R bound 9', '7': 'K7 nothing drawn',
      'B': 'K-B K-A + B', 'C': 'K-N2B K-N2 + B', 'D': 'K7B K7 + B', 'b': 'K-BV K-B + V44', 'c': 'K-N2BV K-N2B + V44', 'd': 'K7BV K7B + V44',
      'f': 'K-N2 + F', 'p': 'K-N2 + P', 's': 'K-N2 + S', 'a': 'K-N2 + ALL', 'F': 'K-N2BV + F', 'P': 'K-N2BV + P', 'S': 'K-N2BV + S', 'L': 'K-N2BV + ALL'}
ROOT = {'f': '2', 'p': '2', 's': '2', 'a': '2', 'F': 'c', 'P': 'c', 'S': 'c', 'L': 'c'}   # gl45: a lever kind's base kind
LBITS = {'f': 0x00800000, 'p': 0x03000000, 's': 0x0c000000, 'a': 0x0f800000, 'F': 0x00800000, 'P': 0x03000000, 'S': 0x0c000000, 'L': 0x0f800000}
def rt(k): return ROOT.get(k, k)
def NAT(k): return k != '' and rt(k) in 'N2RCc'       # the ship native
def PPL(k): return k != '' and rt(k) in '2RCc'        # the people native
def ISB(k): return rt(k) in 'BCDbcd'
def ISV(k): return rt(k) in 'bcd'
BK = {'A': 0, 'N': 0, '2': 0, 'R': 9, '7': 7, 'B': 4, 'C': 4, 'D': 7, 'b': 4, 'c': 4, 'd': 7}
BK.update({k: BK[r] for k, r in ROOT.items()})
BASE = {'B': 'A', 'C': '2', 'D': '7', 'b': 'B', 'c': 'C', 'd': 'D'}   # gl44: a V kind against its B kind; gl43: the kind each B kind is read against
BASE.update(ROOT)                                                     # gl45: a lever kind against its base kind
LEVK = 'fpsaFPSL'
def OPT2W(k): return '%08x' % ((0xe07ff9ff if ISV(k) else 0xe03ff9ff if ISB(k) else 0xe01ff9ff) | LBITS.get(k, 0))   # gl45's words (bit 21 B, 22 V44, 23-27 the cuts)
G45 = ('F stores', 'transfers', 'to the general path', 'P builder returned', 'run there', 'S StoreMatrixObjs returns', 'sea returns')
V44 = ('stubbed', 'by G0', 'skipped', 'in place and run', 'short tails', 'placed first')
B43 = ('floor spawn', 'floor update', 'fall update', 'fall dead')
def rd(d, f):
    p = os.path.join(d, f)
    return open(p, encoding='latin-1').read().splitlines() if os.path.exists(p) else []
def md(x): return hashlib.md5('\n'.join(x).encode()).hexdigest()[:12]
def num(pat, s, d=None):
    m = re.search(pat, s); return float(m.group(1)) if m else d
la = rd(A, 'log.txt')
print('== END:', repr(la[-1]) if la else 'NO LOG', '| lines', len(la))
for s in la[-14:]:
    if s.startswith(('memory at the end', 'disc pack', 'stack', 'memory (gl41)')): print('  ', s[:400])
for s in la:
    if s.startswith(('bound: ', 'gl40 XP totals', 'F1 totals', 'bound totals', 'natcull: totals', 'nge totals', 'nge converter', 'nge: ', 'nge people totals', 'np6: ', 'xc nge6')): print('  ', s[:900])
print('== CRASH:'); [print('  ', s[:200]) for s in rd(A, 'crash.txt')[:12]]
CX = [(int(m.group(1)), int(m.group(2))) for m in (re.match(r'crash catcher 3b: the record above reached this file (\d+) s after power-on \(vb (-?\d+)\)', s) for s in rd(A, 'crash.txt')) if m]
ETS = [int(m.group(1)) for m in (re.match(r'gl49 end test \(MGS2_ENDTEST 1\): started (\d+) s after power-on', s) for s in rd(A, 'endtest.txt')) if m]
cx_t = [c for c in CX if ETS and c[0] >= ETS[0]]; cx_r = [c for c in CX if not (ETS and c[0] >= ETS[0])]
print('   gl49: records in crash.txt %d: the END TEST\'s (planned, saved after its start%s) %d; OTHERS (a real exception in the run: look at them) %d%s' % (
      len(CX), ' at %d s' % ETS[0] if ETS else ': no start line', len(cx_t), len(cx_r), (' at ' + ', '.join('%d s (vb %d)' % c for c in cx_r)) if cx_r else ''))
H, D, C = [], [], []
for s in la:
    m = re.match(r'hash: vb (\d+) ee ([0-9a-f]+) iop ([0-9a-f]+)', s)
    if m: H.append('%s %s %s' % m.groups()); continue
    m = re.match(r'picture: vb (\d+) buffer \d+ list ([0-9a-f]+) frame ([0-9a-f]+):.*?; dz (.*)$', s)
    if m: D.append(('%s %s %s' % m.groups()[:3], m.group(4).strip())); continue
    m = re.match(r'picture: vb (\d+) content ([0-9a-f]+)$', s)
    if m: C.append('%s %s' % m.groups())
H0 = [h for h in H if int(h.split()[0]) <= SVB]; H1 = [h for h in H if int(h.split()[0]) > SVB]
print('== HASHES TO vb %d, gl49\'s schedule (the game\'s state against gl49\'s emulator run = hashref_gl49: gl45\'s to 29,500, gl48\'s probe to 30,500; '
      'THE COMPARISON WITH gl49 STOPS HERE): %d lines, %s (expected %d, %s): %s' % (SVB, len(H0), md(H0), NH0, EH0, 'EQUAL' if md(H0) == EH0 and len(H0) == NH0 else 'DIFFERENT'))
print('== HASHES AFTER vb %d: lever R\'s turns, the dry turns, the walk (against gl50\'s own reference: the PC twin with these keys and pad, the emulator equal): %d lines, %s (expected %d, %s): %s' % (
      SVB, len(H1), md(H1), NH1, EH1, 'EQUAL' if md(H1) == EH1 and len(H1) == NH1 else 'DIFFERENT'))
print('   the whole run: %d lines, %s (expected %d, %s): %s' % (len(H), md(H), NH, EH, 'EQUAL' if md(H) == EH and len(H) == NH else 'DIFFERENT'))
if md(H) != EH: [print('  H', h) for h in H]
for s in la:
    if s.startswith('split:'): print('  ', s[:200])
dd, ddz = md([a for a, _ in D]), md([a + ' ' + z for a, z in D])
print('== DIGESTS (the pictures\' lists in the digest-on turns t78 plain and t79 DRY, K-N2BV + ALL at full rate on the walk, R off, against gl50\'s own reference): %d lines, %s / with dz %s (expected %d, %s / %s): %s' % (len(D), dd, ddz, ND, ED, EDZ,
      'EQUAL' if (dd, ddz) == (ED, EDZ) else 'DIFFERENT'))
print('== CONTENT (the pictures\' content of t78 and t79, a native batch hashed as today\'s; gl50\'s twin\'s lines): %d lines, %s (expected %d, %s): %s' % (len(C), md(C), NC, EC,
      'EQUAL' if (md(C), len(C)) == (EC, NC) else 'DIFFERENT'))
print('== HEAP (the gate on the emulator: >= 32 KB at the worst moment, 0 textures refused for want of memory):')
for s in la:
    if s.startswith(('memory (gl41)', 'picture heap (gl41)', 'me picture loop (gl41)', 'free memory:', 'memory at the start', 'picture: native step 1 ')) or 'textures refused for want of memory' in s or 'malloc can still' in s or 'headroom' in s:
        print('  ', s[:700])
print('== THE CARVE AFTER THE OPENING (step 2: each region 256 KB until vb 24,000, then 384 KB with the people\'s block; the people from vb 24,100):')
GROWN = None
for s in la:
    if s.startswith('picture: step 2') or s.startswith('nge: step 2'):
        print('  ', s[:400]); m = re.match(r'picture: step 2: vb (\d+): grown', s)
        if m: GROWN = int(m.group(1))
print('   grown at vb %s (%s)' % (GROWN, 'NOT GROWN' if GROWN is None else 'in time: the people start at vb 24,100' if GROWN < 24100 else 'LATE: after the people\'s start'))
T = {}; LV = []
def tk(a): return T.setdefault(a, {})
last_nge = None
for s in la:
    m = re.match(r'window vb (\d+): (\d+) steps, mean ([\d.]+) ms \(logic ([\d.]+), draw pipeline ([\d.]+), IOP\+sound ([\d.]+), GS walk ([\d.]+), translator ([\d.]+), picture ([\d.]+), GE wait ([\d.]+)\), max ([\d.]+)', s)
    if m:
        g = [float(x) for x in m.groups()[2:]]
        if int(m.group(2)) == 100: tk(int(m.group(1)) - 100).update(mean=g[0], logic=g[1], pipe=g[2], iop=g[3], gsw=g[4], xl=g[5], pic=g[6], gew=g[7], mx=g[8], main=g[0] - g[7])
        continue
    m = re.match(r'me turn vb (\d+)-(\d+) \(([\d.]+) ms\): the ME.s own time \(ms\): records ([\d.]+), thinning ([\d.]+), fills ([\d.]+), walks ([\d.]+), hooks ([\d.]+) '
                 r'\(frame ends and lists ([\d.]+), GE waits ([\d.]+), the rest ([\d.]+)\), hand-over ([\d.]+), idle ([\d.]+), all ([\d.]+)', s)
    if m:
        g = [float(x) for x in m.groups()[2:]]; a = int(m.group(1)); n = max(1, int(m.group(2)) - a)
        tk(a).update(me_ms=g[0], me_rec=g[1] / n, me_walks=g[4] / n, me_lists=g[6] / n, me_gew=g[7] / n, me_idle=g[10] / n, me_busy=(g[11] - g[10] - g[7]) / n,
                     wfill=num(r'the main CPU waited \(ms\): copies as they ended [\d.]+, fills ([\d.]+)', s, 0) / n); continue
    m = re.match(r'(me|main) turn vb (\d+)-(\d+) gl38 bound: turn (-?\d+) kind (\d) \(mask (\d+)\), F1 (\d)', s)
    if m:
        g = m.groups(); a = int(g[1]); tk(a).update(who=g[0], full=int(g[2]) - a == 100, turn=int(g[3]), kind=int(g[4]), f1=int(g[6])); continue
    m = re.match(r'(me|main) turn vb (\d+)-(\d+) gl39 probe: turn (-?\d+) kind (\d) digest (on|off)', s)
    if m: tk(int(m.group(2))).update(pwho=m.group(1), pdig=m.group(6)); continue
    m = re.match(r'(me|main) turn vb (\d+)-(\d+) gl40 plan: turn (-?\d+) XP (\d+) M5 walks (\d+); plans (\d+), us total (\d+) .*?XP check: plans (\d+), differing (\d+)', s)
    if m:
        g = m.groups(); a = int(g[1]); n = max(1, int(g[2]) - a)
        tk(a).update(xp=int(g[4]), m5w=int(g[5]) / n, plans=int(g[6]) / n, pl_ms=int(g[7]) / 1000.0 / n, chk=int(g[8]), dif=int(g[9])); continue
    m = re.match(r'nat turn vb (\d+)-(\d+) (me|main) turn arm (\d+)(.*)', s)
    if m:
        r = m.group(5); a = int(m.group(1))
        prob = {k: num(p, r, 0) for k, p in (('builder', r'builder run instead \(dropped records\) (\d+)'), ('noarr', r'recorded with no array (\d+)'),
                ('early', r'early fills for an array.s reuse (\d+)'), ('drop', r'fed word by word \d+, dropped (\d+)'), ('partly', r'partly \(dropped\) (\d+)'))}
        tk(a).update(groups=num(r'calls recorded \d+, groups (\d+)', r), left=num(r'groups left untaken (\d+)', r, 0), prob={k: v for k, v in prob.items() if v}); continue
    m = re.match(r'np6 turn vb (\d+)-(\d+) (me|main) turn arm (\d+): calls recorded (\d+), groups (\d+) \(most in a picture (\d+)\), pictures (\d+)(.*)', s)
    if m:
        g = m.groups(); a = int(g[0]); r = g[8]
        p6 = {k: num(p, r, 0) for k, p in (('full', r'array full (\d+)'), ('order', r'key order (\d+)'), ('end', r'near the buffer.s end (\d+)'), ('other', r'other (\d+) \('),
              ('noarr', r'recorded with no array (\d+)'), ('left', r'groups left untaken (\d+)'), ('dropped', r'fed word by word \d+, dropped (\d+)'))}
        tk(a).update(p6arm=int(g[3]), p6calls=int(g[4]), p6grp=int(g[5]), p6pics=int(g[7]), p6core=num(r'groups to the core (\d+)', r), p6late=num(r'drawn at a walk.s end (\d+)', r, 0),
                     p6bld=num(r'calls in arm 3 that ran the builder (\d+)', r, 0), p6glate=num(r'\(the growth late (\d+)\)', r, 0), p6prob={k: v for k, v in p6.items() if v}); continue
    m = re.match(r'nat f1 vb (\d+)-\d+ \w+ turn arm \d+ F1 (\d) \([^)]*\): runs planned (\d+) \(groups (\d+), of them not written (\d+), without the fast form (\d+)\), runs not planned (\d+) '
                 r'\(state (\d+), a group without an MSCAL (\d+)\), planned runs with a problem (\d+); check mode: groups compared (\d+), DIFFERING (\d+)', s)
    if m:
        g = [int(x) for x in m.groups()]; tk(g[0]).update(f1prob=g[9], f1diff=g[11]); continue
    m = re.match(r'nge turn vb (\d+)-(\d+):(.*?); arena used (\d+) KB, most (\d+) KB, of (\d+) KB', s)
    if m:
        a = int(m.group(1)); c = {}; last_nge = a
        for q in m.group(3).split(';'):
            q = q.strip(); w = q.rsplit(' ', 1)
            if len(w) == 2 and w[1].isdigit(): c[w[0]] = int(w[1])
        tk(a).update(nge=c, nge_most=int(m.group(5)), nge_cap=int(m.group(6))); continue
    m = re.match(r'nge people turn:(.*)', s)
    if m and last_nge is not None:
        c = {}
        for q in m.group(1).split(';'):
            q = q.strip(); w = q.rsplit(' ', 1)
            if len(w) == 2 and w[1].lstrip('-').isdigit(): c[w[0]] = int(w[1])
        tk(last_nge).update(ppl=c); continue
    m = re.match(r'b43 turn vb (\d+)-(\d+): B (on|off); shadowed / a poll due / a guard / B off: (.*)$', s)
    if m:
        a = int(m.group(1)); a -= a % 100; c = {}
        for q in m.group(4).split(','):
            w = q.split()
            if len(w) >= 6: c[' '.join(w[:-4])] = [int(v) for v in w[-4:]]
        tk(a).update(b43on=m.group(3) == 'on', b43=c); continue
    m = re.match(r'v44 turn vb (\d+)-(\d+): V44 (on|off); line_sph stubbed (\d+), by G0 (\d+); rain.c entries skipped (\d+), in place and run (\d+); short tails (\d+), placed first (\d+)', s)
    if m:
        a = int(m.group(1)); a -= a % 100; tk(a).update(v44on=m.group(3) == 'on', v44=[int(v) for v in m.groups()[3:]]); continue
    m = re.match(r'g45 turn vb (\d+)-(\d+): F (on|off), PA (on|off), PB (on|off), S sm (on|off) sea (on|off); F stores (\d+), transfers (\d+), given to the general path (\d+); '
                 r'P builder calls returned on reduced calls (\d+), run there (\d+); S returns: StoreMatrixObjs (\d+), sea (\d+)', s)
    if m:
        a = int(m.group(1)); a -= a % 100; tk(a).update(g45on=tuple(v == 'on' for v in m.groups()[2:7]), g45=[int(v) for v in m.groups()[7:]]); continue
    m = re.match(r'gl41 levers vb (\d+): opt2 ([0-9a-f]+)', s)
    if m: LV.append((int(m.group(1)), m.group(2))); continue
def f(x, w='%.2f'): return '-' if x is None else (w % x if isinstance(x, float) else str(x))
def av(rows, k):
    v = [r[k] for r in rows if r.get(k) is not None]; return sum(v) / len(v) if v else None
for x in T.values():
    if x.get('main') is not None and x.get('me_busy') is not None: x['P'] = max(x['main'], x['me_busy'])
    elif x.get('main') is not None and x.get('kind') == 7: x['P'] = x['main']
    p = x.get('ppl') or {}
    if p.get('reuse hash checks') is not None:
        x['h_n'] = p['reuse hash checks'] / 100.0; x['h_ms'] = p.get('reuse hash us', 0) / 1000.0 / 100.0; x['h_kb'] = p.get('stream bytes hashed at use', 0) / 1024.0 / 100.0
print('== MAIN-DRAWING STEPS before vb 24,000 (every other 100 vblanks the main CPU makes the picture itself: "main"; in the others the ME does: "me").  C2 is on here too (gl41: off)')
pre = [vb for vb in sorted(T) if vb < 24000 and T[vb].get('mean') is not None]
for lo, hi, nm in ((15700, 16100, 'tanker bow (15,700-16,100)'), (20000, 24000, '20,000-24,000'), (0, 24000, 'all windows before 24,000')):
    for w in ('main', 'me'):
        rs = [T[vb] for vb in pre if lo <= vb < hi and (T[vb].get('who') or T[vb].get('pwho') or ('main' if (vb // 100) & 1 else 'me')) == w]
        if rs: print('  mean of %-28s %-4s n %3d | step %s logic %s pipe %s gsw %s xl %s pic %s gew %s' % ((nm, w, len(rs)) + tuple(f(av(rs, c)) for c in ('mean', 'logic', 'pipe', 'gsw', 'xl', 'pic', 'gew'))))
S = {vb: (t, k, ng, bk, d, xp, sc, st) for (t, vb, k, ng, bk, d, xp, sc, st) in SCHED}
LVD = dict(LV)   # 'gl41 levers vb N': the word in force in the turn that ends at N
def dg(vb): return 'none' if vb + 99 < 29490 else 'off' if S[vb][4] else 'on'
def ngn(x, k): return (x.get('nge') or {}).get(k)
def pp(x, k): return (x.get('ppl') or {}).get(k)
print('== TURNS  vb | t scene | kind XP dig | who | step main ME P | logic pipe gew | people: arm, pictures, groups native/all, cooked, no room, hash checks a step, hash ms a step | ship: calls native/all, no room')
bad = []; nop = []
for vb in sorted(S):
    t, k, ng, bk, d, xp, sc, st = S[vb]; x = T.get(vb, {}); nxt = S.get(vb + 100, (0, ''))[1]
    if x.get('kind') is not None and (x['kind'] != BK[k] or x.get('f1') != 1): bad.append((vb, 'kind/F1'))
    if x.get('pdig') is not None and (x['pdig'] == 'off') != bool(d): bad.append((vb, 'digest'))
    if x.get('xp') is not None and x['xp'] != xp: bad.append((vb, 'XP'))
    cn, ca = ngn(x, 'calls native'), ngn(x, 'calls')
    if NAT(k) and cn == 0 and (ca or 0) > 0: bad.append((vb, 'a native turn without a native ship call'))
    if not NAT(k) and cn and not (ngn(x, 'pictures') == 1 and NAT(nxt)): bad.append((vb, 'native ship calls in a turn of today\'s path'))
    b4 = x.get('b43')
    if b4 is not None:
        sh = sum(v[0] for v in b4.values()); off = sum(v[3] for v in b4.values())
        if ISB(k) and (not x.get('b43on') or sh == 0 or off): bad.append((vb, 'a B turn without B (or with calls with B off)'))
        if not ISB(k) and (x.get('b43on') or sh): bad.append((vb, 'B on in a turn without B'))
    elif ISB(k) and vb + 100 in S and T.get(vb, {}).get('mean') is not None: bad.append((vb, 'a B turn with no b43 line'))   # (the last turn's line would come at the next turn)
    pr = pp(x, 'people groups referenced')
    if PPL(k) and vb >= 24100 and x.get('p6pics') == 0: (nop if vb in EXPNOP else bad).append((vb, 'K-N2 / K-N2R without people records'))
    if PPL(k) and vb >= 24100 and pr == 0: bad.append((vb, 'K-N2 / K-N2R without a native people group'))
    if not PPL(k) and x.get('p6pics') and not (x['p6pics'] == 1 and PPL(nxt)): bad.append((vb, 'people records in a turn of today\'s path'))
    if x.get('m5w') is not None and x['m5w'] == 0 and rt(k) not in '7Dd': bad.append((vb, 'M5 no walks'))
    v4 = x.get('v44')
    if v4 is not None:
        if ISV(k) and (not x.get('v44on') or v4[0] == 0 or v4[1] or v4[2] == 0 or v4[3]): bad.append((vb, 'a V turn without V44 (prims stubbed, rain.c skipped)'))
        if not ISV(k) and (x.get('v44on') or v4[0] or v4[2]): bad.append((vb, 'V44 on in a turn without V'))
        if v4[4]: bad.append((vb, 'V44 short tails %d' % v4[4]))
    elif ISV(k) and vb + 100 in S and T.get(vb, {}).get('mean') is not None: bad.append((vb, 'a V turn with no v44 line'))
    g4 = x.get('g45'); lb = LBITS.get(k, 0)
    if g4 is not None:
        want = tuple(bool(lb & b_) for b_ in (0x00800000, 0x01000000, 0x02000000, 0x04000000, 0x08000000))
        if x.get('g45on') != want: bad.append((vb, 'the cuts\' switches %s, the table\'s %s' % (x.get('g45on'), want)))
        if lb & 0x00800000 and not (g4[0] > 0 and g4[1] > 0): bad.append((vb, 'an F turn without F stores or transfers'))
        if not lb & 0x00800000 and (g4[0] or g4[1] or g4[2]): bad.append((vb, 'F counters in a turn without F'))
        if lb & 0x01000000 and st != 'deck' and t not in HT and g4[3] == 0: bad.append((vb, 'a P turn of the rain without a builder return'))
        if t in HT and (g4[3] or g4[5] or g4[6]): bad.append((vb, 'a half-rate turn with returns on steps not shown (P %d, S %d %d): the wait word did not hold' % (g4[3], g4[5], g4[6])))
        if not lb & 0x01000000 and (g4[3] or g4[4]): bad.append((vb, 'P counters in a turn without P'))
        if lb & 0x04000000 and st != 'deck' and t not in HT and g4[5] == 0: bad.append((vb, 'an S turn of the rain without a StoreMatrixObjs return'))
        if not lb & 0x04000000 and (g4[5] or g4[6]): bad.append((vb, 'S counters in a turn without S'))
    elif lb and vb + 100 in S and T.get(vb, {}).get('mean') is not None: bad.append((vb, 'a lever turn with no g45 line'))   # (gl48: the run ends at 30,800: t67's lines would come at t68)
    w = LVD.get(vb + 100)
    w50 = '%08x' % ((int(OPT2W(k), 16) & ~R50) | (R50 if t in RT else 0))   # gl50: bit 30 = lever R, set in its turns only
    if w is not None and w != w50: bad.append((vb, 'OPT2 word %s, the table\'s %s' % (w, w50)))
    print('%d | t%-2d %-22s | %-17s XP%d %-4s | %-4s | %s %s %s %s | %s %s %s | %s, %s, %s/%s, %s, %s, %s, %s | %s/%s, %s' % (vb, t, sc[:22], KN[k], xp, dg(vb), x.get('who', '?'),
          f(x.get('mean')), f(x.get('main')), f(x.get('me_busy')), f(x.get('P')), f(x.get('logic')), f(x.get('pipe')), f(x.get('gew')),
          f(x.get('p6arm')), f(x.get('p6pics')), f(pr), f(pp(x, 'people groups')), f(pp(x, 'people meshes cooked')), f(pp(x, 'people meshes not cooked: no room')),
          f(x.get('h_n'), '%.1f'), f(x.get('h_ms'), '%.3f'), f(cn), f(ca), f(ngn(x, 'no room'))))
print('== SCHEDULE CHECK: turns whose logged kind, F1, digest, XP, M5 or native calls are not the schedule\'s (a turn line counts the next turn\'s first picture: one picture early is accepted): %s' % (bad or 'none'))
print('   as the emulator\'s run of this package (no people in the scene, so no people records; not a fault): %s' % ([v for v, _ in nop] or 'none'))
COLS = ['mean', 'main', 'me_busy', 'P', 'logic', 'pipe', 'gew', 'me_walks', 'me_lists', 'h_ms']
HDR = 'step main ME P | logic pipe gew | ME walks lists | hash'
def rows(stretch, k, d=None):
    return [T[vb] for vb in sorted(S) if S[vb][7] == stretch and S[vb][1] == k and T.get(vb, {}).get('mean') is not None and (d is None or dg(vb) == d)]
def line(tag, rs):
    a = [av(rs, c) for c in COLS]
    print('  %-46s n %2d | ' % (tag, len(rs)) + ' '.join(f(v) for v in a[:4]) + ' | ' + ' '.join(f(v) for v in a[4:7]) + ' | ' + ' '.join(f(v) for v in a[7:9]) + ' | ' + f(a[9], '%.3f'))
def delta(tag, rs, ref, note=''):
    if not rs or not ref: return
    a = [av(rs, c) for c in COLS]; b = [av(ref, c) for c in COLS]
    d = ['-' if x is None or y is None else '%+.2f' % (x - y) for x, y in zip(a, b)]
    print('  %-46s n %d - %d | %s | %s | %s | %s  %s' % (tag, len(rs), len(ref), ' '.join(d[:4]), ' '.join(d[4:7]), ' '.join(d[7:9]), d[9], note))
for stretch in ('deck', 'rain wait', 'walk'):
    print('== %s.  Means, ms a PSP step: %s' % (stretch.upper(), HDR))
    for d in ('none', 'off', 'on'):
        for k in 'AN2R7BCDbcd' + LEVK:
            rs = rows(stretch, k, d)
            if rs: line('%s, digests %s' % (KN[k], d), rs)
    print('   differences (the first minus the second; digest turns left out): %s' % HDR)
    for d in ('none', 'off'):
        ka = rows(stretch, 'A', d)
        delta('K-N1 minus K-A (the ship native), dig %s' % d, rows(stretch, 'N', d), ka)
        delta('K-N2 minus K-A (ship + people native), dig %s' % d, rows(stretch, '2', d), ka)
        delta('K-N2R minus K-A (native, bound 9), dig %s' % d, rows(stretch, 'R', d), ka)
        delta('K-N2 minus K-N1 (the people\'s share), dig %s' % d, rows(stretch, '2', d), rows(stretch, 'N', d))
        delta('K-A minus K7 (drawing\'s cost on the main CPU), dig %s' % d, ka, rows(stretch, '7', d))
        delta('K-B minus K-A (option B, today\'s path), dig %s' % d, rows(stretch, 'B', d), ka)
        delta('K-N2B minus K-N2 (option B, native), dig %s' % d, rows(stretch, 'C', d), rows(stretch, '2', d))
        delta('K7B minus K7 (option B\'s logic alone), dig %s' % d, rows(stretch, 'D', d), rows(stretch, '7', d))
        delta('K-BV minus K-B (V44, today\'s path), dig %s' % d, rows(stretch, 'b', d), rows(stretch, 'B', d))
        delta('K-N2BV minus K-N2B (V44, native), dig %s' % d, rows(stretch, 'c', d), rows(stretch, 'C', d))
        delta('K7BV minus K7B (V44\'s logic alone), dig %s' % d, rows(stretch, 'd', d), rows(stretch, 'D', d))
        for k in LEVK: delta('%s minus %s, dig %s' % (KN[k], KN[ROOT[k]].split(' ')[0], d), rows(stretch, k, d), rows(stretch, ROOT[k], d))
print('== PAIRS: each lever turn minus the mean of its neighbours of the base kind in the same stretch (gl45\'s lever kinds against K-N2 on the deck, K-N2BV in the rain; K-N2 against K-A, K-N2BV against K-N2B; digest turns left out).  %s' % HDR)
PSUM = {}
for vb in sorted(S):
    t, k, ng, bk, d, xp, sc, st = S[vb]
    if k not in 'N2R7BCDbcd' + LEVK or dg(vb) == 'on' or T.get(vb, {}).get('mean') is None: continue
    nb = [u for u in (vb - 100, vb + 100) if u in S and S[u][1] == BASE.get(k, 'A') and S[u][7] == st and S[u][0] != 50 and dg(u) != 'on' and T.get(u, {}).get('mean') is not None]   # t50: the rain begins in it, no base neighbour
    delta('t%d %s (%s) vs %s' % (t, KN[k], st, ' '.join('t%d' % S[u][0] for u in nb) or '-'), [T[vb]], [T[u] for u in nb])
    if k in LEVK and len(nb) == 2:
        PSUM.setdefault((st, k), []).append(tuple(None if T[vb].get(c) is None or av([T[u] for u in nb], c) is None else T[vb][c] - av([T[u] for u in nb], c) for c in ('mean', 'main', 'me_busy', 'P')))
print('== GL45 LEVERS: the pairs with two base neighbours, by stretch and lever: n | mean of the pairs: step main ME P | range of main (lowest .. highest)')
for st in ('deck', 'rain wait', 'walk'):
    for k in LEVK:
        ps = PSUM.get((st, k))
        if not ps: continue
        mm = [sum(v) / len(v) if v else None for v in ([p[i] for p in ps if p[i] is not None] for i in range(4))]
        mn = [p[1] for p in ps if p[1] is not None]
        print('  %-9s %-14s n %d | %s | main %s .. %s' % (st, KN[k], len(ps), ' '.join('-' if v is None else '%+.2f' % v for v in mm), '%+.2f' % min(mn) if mn else '-', '%+.2f' % max(mn) if mn else '-'))
print('== THE PEOPLE (step 2) by turn, K-N2 / K-N2R turns: vb t | calls, groups native / all, meshes reused, cooked, re-cooked (changed), no room, not cookable | reuse content hash: checks a step, KB a step, ms a step (the main CPU) | records: pictures, groups, to the core, drawn at a walk\'s end, the builder run in arm 3 (growth late)')
for vb in sorted(S):
    x = T.get(vb, {}); c = x.get('ppl') or {}
    if not PPL(S[vb][1]): continue
    print('  %d t%-2d %-17s | %s, %s / %s, %s, %s, %s, %s, %s | %s, %s, %s | %s, %s, %s, %s, %s (%s)' % (vb, S[vb][0], KN[S[vb][1]], f(c.get('people calls')), f(c.get('people groups referenced')),
          f(c.get('people groups')), f(c.get('people meshes reused')), f(c.get('people meshes cooked')), f(c.get('people meshes re-cooked (changed)')),
          f(c.get('people meshes not cooked: no room')), f(c.get('people meshes not cookable')), f(x.get('h_n'), '%.1f'), f(x.get('h_kb'), '%.1f'), f(x.get('h_ms'), '%.3f'),
          f(x.get('p6pics')), f(x.get('p6grp')), f(x.get('p6core')), f(x.get('p6late')), f(x.get('p6bld')), f(x.get('p6glate'))))
hs = [T[vb] for vb in S if S[vb][1] in '2R' and T.get(vb, {}).get('h_ms') is not None]
for stretch in ('deck', 'rain wait', 'walk'):
    rs = [T[vb] for vb in S if S[vb][1] in '2R' and S[vb][7] == stretch and T.get(vb, {}).get('h_ms') is not None]
    if rs: print('   the reuse content hash on the main CPU, %s (K-N2 and K-N2R turns, n %d): %s checks, %s KB, %s ms a step' % (stretch, len(rs), f(av(rs, 'h_n'), '%.1f'), f(av(rs, 'h_kb'), '%.1f'), f(av(rs, 'h_ms'), '%.3f')))
print('== NATIVE STEP 1 by turn (the ship; K-N1, K-N2, K-N2R turns): vb t | pictures, calls native / calls, reused, cooked, re-cooked after eviction, evicted, no room, groups native / groups | arena most KB of')
for vb in sorted(S):
    x = T.get(vb, {}); c = x.get('nge')
    if not c or not NAT(S[vb][1]): continue
    print('  %d t%-2d %-17s | %s, %s / %s, %s, %s, %s, %s, %s, %s / %s | %s of %s' % (vb, S[vb][0], KN[S[vb][1]], c.get('pictures'), c.get('calls native'), c.get('calls'), c.get('reused'),
          c.get('cooked'), c.get('re-cooked (evicted before)'), c.get('evicted'), c.get('no room'), c.get('groups native'), c.get('groups'), x.get('nge_most'), x.get('nge_cap')))
print('== OPTION B by turn (the b43 lines; per function: calls shadowed / run as translated, a poll due / run as translated, a guard / B off): vb t kind | ' + ' | '.join(B43))
for vb in sorted(S):
    x = T.get(vb, {}); c = x.get('b43')
    if c is None: continue
    print('  %d t%-2d %-17s B %-3s | %s' % (vb, S[vb][0], KN[S[vb][1]], 'on' if x.get('b43on') else 'off', ' | '.join('/'.join(str(v) for v in c.get(n, ['-'] * 4)) for n in B43)))
for st in ('rain wait', 'walk'):
    tot = [[0] * 4 for _ in B43]
    for vb in S:
        c = T.get(vb, {}).get('b43')
        if c and S[vb][7] == st and T[vb].get('b43on'):
            for i, n in enumerate(B43):
                for j in range(4): tot[i][j] += c.get(n, [0] * 4)[j]
    print('   %s, B turns: %s' % (st, '; '.join('%s shadowed %d, a poll due %d, a guard %d' % (n, t_[0], t_[1], t_[2]) for n, t_ in zip(B43, tot))))
print('== V44 by turn (the v44 lines: line_sph prims stubbed, by G0, rain.c entries skipped, in place and run, short tails, placed first): vb t kind | ' + ' '.join(V44))
for vb in sorted(S):
    x = T.get(vb, {}); c = x.get('v44')
    if c is None: continue
    print('  %d t%-2d %-17s V44 %-3s | %s' % (vb, S[vb][0], KN[S[vb][1]], 'on' if x.get('v44on') else 'off', ' '.join(str(v) for v in c)))
for st in ('rain wait', 'walk'):
    tot = [0] * 6
    for vb in S:
        c = T.get(vb, {}).get('v44')
        if c and S[vb][7] == st: tot = [a + b for a, b in zip(tot, c)]
    print('   %s, all turns: %s' % (st, ', '.join('%s %d' % (n, v) for n, v in zip(V44, tot))))
print('== GL45 CUTS by turn (the g45 lines; a turn with no cut on and no counter has no line): vb t kind | F PA PB sm sea | ' + ', '.join(G45))
for vb in sorted(S):
    x = T.get(vb, {}); c = x.get('g45')
    if c is None: continue
    print('  %d t%-2d %-14s | %s | %s' % (vb, S[vb][0], KN[S[vb][1]], ' '.join('on' if v else 'off' for v in x.get('g45on', ())), ' '.join(str(v) for v in c)))
for st in ('deck', 'rain wait', 'walk'):
    tot = [0] * 7; n = 0
    for vb in S:
        c = T.get(vb, {}).get('g45')
        if c and S[vb][7] == st: tot = [a + b for a, b in zip(tot, c)]; n += 1
    print('   %s, %d turns with a line: %s' % (st, n, ', '.join('%s %d' % (nm, v) for nm, v in zip(G45, tot))))
# ---- gl48: THE PROBE ----
print('== PROBE (gl48): the wait word 0x18db74 by MGS2_POKE (2 = half rate: one game step a picture, none of the half-rate fixes; 0 = full rate), '
      'every turn from t55 K-N2BV + ALL.  Units: ms a PICTURE (a shown frame) and ms a STEP (a game logic update); full rate = 2 steps a '
      'picture, half rate = 1.  main = the main CPU (all but its waits for the GE / ME), ME = the ME busy (all but idle and GE waits), P = max.')
PK = [(int(m.group(1)), int(m.group(3), 16)) for m in (re.match(r'poke: vb (\d+) ([0-9a-f]{8}) = ([0-9a-f]{8})', s) for s in la) if m and int(m.group(2), 16) == 0x18db74]
print('   pokes logged: %s (the table: %s): %s' % (PK, POKES, 'AS THE TABLE' if PK == POKES else 'NOT AS THE TABLE'))
SC = rd(A, 'steps.csv'); SR = {}
if SC:
    hd = SC[0].split(',')
    for l in SC[1:]:
        v = l.split(',')
        if len(v) == len(hd):
            try: SR[int(v[0])] = dict(zip(hd, (int(x) for x in v)))
            except ValueError: pass
print('   steps.csv: %d rows (vb %s-%s)' % (len(SR), min(SR) if SR else '-', max(SR) if SR else '-'))
def want_wait(vb):   # the word in force in the vblank interval that ends at row vb (the row is written at vb's start, before vb's poke)
    w = 0
    for pv, pw in POKES:
        if pv < vb: w = pw
    return w
PT = {}
for vb in sorted(S):
    t = S[vb][0]
    if S[vb][7] != 'probe': continue
    rs = [SR[v] for v in range(vb + 1, vb + 101) if v in SR]
    if len(rs) < 100: continue
    def agg(rows):
        g = lambda k: sum(r[k] for r in rows) / 1000.0
        sh = [r for r in rows if r['full'] > 0]; un = [r for r in rows if r['full'] == 0 and r['lite'] > 0]; em = [r for r in rows if r['full'] == 0 and r['lite'] == 0]
        lg = lambda r: (r['step_us'] - r['iop_us'] - r['gs_us'] - r['dg_us'] - r['xl_us'] - r['gl_us'] - r['gw_us']) / 1000.0
        o = dict(nv=len(rows), pics=len(sh), unsh=len(un), empty=len(em), steps=len(sh) + len(un), wall=g('step_us'), gw=g('gw_us'), dg=g('dg_us'),
                 rest=g('iop_us') + g('gs_us') + g('xl_us') + g('gl_us'), logic=sum(lg(r) for r in rows),
                 dg_sh=sum(r['dg_us'] for r in sh) / 1000.0 / max(1, len(sh)), dg_un=sum(r['dg_us'] for r in un) / 1000.0 / len(un) if un else None,
                 lg_sh=sum(lg(r) for r in sh) / max(1, len(sh)), lg_un=sum(lg(r) for r in un) / len(un) if un else None,
                 mn_sh=sum((r['step_us'] - r['gw_us']) / 1000.0 for r in sh) / max(1, len(sh)), mn_un=sum((r['step_us'] - r['gw_us']) / 1000.0 for r in un) / len(un) if un else None,
                 mn_em=sum((r['step_us'] - r['gw_us']) / 1000.0 for r in em) / len(em) if em else None,
                 badw=sum(1 for r, v in zip(rows, range(vb + 1, vb + 101)) if r['wait'] != want_wait(v)))
        o['main'] = o['wall'] - o['gw']; return o
    a = agg(rs); b = agg([SR[v] for v in range(vb + 7, vb + 101) if v in SR])   # b: the turn without its first 6 vblanks (the switch)
    x = T.get(vb, {}); n = 100.0
    if x.get('me_busy') is not None: a['me'] = x['me_busy'] * n; a['walks'] = x.get('me_walks', 0) * n; a['lists'] = x.get('me_lists', 0) * n
    PT[t] = (a, b, ('D' if t in DF or t in DH else '') + ('H' if t in HT else 'F') + ('R' if t in RT else ''))
def pp_(v, d): return '-' if v is None or not d else '%.2f' % (v / d)
print('   TURNS (100 vblanks each): t rate | steps, pictures (= shown steps) (unshown steps, empty vblanks), vblanks whose wait word is not the table\'s | ms a PICTURE: wall main ME P | logic pipe rest gew | ME walks | ms a STEP: main logic pipe | fps (wall) | without the first 6 vb: main a picture')
for t in sorted(PT):
    a, b, r = PT[t]; pc = a['pics']; st_ = a['steps']
    me = a.get('me'); P = None if me is None else max(a['main'], me)
    print('   t%d %-2s | %d %d (%d, %d) %d | %s %s %s %s | %s %s %s %s | %s | %s %s %s | %s | %s' % (t, r, st_, pc, a['unsh'], a['empty'], a['badw'],
          pp_(a['wall'], pc), pp_(a['main'], pc), pp_(me, pc), pp_(P, pc), pp_(a['logic'], pc), pp_(a['dg'], pc), pp_(a['rest'], pc), pp_(a['gw'], pc),
          pp_(a.get('walks'), pc), pp_(a['main'], st_), pp_(a['logic'], st_), pp_(a['dg'], st_), '%.2f' % (1000.0 * pc / a['wall']) if a['wall'] else '-', pp_(b['main'], b['pics'])))
def pic(t, k):
    a = PT[t][0]; v = a.get(k) if k != 'P' else (None if a.get('me') is None else max(a['main'], a['me']))
    return None if v is None or not a['pics'] else v / a['pics']
def stp(t, k):
    a = PT[t][0]; return None if a.get(k) is None or not a['steps'] else a[k] / a['steps']
KS = (('wall', 'wall'), ('main', 'main'), ('me', 'ME'), ('P', 'P'), ('logic', 'logic'), ('dg', 'pipe'), ('rest', 'rest'), ('gw', 'gew'), ('walks', 'ME walks'))
print('   PAIRS (ms a PICTURE; gl48\'s probe t56 t58 t60 t62): each half-rate turn against the mean of its two full-rate neighbours: H, F, H - F, H / F for ' + ', '.join(n for _, n in KS))
PR = []
for h in HP:
    nb = [u for u in (h - 1, h + 1) if u in PT and PT[u][2] == 'F']
    if h not in PT or len(nb) < 2: print('   t%d: no pair (%s)' % (h, nb)); continue
    row = []
    for k, nm in KS:
        hv = pic(h, k); fv = [pic(u, k) for u in nb]
        fv = None if any(v is None for v in fv) else sum(fv) / len(fv)
        row.append((hv, fv))
    PR.append((h, nb, row))
    print('   t%d vs t%d t%d: ' % (h, nb[0], nb[1]) + '; '.join('%s %s %s %s %s' % (nm, '-' if hv is None else '%.2f' % hv, '-' if fv is None else '%.2f' % fv,
          '-' if hv is None or fv is None else '%+.2f' % (hv - fv), '-' if hv is None or not fv else '%.3f' % (hv / fv)) for (k, nm), (hv, fv) in zip(KS, row)))
if PR:
    print('   MEAN OF THE %d PAIRS (ms a PICTURE): ' % len(PR) + '; '.join('%s H %s F %s H/F %s' % (nm,
          *(('-',) * 3 if any(r[2][i][0] is None or r[2][i][1] is None for r in PR) else
            ('%.2f' % (sum(r[2][i][0] for r in PR) / len(PR)), '%.2f' % (sum(r[2][i][1] for r in PR) / len(PR)),
             '%.3f' % (sum(r[2][i][0] for r in PR) / sum(r[2][i][1] for r in PR))))) for i, (k, nm) in enumerate(KS)))
    hs = [h for h, _, _ in PR]; fs = sorted(set(u for _, nb, _ in PR for u in nb))
    def mean_(ts, f, k):
        v = [f(t, k) for t in ts]; return None if any(x is None for x in v) else sum(v) / len(v)
    print('   ms a STEP (main CPU): half rate %s (logic %s, pipe %s) | full rate %s (logic %s, pipe %s)' % tuple('-' if v is None else '%.2f' % v for v in
          (mean_(hs, stp, 'main'), mean_(hs, stp, 'logic'), mean_(hs, stp, 'dg'), mean_(fs, stp, 'main'), mean_(fs, stp, 'logic'), mean_(fs, stp, 'dg'))))
    mh, eh, wh = mean_(hs, pic, 'main'), mean_(hs, pic, 'me'), mean_(hs, pic, 'wall'); mf, ef, wf = mean_(fs, pic, 'main'), mean_(fs, pic, 'me'), mean_(fs, pic, 'wall')
    if None not in (mh, eh, wh, mf, ef, wf):
        print('   READING: a picture takes %.1f ms at half rate (%.2f fps) against %.1f ms at full rate (%.2f fps); main CPU %.1f vs %.1f ms a picture, '
              'ME %.1f vs %.1f (ME H / F = %.2f).  Half rate is %s-BOUND here (main %.1f, ME %.1f).  The plan (plan_halfrate_deck.md section 5): '
              'ME-bound near 9.3 fps if the ME\'s work is per picture (about 107 ms), main-bound at 12.5-14.8 fps if it shrinks.' %
              (wh, 1000 / wh, wf, 1000 / wf, mh, mf, eh, ef, eh / ef, 'ME' if eh > mh else 'MAIN-CPU', mh, eh))
print('   THE DRAW PIPELINE BY STEP KIND (plan question 2; steps.csv: a step with full draw-pipeline calls is shown, one with only reduced calls '
      'is not): ms a step, pipe / logic / main on a SHOWN step, on an UNSHOWN step, and main in an empty vblank (half rate: the vblank with no step)')
for t in sorted(PT):
    a = PT[t][0]
    print('   t%d %s | shown %d: pipe %.2f logic %.2f main %.2f | unshown %d: pipe %s logic %s main %s | empty %d: main %s' % (t, PT[t][2], a['pics'], a['dg_sh'], a['lg_sh'], a['mn_sh'],
          a['unsh'], '-' if a['dg_un'] is None else '%.2f' % a['dg_un'], '-' if a['lg_un'] is None else '%.2f' % a['lg_un'], '-' if a['mn_un'] is None else '%.2f' % a['mn_un'],
          a['empty'], '-' if a['mn_em'] is None else '%.2f' % a['mn_em']))
for r in 'FH':
    ts = [t for t in PT if PT[t][2] == r and t in (55, 56, 57, 58, 59, 60, 61, 62, 63, 64)]
    if not ts: continue
    sh = sum(PT[t][0]['pics'] for t in ts); un = sum(PT[t][0]['unsh'] for t in ts)
    dsh = sum(PT[t][0]['dg_sh'] * PT[t][0]['pics'] for t in ts) / max(1, sh); dun = sum((PT[t][0]['dg_un'] or 0) * PT[t][0]['unsh'] for t in ts) / un if un else None
    lsh = sum(PT[t][0]['lg_sh'] * PT[t][0]['pics'] for t in ts) / max(1, sh); lun = sum((PT[t][0]['lg_un'] or 0) * PT[t][0]['unsh'] for t in ts) / un if un else None
    print('   %s turns of the rain wait (%s): shown steps %d, pipe %.2f, logic %.2f ms a step; unshown steps %d, pipe %s, logic %s ms a step; pipe unshown / shown %s' % (
          'FULL-RATE' if r == 'F' else 'HALF-RATE', ' '.join('t%d' % t for t in sorted(ts)), sh, dsh, lsh, un, '-' if dun is None else '%.2f' % dun,
          '-' if lun is None else '%.2f' % lun, '-' if dun is None or not dsh else '%.2f' % (dun / dsh)))
bw = [(t, PT[t][0]['badw']) for t in PT if PT[t][0]['badw']]
print('   WAIT WORD CHECK (steps.csv\'s wait column against the pokes, every vblank of the probe\'s turns): %s' % ('as the table' if not bw else 'MISMATCH %s: the game wrote the word' % bw))
# ---- gl50: THE DRY TURNS' COUNTERS (gl49's dry cut, kept: t70-t74 half rate, t79 the walk) ----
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
MX1 = max([ML[a][2][1] for a in ML] or [0]); MX2 = max([ML[a][2][9] for a in ML] or [0])   # a turn without the bit may carry its first pictures' counts (the ME's pipeline): up to 10 % of the largest turn
for a in sorted(ML):
    t = (a - 24000) // 100; w, me_, v = ML[a]
    if t < 55 or t > 79: continue
    e = MEX.get(a); ws = M51T.get(t, 0)
    print('     %d t%d | %x (%x) | %d %d (%s) %d %d %s | %d %d  [%s]' % (a, t, w, ws, v[0], v[1], '%.0f %%' % (100.0 * v[1] / v[0]) if v[0] else '-', v[2], v[3],
          ' '.join(str(x) for x in v[4:9]), v[9], v[10], '-' if e is None else '%x: %s' % (e[0], ' '.join(str(x) for x in e[1]))))
    if w != ws: mbad.append((a, 'word %x, the schedule %x' % (w, ws)))
    if ws & 1 and v[1] == 0: mbad.append((a, 'a bit-1 turn with no texture answered'))
    if ws & 2 and v[9] == 0: mbad.append((a, 'a bit-2 turn with no A+D packet in line'))
    if not ws & 1 and v[1] > 0.1 * MX1: mbad.append((a, 'answers %d in a turn without bit 1 (more than its first pictures)' % v[1]))
    if not ws & 2 and v[9] > 0.1 * MX2: mbad.append((a, 'A+D in line %d in a turn without bit 2 (more than its first pictures)' % v[9]))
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
print('== GL46 / GL47 WITNESS AND BLACK BOX (gl47: the self-test tries 4 views; PASS = the ME can paint; FAIL with every view read = the ME '
      'cannot reach video memory by those views (expected, vram_research.md); the witness state 0 = watching, no stop seen; the black box mode 2):')
W46 = [s for s in la if s.startswith(('gl46 witness', 'gl46 black box', 'gl47 witness'))]
for s in W46: print('  ', s[:700])
st = [s for s in W46 if 'self-test' in s and ('PASS' in s or 'FAIL' in s)]
print('   self-test:', ('PASS' if 'PASS' in st[-1] and 'FAIL' not in st[-1].split(':', 1)[1][:8] else 'FAIL') if st else 'NO LINE',
      '| on the ME' if any(s.startswith('gl46 witness self-test on the Media Engine') for s in st) else '| not on the ME (emulator: the stand-in thread)' if st else '')
rp = [s for s in W46 if s.startswith('gl46 witness: watcher')]
if rp:
    m = re.search(r'state (\d)', rp[-1]); p = re.search(r'paintings (\d+)', rp[-1])
    print('   witness at the end: state %s, paintings %s (%s)' % (m and m.group(1), p and p.group(1), 'no stop seen' if m and m.group(1) == '0' else 'A STOP WAS SEEN: look at the picture and bbox.txt'))
else: print('   witness at the end: NO REPORT LINE (the run did not reach its summary)')
vw = [s for s in W46 if s.startswith('gl47 witness view')]
print('   gl47 views (the last start\'s lines are the ones that count; a "left out" view stopped the ME in an earlier start or was in MGS2_WIT_SKIP):')
for s in vw: print('     ', s[len('gl47 witness '):][:200])
sf = [s for s in W46 if s.startswith('gl47 witness: start') and 'failed' in s]
for s in sf: print('   ME START FAILED ON A VIEW:', s[len('gl47 witness: '):][:300])
us = [s for s in W46 if s.startswith('gl47 witness: the view used')]
if us: print('   gl47 result:', us[-1][len('gl47 witness: '):][:300])
bb = [s for s in W46 if s.startswith('gl46 black box') and 'write time' in s]
if bb: print('   black box write time:', re.search(r'write time[^;]*', bb[-1]).group(0)[:200])
print('== GL49 FREEZE GUARDS (kept in gl50) AND END TEST (OFF in gl50: MGS2_ENDTEST=0, expected "OFF"):')
tl = la[0] if la else ''
print('   title: %r (%s)' % (tl[:60], 'gl51' if 'gl51' in tl else 'NOT gl51'))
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
print('== PROBLEM COUNTERS (all should be none / 0):')
pr = [(vb, T[vb]['prob']) for vb in sorted(T) if T[vb].get('prob')]
print('  nat (the ship\'s records: builder, no array, early fills, dropped, partly):', pr or 'none')
print('  np6 (the people\'s records: array full, key order, buffer end, other, no array, left, dropped):', [(vb, T[vb]['p6prob']) for vb in sorted(T) if T[vb].get('p6prob')] or 'none')
print('  the people\'s growth late (the builder ran in arm 3 from the start on):', [(vb, int(T[vb]['p6glate'])) for vb in sorted(T) if T[vb].get('p6glate')] or 'none')
print('  F1: planned runs with a problem %d, check DIFFERING %d' % (sum(T[vb].get('f1prob', 0) for vb in T), sum(T[vb].get('f1diff', 0) for vb in T)))
print('  XP check by turn (plans / DIFFERING):', [(vb, T[vb]['chk'], T[vb]['dif']) for vb in sorted(T) if T[vb].get('chk')] or 'none')
for s in la:
    if s.startswith('gl40 XP totals'): print('  XP check over the run (DIFFERING must be 0):', s[:400])
    if s.startswith('nge converter'):
        for q in ('declined: count', 'native batches whose stub-time WORLD'):
            m = re.search(re.escape(q) + r'[^;]* (\d+)(;|$)', s)
            if m: print('  native step 1, converter: %s ... %s' % (q, m.group(1)))
    if 'NAT PROBLEMS' in s or s.startswith('nat: PROBLEMS') or 'STOPPED' in s or 'TAKEN BACK' in s or 'take-back' in s and 'none' not in s or 'NOT ON' in s: print('  ', s[:300])
b = rd(A, 'battery.txt')
if b: print('== BATTERY: first', b[0][:120], '| last', b[-1][:120])
