MGS2 gl52: A SPEED MEASUREMENT OF THE PEOPLE DRAWN NATIVELY ON THE MEDIA ENGINE (N52). Like gl50 and gl51, the end of the run
switches things on and off in turns on purpose. The game is gl50's (the same hashes to the end). Personal use only, do not share: it
contains code built from your MGS2 disc.
2026-12-01. Build notes: mgs2/main/attic/gl52 (state.md, harness_draft.md, this README).

WHY gl52. gl50's run showed the rain wait at half rate held by the Media Engine (ME); the people cost the ME about 36.6 ms a picture
there, and the line to stop at is 18.3. Until now every people group made the ME rebuild the PS2's state for it: the VU's memory
writes, the GS register packets through the general decoder, a palette load and a "drawn" mark each, then the held call. N52 draws
each people group straight from its record: the texture by its record, the GS state, the matrices and the vertex streams go to the same
flush as today; the PS2 state the next non-people draw may need is made ONCE at the end of each run of people groups. Same output:
the PC twin compares every picture's GE list and content (texels, palettes, GS state, matrices, vertices) on the whole route: equal.

HOW TO RUN (as gl51):
  - Run on the AC ADAPTER (the round plug), not on USB power and not on the battery alone. The in-game plugin OFF.
  - Start it from PSPLink (PC control) as before, if you can.
  - The files go over the last build's folder on the stick (renamed MGS2T_gl52). The zip MGS2T_gl52.zip holds them in one folder,
    MGS2T_gl52. USE ONLY THIS mgs2.cfg, THIS pad.txt AND THIS hashref.txt WITH THIS EBOOT.
  - It ends at vb 32,000, like gl51. THERE IS NO END TEST (MGS2_ENDTEST=0): at the end screen press X as before and start
    "PSPLink (PC control)" so the logs can be copied to LOGS\gl52.

AFTER A FREEZE: as gl51. Look at the screen first and take a photo if it shows a red band or a red record. Then start ONLY "PSPLink
(PC control)", never the game, copy the logs to LOGS\gl52.

THE TURNS (each 100 vblanks; t = (vb - 24,000) / 100; to t64 exactly gl50's). "m0" nothing new, "m3" = gl51's M51 bits 1 and 2,
"N" = N52 (the people natively), "N3" = N52 with M51 bits 1 and 2, "R" = gl50's lever R (the radar lines) on:
  t65 half m0 | t66 half m3 | t67 half m0 | t68 half N  | t69 half m0                       (vb 30,500-31,000; R off)
  t70 DRY half m0 | t71 N | t72 m0 | t73 N3 | t74 m0, all five with R                        (vb 31,000-31,500)
  t75 full m0 | t76 full N3 | t77 full m0                                                    (vb 31,500-31,800; R off)
  then the walk: t78 full m0 (frame digests), t79 DRY full N3 (frame digests).
  Each N / N3 / m3 turn is compared with its two m0 neighbours (same rate, same deck, same R).

WHAT CHANGED (each behind a switch; with the word 0 the old path runs):
  1. MGS2_N52_CYCLE (new cfg line): one digit a turn, 1 = N52 on. It sets bit 8 of the M51 word the main CPU passes to the ME with
     each picture (MGS2_N52=1 would set it for a whole run; not in this cfg). MGS2_M51_CYCLE as gl51 (here 3 in t66 t73 t76 t79).
  2. Lever R in t70-t74, the pokes, dry words, pad and digests are gl51's, so hashref = gl50's (= gl51's).
  3. The people timers (MGS2_NAT_SPLIT=1), the freeze guards (fpu49, div49), MGS2_ENDTEST=0, the memory lines at start: as gl51.
     The people split line now ends with "N52 run ends N, us each X": the once-a-run state, timed whole.
  4. The code: gl50's profile and gl50's code order kept for every function gl52 did not change (as gl51); the N52 code is new and
     sits together where gl50's ME code runs least. Cost model on the same work as gl50 (everything off) [cost model, an estimate,
     not a result]: ME +2.2 ms a picture (the larger ME code), main CPU -0.1.
  Memory: the program ends 64 KB higher than gl50's (32 KB above gl51's); the heap's worst moment on the emulator has 199 KB free
     (gl51 231 KB by the same measure; the gate is 32 KB), 0 textures refused.

