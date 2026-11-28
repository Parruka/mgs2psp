MGS2 gl48: A SPEED PROBE. THE END OF THE RUN IS PLAYED AT HALF RATE ON PURPOSE, IN TURNS. The game to vb 29,500 is gl47's (gl45's
turns, cfg words and hashes). From vb 29,500 every turn has every cut on, and in four turns the game's own "wait" setting makes each
game step last two screen refreshes, so the game itself runs at half speed there (NONE of the half-rate fixes are in: Snake, the
guards and the rain are slow in those turns; the picture is not wrong, the game is slow). Personal use only, do not share: it
contains code built from your MGS2 disc.
2026-11-28. Build notes: mgs2/main/attic/gl48 (state.md, harness_draft.md, this README).

WHY gl48. The half-rate plan (plan_halfrate_deck.md) needs one number before more work goes in: when the game draws one picture per
game step instead of one per two steps, does the Media Engine's (ME's) work per picture stay the same, or does it shrink? If it stays
the same, the first half-rate build is held back by the ME, near 9.3 frames a second [I]; if it shrinks, the main CPU is the limit,
12.5-14.8 [I]. This run measures it on your PSP, turn by turn, inside one run.

HOW TO RUN (as gl47):
  - Run on the AC ADAPTER (the round plug), not on USB power and not on the battery alone.
  - The in-game plugin OFF.
  - The files go over the last build's folder on the stick (renamed MGS2T_gl48). The zip MGS2T_gl48.zip holds them in one folder,
    MGS2T_gl48. At the end ("Press X to exit") the build WAITS on its end screen: press X and start "PSPLink (PC control)" so the
    logs can be copied to LOGS\gl48.
  - SHORTER than gl47's run: it ends at vb 30,800 (gl47: 31,400), about 10 seconds of play earlier.
  - USE ONLY THIS mgs2.cfg WITH THIS EBOOT (the EBOOT has one new setting, below).

AFTER A FREEZE: as gl47. LOOK AT THE SCREEN FIRST and take a photo if it shows a red band. Then start ONLY "PSPLink (PC control)",
NEVER the game, copy the logs to LOGS\gl48, and please note the sound, the power LED, the seconds to the PSP switching off (if it did),
and whether the back was hot.

WHAT CHANGED
  1. The cfg (mgs2.cfg; every change is marked "gl48" in the file):
     - From vb 29,500 (turn t55) to the end: every turn is "K-N2BV + ALL" (every cut on), as gl45's rain ALL turns.
     - A new line MGS2_POKE (an existing harness setting) sets the game's wait word at the start of 8 vblanks:
           t55 full | t56 HALF | t57 full | t58 HALF | t59 full | t60 HALF | t61 full | t62 HALF | t63 full, then full to the end
       (half: the word = 2 at vb 29,600, 29,800, 30,000, 30,200; full: the word = 0, the game's own value in the rain, at 29,700,
       29,900, 30,100, 30,300). log.txt has a line "poke: vb N 0018db74 = W" for each; steps.csv's "wait" column shows the word at
       every vblank. The game does not change the word back by itself (checked on the PC and on the emulator).
     - The run ends at vb 30,800 (was 31,400): after the probe the guards stand where the full-rate run never had them, and at vb
       30,895 the game calls a guard function this build's reduced translation does not hold. So turns t68-t73 and the last digest
       turn t73 are not run, and the pictures listed after vb 30,800 are not taken.
     - A new line MGS2_GL_STEPHOOK=29500 (point 2).
  2. The EBOOT (harness only; the game code is gl47's object for object): a fix of the picture code for half rate, behind
     MGS2_GL_STEPHOOK. At half rate a step's picture data arrives with the NEXT step, one refresh later than at full rate; gl47's
     picture code closed each frame one refresh too early, so every half-rate frame was EMPTY, and the ME's time in those turns
     would have measured nothing. From vb 29,500 a refresh without a game step now keeps the frame open until the data comes. At full
     rate every refresh has a step, so nothing changes there; before vb 29,500 nothing changes at all. The PC reference has the same
     rule. The same empty frames happen in the opening's in-engine cutscenes on the mainline (gl47 and before): noted for later.
     The new code is three small functions placed after every other function; all of gl47's functions keep their addresses
     (the cost model's cache simulation: 5,569,299 instruction misses against gl47's 5,569,249).
  3. hashref.txt is gl48's own: to vb 29,500 it is gl45's (hashref_gl45, 298f4eab) line for line; after it, the PC reference with
     these settings (the emulator equal). The comparison with gl45 stops at vb 29,500; rd48pc.py says so.

THE COST: the ME's self-test, the witness and the black box are gl47's, unchanged (MGS2_WIT=1, MGS2_BBOX=2). Memory: the heap's worst
moment on the emulator has 111 KB free (gl47 78 KB; the gate is 32 KB); 0 textures refused.

WHAT THE RUN SHOULD SHOW (rd48pc.py prints all of it):
  - HASHES TO THE PROBE'S START 59/59 EQUAL (gl45's), HASHES OF THE PROBE STRETCH 2/2 EQUAL (gl48's), DIGESTS and CONTENT of t67
    EQUAL, SCHEDULE CHECK none, XP DIFFERING 0.
  - The PROBE section: the 8 poke lines AS THE TABLE, the WAIT WORD CHECK as the table, and for each turn ms a PICTURE (main CPU,
    ME, the larger of the two) and ms a STEP, the main CPU split into game logic / draw pipeline / rest, the ME's walks; then each
    half-rate turn against the mean of its two full-rate neighbours (4 pairs) and a READING line.
  - Expected, from the cost model [C model] and gl45's PSP run [I]: the ME's work a PICTURE about the same at both rates (model:
    96.4 vs 96.5 ms, H/F 0.999); the main CPU's a picture about 0.65 of full rate's (model 90.9 vs 139.6 ms). On the PSP, from gl45's
    rain ALL figures (main 63.3, ME 53.6 ms a step at full rate): half rate ME-bound near 107 ms a picture, about 9.3 frames a second;
    full rate about 127 ms, 7.9 frames a second. These are estimates; the run settles them.
  - The draw pipeline split by step kind (shown / not shown) for both rates.
  - One known line in PROBLEM COUNTERS: np6 'left' 141 at vb 29,600 (the people's records of the one step that spans the switch to
    half rate; the hashes and pictures are equal; the emulator shows it too, with this EBOOT and with gl47's).
  - The witness and black-box sections as gl47; rdbbox.py: REACHED ITS END / EXITED IN ORDER.

THE FILES OF THE RUNS BEFORE ARE KEPT, AT EVERY START (as gl44-gl47): log.txt, battery.txt, crash.txt, steps.csv and bbox.txt become
*_prev1 (and _prev1 becomes _prev2). Copy all of them with the logs (PSPLink).

Files (md5 in MANIFEST.md5): EBOOT.PBP, ovl_d00t.bin, ovl_d01t.bin, ovl_init.bin, ovl_n_title.bin, ovl_r_title.bin,
ovl_r_tnk0.bin, ovl_w00a.bin, ovl_w01a.bin, mgs2.cfg, hashref.txt (gl48's), pad.txt, rd48pc.py, rdbbox.py, this README. The disc
pack (mgs2disc.pak) and SLES_503.83 already on the stick stay as they are.

Reading the logs on the PC:   python -I rd48pc.py <LOGS\gl48>      and      python -I rdbbox.py <LOGS\gl48>   (-p1: bbox_prev1.txt)
