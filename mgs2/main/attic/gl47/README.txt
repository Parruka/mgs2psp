MGS2 gl47: HARNESS ONLY. ONE CHANGE: THE WITNESS'S BOOT SELF-TEST LOOKS FOR A WAY FOR THE MEDIA ENGINE TO REACH VIDEO MEMORY. THE GAME
IS gl45's / gl46's. The game, its turns, its cfg words (OPT2) and hashref.txt are gl46's (= gl45's), unchanged: the hashes, digests
and content must equal gl46's, and the speeds should be gl46's. Personal use only, do not share: it contains code built from your MGS2
disc.
2026-11-28. Build notes: mgs2/main/attic/gl47 (state.md, harness_draft.md, vram_research.md, this README).

WHY gl47. In gl46's run the witness worked (it watched all 7,066 ticks), but its self-test FAILED: the Media Engine (ME) read
00000010 00000010 where the main CPU had just written its test pattern into video memory. So the ME cannot paint "MAIN CPU STOPPED"
on the screen the way gl46 tried (through the address a4000000). gl47 tries the other ways the ME might see video memory, one after
the other, and uses the first that works. What the public sources say (vram_research.md): no published ME program writes video memory
with its own reads and writes; they go through main memory or the PSP's DMA units. So the expected answer is "none of them works";
this run turns that guess into a measured fact on your PSP.

HOW TO RUN (as gl46):
  - Run on the AC ADAPTER (the round plug), not on USB power and not on the battery alone.
  - The in-game plugin OFF.
  - The files go over the last build's folder on the stick (renamed MGS2T_gl47). The zip MGS2T_gl47.zip holds them in one folder,
    MGS2T_gl47. At the end ("Press X to exit") the build WAITS on its end screen: press X and start "PSPLink (PC control)" so the
    logs can be copied to LOGS\gl47.
  - About as long as gl46's run.
  - USE ONLY THIS mgs2.cfg WITH THIS EBOOT. It is gl46's file with two settings added (MGS2_WIT_RETRY=1, MGS2_WIT_SKIP=0); every other
    line is gl46's.

AFTER A FREEZE: as gl46. LOOK AT THE SCREEN FIRST and take a photo if it shows a red band. Then start ONLY "PSPLink (PC control)",
NEVER the game, copy the logs to LOGS\gl47, and please note the sound, the power LED, the seconds to the PSP switching off (if it did),
and whether the back was hot.