WHAT THE RUN SHOULD SHOW (rd52pc.py prints all of it):
  - HASHES TO vb 30500 61/61 EQUAL, HASHES AFTER vb 30500 5/5 EQUAL (gl50's), DIGESTS and CONTENT of t78 and t79 EQUAL, SCHEDULE CHECK
    none, DRY CHECK equal, R CHECK none, M51 CHECK none, the title gl52.
  - N52: one line a turn (native groups, runs, groups left to today's way and why, palette loads, drawn marks, VU writes at the runs'
    ends, textures by record) against the emulator's (there: 87,947 native groups in 700 runs, 250 left to today's way: one a picture
    when the hold table is full). N52 CHECK: native groups only in N / N3 turns (the first picture of the next turn may carry a few
    hundred). Then each N / N3 turn against its two neighbours in ms a PICTURE (wall clock, main CPU, ME), and the people's ME time.
    Expected [cost model, an estimate, not a result; ME levers have given 0.5 to 0.7 of their model figures on the PSP]:
      N52 alone at half rate:         ME -4.0 ms a picture (t68 -5.4, t71 -2.6; PSP about -2.0 to -2.8), main CPU -0.3;
      N52 + M51 1+2 at half rate:     ME -5.7 ms a picture (PSP about -2.9 to -4.0), main CPU +0.5;
      N52 + M51 1+2 at full rate:     ME -6.6 ms a picture (PSP about -3.3 to -4.6), main CPU +0.4 (full rate is held by the main
                                      CPU, about 125 ms a picture, so the screen does not change there);
      M51 1+2 at half rate (t66):     ME -2.0 ms a picture (PSP about -1.0 to -1.4).
    The model has one instruction cache for both processors while the ME has its own, and single estimates have been off by 2x.
  - THE STOP LINE: the people's ME time a picture at half rate with N52, against 18.3 ms. Expected: NOT MET, about 33 to 35 ms a
    picture [estimate: gl50's 36.6 less the pairs' ME change at 0.5-0.7]. The model shows where N52's own time goes (the group's
    checks and record, the A+D lists still read a group for the GS state, the texture by record through its palette-rows check):
    those are the next levers, not in this build.
  - PEOPLE NP6 SPLIT, ME BY CHAIN, MEMORY AT START, GL49 FREEZE GUARDS (fpu49 "00000e00 > 00000000", div49 0, poke49 10 entries, END
    TEST OFF, "records in crash.txt 0"), the known np6 'left' 141 at vb 29,600: as gl51.
  - rdbbox.py: REACHED ITS END / EXITED IN ORDER.

THE FILES OF THE RUNS BEFORE ARE KEPT, AT EVERY START (as gl44-gl51): log.txt, battery.txt, crash.txt, steps.csv and bbox.txt become
*_prev1 (and _prev1 becomes _prev2). Copy all of them with the logs (PSPLink).

Files (md5 in MANIFEST.md5): EBOOT.PBP, ovl_d00t.bin, ovl_d01t.bin, ovl_init.bin, ovl_n_title.bin, ovl_r_title.bin,
ovl_r_tnk0.bin, ovl_w00a.bin, ovl_w01a.bin, mgs2.cfg, hashref.txt (gl50's), pad.txt (gl50's), rd52pc.py, rdbbox.py, this README.
The disc pack (mgs2disc.pak) and SLES_503.83 already on the stick stay as they are. No new file in the tree is a hand translation
of a game function (gl52's changes are the harness's and the translator's own code).

Reading the logs on the PC:   python -I rd52pc.py <LOGS\gl52>      and      python -I rdbbox.py <LOGS\gl52>   (-p1: bbox_prev1.txt)
