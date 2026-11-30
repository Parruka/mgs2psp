MGS2 gl49: A SPEED MEASUREMENT LIKE gl48, WITH FREEZE GUARDS AND A CRASH-CATCHER TEST AT THE END. THE END OF THE RUN SWITCHES
THINGS ON AND OFF IN TURNS ON PURPOSE: in some turns there is no rain, no sea, the lamps and ropes stand still, and some turns run at
half rate (the game itself slow, as in gl48). The game to vb 30,500 is gl48's (the same cfg words and hashes). Personal use only, do
not share: it contains code built from your MGS2 disc.
2026-11-30. Build notes: mgs2/main/attic/gl49 (state.md, harness_draft.md, this README).

WHY gl49. Two things. (1) gl48's first run stopped dead at vb 18,735 (the whole PSP, no record). gl49 removes two ways the program
could stop like that without the crash catcher seeing it, and logs what the FPU did in every thread while the run goes on. (2) A
"dry deck" measurement: how much faster a picture gets in the rain wait when the rain, the sea and the moving lamps and ropes are
gone (a ceiling for a "smaller version" of the deck), at full rate and at half rate, each dry turn between plain turns.

HOW TO RUN (as gl48):
  - Run on the AC ADAPTER (the round plug), not on USB power (gl48's first run was on USB power) and not on the battery alone.
  - The in-game plugin OFF.
  - The files go over the last build's folder on the stick (renamed MGS2T_gl49). The zip MGS2T_gl49.zip holds them in one folder,
    MGS2T_gl49. USE ONLY THIS mgs2.cfg, THIS pad.txt AND THIS hashref.txt WITH THIS EBOOT (all three are new).
  - LONGER than gl48's run: it ends at vb 32,000 (gl48: 30,800), about one to two minutes more [estimate].
  - AT THE END: the end screen shows the run's summary, then THE END TEST starts BY ITSELF (no button; point 2 below). Do nothing
    until the green line "End test done (endtest.txt). Press X to exit." Then press X and start "PSPLink (PC control)" so the
    logs can be copied to LOGS\gl49.

THE END TEST (what you will see; it is planned):
  - A line "End test (planned, about 30 s): two deliberate exceptions for the crash catcher. Red records follow; do nothing."
  - Then a RED crash record (an FPU exception), with a green note under it: "gl49 END TEST 1 of 2 (planned, not a crash) ...".
    The red record's own text asks you to photograph the screen and press HOME: IGNORE THAT during the test, it is the test's.
  - A few seconds later a second RED record (a "breakpoint"), with "gl49 END TEST 2 of 2 (planned, not a crash) ...".
  - Then "End test done (endtest.txt). Press X to exit." in green.
  - IF THE PSP STOPS during the test (no green "End test done" line after a minute, buttons do nothing): that is an answer too (the
    crash catcher did not take that exception). Hold the POWER switch up until the PSP switches off. NOTHING IS LOST: every log and
    the black box were written and closed before the test began. Then start only "PSPLink (PC control)" and copy the logs as usual.
  - To run without the test: MGS2_ENDTEST=0 in mgs2.cfg (last line). Please leave it at 1 for this run.

AFTER A FREEZE DURING THE RUN (not the end test): as gl48. LOOK AT THE SCREEN FIRST and take a photo if it shows a red band or a red
record. Then start ONLY "PSPLink (PC control)", NEVER the game, copy the logs to LOGS\gl49, and please note the sound, the power LED,
the seconds to the PSP switching off (if it did), and whether the back was hot.

WHAT CHANGED
  1. FREEZE GUARDS (in the EBOOT; nothing to set):
     - Every thread the program makes now runs with the FPU's exceptions switched OFF (the game's own thread keeps its own setting,
       as before). Before, a new thread started with three FPU exceptions ON (the system's default), so an odd float operation in a
       helper thread could stop it. The FPU's flags (what each thread's float operations raised) go to log.txt as "fpu49" lines while
       the run goes on (a line whenever a thread raises a flag it had not raised before), and as a table at the end.
     - An integer division by zero no longer stops the program: the compiler's 598 checks were turned off in place, so the code
       keeps its layout (148 in our harness code; 450 in the game code, where the translated code already handles a zero divisor
       itself before it divides, so those checks could never fire). The 64-bit divisions count any zero divisor instead ("div49"
       lines; expected none).
     - The only control word the new code writes is the FPU's own (each thread's FCR31). No hardware register, no flash.
  2. THE END TEST (new setting MGS2_ENDTEST=1): see above. It shows whether the crash catcher really takes an FPU exception and a
     "break" (the two kinds the guards are about). The start self-test cannot answer it: it waits for a button and has been skipped
     in every run since gl8, so this test has its own path, at the very end, after every file is closed. The answer is in
     endtest.txt (new file).
  3. THE DRY-DECK TURNS (cfg: MGS2_HALF_CYCLE words "3eb"; every change marked "gl49" in mgs2.cfg). In the rain wait after gl48's
     probe, each turn 100 vblanks:
         t65 DRY | t66 full | t67 DRY | t68 full | t69 DRY | t70 full                         (full rate)
         t71 half | t72 DRY half | t73 half | t74 DRY half | t75 half | t76 DRY half | t77 half   (half rate, vb 31,100-31,800)
         then the walk: t78 full (frame digests), t79 DRY (frame digests)
     In a DRY turn: no rain drops, splashes or ripples, no sea (not built, not drawn), the lamps keep their light (no fades), the
     ropes stand still, no lightning flash, no chimney smoke. Everything else is the game's own. The guards' movements after a dry
     turn may differ from a normal run (their random numbers change): planned, and the PC reference (hashref.txt) has it.
  4. The pad (pad.txt, new): every event after vb 30,500 moved 1,300 vblanks later, so Snake stands in the rain wait until vb
     31,800 and walks from 31,801 (gl48: from 30,501). Everything up to vb 30,500 is gl48's.
  5. Kept from gl48: the probe t55-t64 (half rate in t56, t58, t60, t62) and MGS2_GL_STEPHOOK. The title on the screen now says gl49
     (gl48's still said gl46).
  6. The record of timed steps (steps.csv) and the end's "deck" summary now start at vb 29,501 (the probe), where the reader uses
     them (gl48: from 24,001); the window lines still cover the whole run. This keeps the heap's room (point below).

THE COST: the code is gl48's instruction for instruction but the division checks above; 3,769 of 4,321 functions keep gl48's
address, the rest (library code) moved as one block. The cost model's cache simulation: 5,570,109 instruction misses on the deck
against gl48's 5,569,299 (+0.015 %). Memory: the heap's worst moment on the emulator has 315 KB free (gl48 91 KB; the gate is 32
KB); 0 textures refused. The witness, the black box and the crash catcher are gl48's (MGS2_WIT=1, MGS2_BBOX=2, MGS2_EXC=3).

WHAT THE RUN SHOULD SHOW (rd49pc.py prints all of it):
  - HASHES TO vb 30500 61/61 EQUAL (gl48's), HASHES AFTER vb 30500 5/5 EQUAL (gl49's own), DIGESTS and CONTENT of t78 and t79
    EQUAL, SCHEDULE CHECK none, XP DIFFERING 0.
  - PROBE (as gl48): the 10 poke lines AS THE TABLE, the WAIT WORD CHECK as the table, every turn t55-t79 in ms a PICTURE and ms a
    STEP, gl48's 4 half-rate pairs.
  - DRY: 6 "dry49 turn" lines equal to the emulator's (full-rate dry turns 4300 200 200 50, half-rate 2150 100 100 50), "DRY CHECK"
    equal, then each dry turn against its plain neighbours (3 at full rate, 3 at half rate) and a READING line for each rate.
    Expected [model, an estimate, not a result]: the dry turns save mostly MAIN-CPU work (the rain, the sea and the
    lamps are hardly in this camera's picture): at full rate the main CPU about 125 vs 143 ms a picture (-12 %), the ME 98 vs 101
    (-3 %), so a full-rate picture is held by the main CPU, about 8.0 vs 7.0 frames a second; at half rate the main CPU 83 vs 95, the
    ME 104 vs 107, so a half-rate picture is held by the ME and gains little, about 9.6 vs 9.3 frames a second. The model has been off
    by 2x on single differences; the run settles it.
  - GL49 FREEZE GUARDS AND END TEST: the title gl49; the fpu49 table: every thread's FCR31 "00000e00 > 00000000" (the exceptions off),
    the flags each thread raised (the game's own thread may show I and O, that is normal); div49 zero divisors 0; poke49 10 entries;
    END TEST: test 1 PASS, test 2 PASS, finished. In CRASH: "records in crash.txt 2: the END TEST's 2; OTHERS 0".
    (The emulator cannot run the end test: there it says SKIPPED. On your PSP it is the first time this test runs.)
  - One known line in PROBLEM COUNTERS: np6 'left' 141 at vb 29,600 (as gl48: the step that spans the switch to half rate).
  - rdbbox.py: REACHED ITS END / EXITED IN ORDER.

THE FILES OF THE RUNS BEFORE ARE KEPT, AT EVERY START (as gl44-gl48): log.txt, battery.txt, crash.txt, steps.csv and bbox.txt become
*_prev1 (and _prev1 becomes _prev2). endtest.txt is new and written again at every start. Copy all of them with the logs (PSPLink).

Files (md5 in MANIFEST.md5): EBOOT.PBP, ovl_d00t.bin, ovl_d01t.bin, ovl_init.bin, ovl_n_title.bin, ovl_r_title.bin,
ovl_r_tnk0.bin, ovl_w00a.bin, ovl_w01a.bin, mgs2.cfg, hashref.txt (gl49's), pad.txt (gl49's), rd49pc.py, rdbbox.py, this README.
The disc pack (mgs2disc.pak) and SLES_503.83 already on the stick stay as they are.

Reading the logs on the PC:   python -I rd49pc.py <LOGS\gl49>      and      python -I rdbbox.py <LOGS\gl49>   (-p1: bbox_prev1.txt)
