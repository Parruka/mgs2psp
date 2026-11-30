MGS2 gl50: A SPEED MEASUREMENT OF ONE MEDIA ENGINE LEVER (R, the radar lines), WITH NEW TIMERS FOR THE PEOPLE AND A MEMORY LOG AT
THE START. Like gl49, the end of the run switches things on and off in turns on purpose (half rate, the dry deck, lever R). The game
to vb 30,500 is gl49's (the same hashes). Personal use only, do not share: it contains code built from your MGS2 disc.
2026-11-30. Build notes: mgs2/main/attic/gl50 (state.md, harness_draft.md, this README).

WHY gl50. gl49's run showed the rain wait at half rate is held by the Media Engine (ME), about 104-111 ms a picture, while the main
CPU needs about 77. gl50 measures two ways to take work off the ME that change nothing on the screen:
  - LEVER R (built, in this run): chain 10 (the stage program that draws the radar's lines, ~6.6 ms of the ME a picture on gl49's
    run) sends ~400 small items a picture, and most of them are overwritten in the ME's copy of the VU memory before anything reads
    them. With R on, the ME skips decoding those items' data and only does what still matters: the converter is called exactly as
    before. The PC twin proves the GE output is the same, word for word.
  - LEVER S (ship groups' state cooked ahead): DROPPED, not in this build. The ship groups' big costs on the ME are texture
    identity, palette (CLUT) tracking, the GS model and drawn areas; these follow the ME's own state, picture by picture, and cannot
    be computed ahead exactly (gl41: the stub's prepared transforms read late differed in 61,814 of 62,101 batches). The parts that
    could be prepared ahead are small: gl35's exact replays of them gained only about 0.5 ms a picture [cost model]. Numbers:
    attic/gl50/state.md section 1.
  - PEOPLE TIMERS (logs only): the people drawn on the GE-native path (np6) are now timed by stage, both at the ME's walk and at
    their flush, split by the path each group took (today's path, N-ref, N-copy), with counts. gl49's people line kept its fields.
  - MEMORY AT START (logs only): the free memory, the largest free block, newlib's break and every loaded module's size, logged
    before the harness takes its own memory (gl49's second run lost 4 MB on an XMB start; these lines say where it goes).
    MGS2_GE2_EARLY=1 would take the second frame memory at the very start; it is OFF in this cfg (cost below).

HOW TO RUN (as gl49):
  - Run on the AC ADAPTER (the round plug), not on USB power and not on the battery alone. The in-game plugin OFF.
  - Start it from PSPLink (PC control) as gl49's first run (the reference run), if you can.
  - The files go over the last build's folder on the stick (renamed MGS2T_gl50). The zip MGS2T_gl50.zip holds them in one folder,
    MGS2T_gl50. USE ONLY THIS mgs2.cfg, THIS pad.txt AND THIS hashref.txt WITH THIS EBOOT.
  - It ends at vb 32,000, like gl49. THERE IS NO END TEST this time (MGS2_ENDTEST=0): at the end screen press X as before and start
    "PSPLink (PC control)" so the logs can be copied to LOGS\gl50.

AFTER A FREEZE: as gl49. Look at the screen first and take a photo if it shows a red band or a red record. Then start ONLY "PSPLink
(PC control)", never the game, copy the logs to LOGS\gl50.

THE TURNS (each 100 vblanks; t = (vb - 24,000) / 100; to t64 exactly gl49's):
  t0-t54 exactly gl49's (the deck, the rain's first turns). Then, in the rain wait (Snake standing to vb 31,800):
  t55-t64  gl48's probe as gl49: full rate, half rate in t56 t58 t60 t62.
  t65 half | t66 half + R | t67 half | t68 half + R | t69 half                       (vb 30,500-31,000)
  t70 DRY half | t71 DRY half + R | t72 DRY half | t73 DRY half + R | t74 DRY half    (vb 31,000-31,500)
  t75 full | t76 full + R | t77 full                                                 (vb 31,500-31,800)
  then the walk: t78 full (frame digests), t79 DRY full (frame digests).  R is on ONLY in t66 t68 t71 t73 t76.
  The rate words (MGS2_POKE): gl48's eight, then half rate from vb 30,500 and full rate from vb 31,500 (gl49's two were at 31,100
  and 31,800): 10 entries, as gl49.

WHAT CHANGED (one switch each; with a switch off the old path runs, byte for byte):
  1. Lever R: OPT2 bit 30 (0x40000000; the cfg words that start with "e" have it, "a" do not). In gl49 that bit was set in every
     word and meant nothing; gl50 clears it everywhere but its five turns.
  2. People timers: MGS2_NAT_SPLIT=1 (as gl49) now also writes "people np6 split" lines, one a turn.
  3. Memory at start: always on (log lines only; read-only system calls already used by the harness, no new import).
  4. MGS2_ENDTEST=0 (gl49's end test is off). gl49's freeze guards stay (fpu49 / div49 lines).
  5. A fresh profile-guided build and a new code order (gl46-gl49 used gl45's).
     gl50's own profile (5 trainings on gl45's training cfg, every one checked against its reference: 0 hash lines differ) and a
     new code order searched on gl50's own traces. The first order linked badly: three of gl49's objects (fpg49, wit, bbox) were
     moved function by function in the search but kept whole by the linker, and one renamed game function (30 KB) went in where the
     search had put its 60-byte replacement. The tools were fixed and the search run again; THE LINKED BUILD NOW MATCHES THE SEARCH TO
     THE LAST MISS [cost model]: 5,628,889 instruction misses on the deck traces (the old order on the same code: 7,634,759).
  The cost model on THIS RUN's turns (gl50 against gl49's EBOOT, same turns, R off) [cost model, an estimate, not a result]: main
     CPU -0.06 ms a picture, ME +2.7 ms a picture (instruction misses +5.9 %, almost all on the ME's side). The model has ONE
     instruction cache for both processors while the real ME has its own, so the ME's part of that figure is uncertain; the run's
     R pairs do not depend on it (both turns of a pair run the same code).
  Memory: the program ends 16 KB higher than gl49's (layout pads); the heap's worst moment on the emulator has 299 KB free (gl49
     315 KB; the gate is 32 KB), 0 textures refused.

WHAT THE RUN SHOULD SHOW (rd50pc.py prints all of it):
  - HASHES TO vb 30500 61/61 EQUAL (gl49's), HASHES AFTER vb 30500 5/5 EQUAL (gl50's own), DIGESTS and CONTENT of t78 and t79
    EQUAL, SCHEDULE CHECK none, R CHECK none (R turns pass items, the others none), DRY CHECK equal, XP DIFFERING 0.
  - LEVER R: one line a turn (runs, items, items passed, out of form 0) and its totals against the emulator's (EQUAL there:
    runs 500, items 103,750, passed 102,000), then each R turn against its two neighbours (t66 t68 half, t71 t73 dry half, t76
    full) in ms a PICTURE for the wall clock, the main CPU and the ME, and a READING line for each rate.
    Expected [cost model, an estimate, not a result]: the ME about 3.3 to 3.9 ms a picture less in an R turn, the main CPU the same;
    half rate is held by the ME (about 111 vs 107 ms a picture), so an R turn there should be a little faster; full rate is held by
    the main CPU (about 130 ms), so there R changes nothing on the screen. The model has been off by 2x on single differences.
    On the emulator (a check, not a speed): chain 10's walk 4.3 -> 2.3 ms a picture, the ME -2.6 (half), -2.3 (dry half), -4.4 (full).
  - ME BY CHAIN (rdme49.py's summary, gl50's groups): the ME's walks by chain for R / plain / dry, half / full; chain 10 is the radar.
  - PEOPLE NP6 SPLIT: one line a turn; each group of turns (R / plain / dry, half / full) with the people's stages in us a group, at
    the ME's walk and at their flush by the path each took (today's path, N-ref, N-copy), and the cook counts.
  - MEMORY AT START: the free memory, the largest free block, newlib's break and the loaded module's size before the harness takes its
    memory. MGS2_GE2_EARLY=1 (NOT in this cfg) would take the second frame memory (2,048 KB) at the start: on the emulator the run's
    worst moment is then the same (299 KB free) and the start has 2 MB less free; it is there for a later test only.
  - GL49 FREEZE GUARDS: the title gl50; fpu49 every thread "00000e00 > 00000000", flags as gl49; div49 zero divisors 0; poke49 10
    entries; END TEST OFF. In CRASH: "records in crash.txt 0".
  - One known line in PROBLEM COUNTERS: np6 'left' 141 at vb 29,600 (as gl48 and gl49).
  - rdbbox.py: REACHED ITS END / EXITED IN ORDER.

THE FILES OF THE RUNS BEFORE ARE KEPT, AT EVERY START (as gl44-gl49): log.txt, battery.txt, crash.txt, steps.csv and bbox.txt become
*_prev1 (and _prev1 becomes _prev2). Copy all of them with the logs (PSPLink).

Files (md5 in MANIFEST.md5): EBOOT.PBP, ovl_d00t.bin, ovl_d01t.bin, ovl_init.bin, ovl_n_title.bin, ovl_r_title.bin,
ovl_r_tnk0.bin, ovl_w00a.bin, ovl_w01a.bin, mgs2.cfg, hashref.txt (gl50's), pad.txt (gl49's), rd50pc.py, rdbbox.py, this README.
The disc pack (mgs2disc.pak) and SLES_503.83 already on the stick stay as they are. No new file in the tree is a hand translation
of a game function (gl50's changes are the harness's and the translator's own code).

Reading the logs on the PC:   python -I rd50pc.py <LOGS\gl50>      and      python -I rdbbox.py <LOGS\gl50>   (-p1: bbox_prev1.txt)
rd50pc.py holds rdme49.py's summary of the ME by chain (section ME BY CHAIN), so rdme49.py is not needed for this run.