THE CHANGE: THE SELF-TEST TRIES FOUR VIEWS (the rest of the witness is gl46's: see gl46's README)
  At the ME's start (vb 99), before it does anything else, the main CPU writes a test pattern into an unused spot of video memory
  (column 480, never shown or drawn). The ME then reads that spot through four addresses in turn, safest first:
      view 0  a4000000  (gl46's; it answered 00000010 there, no fault)
      view 1  84000000  (the same memory through the ME's cache: the way the ME reaches its own memory and runs its code)
      view 2  44000000  (the main CPU's own video-memory address; the ME reaches main memory this way)
      view 3  04000000  (as view 2, through the ME's cache)
  At each view it reads ONLY the one spot first (4 words), inside a range the public notes describe as the ME's own buffers, and
  goes on to the other three test spots only if that first read was the main CPU's pattern. It writes NOTHING into video memory
  unless all four spots read the pattern; then the main CPU checks the ME's answers and a small "OK" it drew in the hidden column,
  and the witness may paint (as gl46 meant to). log.txt has one short line a view:
      gl47 witness view 0 a4000000 (kseg1, uncached): read ........ ........ ........ ........, want ........ ........ 0 0: no
  and then "gl46 witness self-test on the Media Engine: PASS through view n ..." or "FAIL: no view read the main CPU's pattern".
  (gl46's FAIL line was cut short by the build's own 160-character buffer, not by the log: the buffer is larger now.)

  WHAT IF A VIEW STOPS THE ME. Views 2 and 3 may stop the ME with a "bus error": the ME's own memory refused that kind of address in
  an earlier test on your PSP (gl16ep2, 2026-11-08), cleanly. If that happens, the ME's own fault catcher records it and halts, the
  main CPU sees the ME did not come up, writes a line
      gl47 witness: start 1 failed while the ME read view 2 (44000000): exception (Cause ... EPC ... BadVAddr ...)
  leaves that view out and starts the ME again, the same way as at every run's start (at most 4 starts, a fraction of a second each).
  That is the same recovery gl16ep2 used on your PSP after the same kind of stop. If the ME gives no answer WITHOUT a recorded
  fault (it would have hung on a read), it is not started again: the main CPU makes the picture for the whole run, as gl46 would have
  (slower, still exact, the hashes still checked). Please say so if you see "the main CPU makes the picture" in the log.
  MGS2_WIT_RETRY=0 turns the start-again off; MGS2_WIT_SKIP=<hex mask> leaves views out from the start (1 = view 0, 2 = view 1,
  4 = view 2, 8 = view 3).

  IF NO VIEW WORKS (expected): the ME still watches and records a stop in the black box (W field F, or S with the seconds), but
  cannot paint. The other ways to get its message on the screen all need a NEW hardware register write (the display controller or a
  DMA unit), which this build does NOT do; vram_research.md describes them for your decision.

  The emulator has no ME: there the loop's thread stands in and runs the same self-test over its own list (a decoy in main memory
  that must read "no", the main CPU's cached and uncached video memory). Three dev runs (never this mgs2.cfg) stopped the ticks on
  purpose and showed the band painted in both frame buffers; one of them also faked a stop on view 1, so the start-again path, the
  view left out and the paint through the next view were all exercised.

THE COST: none expected. Only the boot self-test changed (microseconds, once; a few hundred ms more if the ME has to be started
again). The game's code is gl45's / gl46's object for object (the same profile-guided build), at gl45's addresses: on the cost
model's instruction-cache simulation of both routes the code placement costs 7,837,521 instruction-fetch runs against gl46's
7,837,499 and gl45's 7,837,390 (+0.002 %) [C model sim]. The ME's poll in the main CPU's turns and the black box are gl46's (black box
on the emulator 1.02 ms a second, as gl46's). Memory: the build's image is 16 KB larger than gl46's (the self-test's code and the
placement pads), so the heap's worst moment on the emulator has 90 KB free (gl46 106 KB; the gate is 32 KB) and 0 textures refused.

WHAT THE RUN SHOULD SHOW (rd47pc.py prints all of it):
  - HASHES 62/62, DIGESTS and CONTENT EQUAL, SCHEDULE CHECK none, PROBLEM COUNTERS none, XP DIFFERING 0: all as gl46.
  - The section GL46 / GL47 WITNESS AND BLACK BOX: the four view lines, any "start failed" line, the self-test's PASS or FAIL, the
    view used, the witness's line at the end ("state 0": no stop seen).
  - rdbbox.py: REACHED ITS END / EXITED IN ORDER.
  - Turn speeds as gl46's.

THE FILES OF THE RUNS BEFORE ARE KEPT, AT EVERY START (as gl44-gl46): log.txt, battery.txt, crash.txt, steps.csv and bbox.txt become
*_prev1 (and _prev1 becomes _prev2). Copy all of them with the logs (PSPLink).

Files (md5 in MANIFEST.md5): EBOOT.PBP, ovl_d00t.bin, ovl_d01t.bin, ovl_init.bin, ovl_n_title.bin, ovl_r_title.bin,
ovl_r_tnk0.bin, ovl_w00a.bin, ovl_w01a.bin, mgs2.cfg, hashref.txt (gl45's), pad.txt, rd47pc.py, rdbbox.py, this README. The disc
pack (mgs2disc.pak) and SLES_503.83 already on the stick stay as they are.

Reading the logs on the PC:   python -I rd47pc.py <LOGS\gl47>      and      python -I rdbbox.py <LOGS\gl47>   (-p1: bbox_prev1.txt)
