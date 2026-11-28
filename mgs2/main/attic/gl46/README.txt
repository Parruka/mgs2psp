MGS2 gl46: HARNESS ONLY. TWO CHANGES AROUND THE RANDOM FREEZE; THE GAME IS gl45's. (1) The Media Engine (the PSP's second CPU)
watches the main CPU and, if the main CPU stops, paints what it saw over the top of the picture. (2) The black box (bbox.txt) is
written a cheaper way. The game, its turns, its cfg words (OPT2) and hashref.txt are gl45's, unchanged: the hashes, digests and
content must equal gl45's, and the speeds should be gl45's. Personal use only, do not share: it contains code built from your MGS2
disc.
2026-11-28. Build notes: mgs2/main/attic/gl46 (state.md, harness_draft.md, this README).

HOW TO RUN (as gl45):
  - Run on the AC ADAPTER (the round plug), not on USB power and not on the battery alone.
  - The in-game plugin OFF.
  - The files go over the last build's folder on the stick (renamed MGS2T_gl46). At the end ("Press X to exit") the build WAITS
    on its end screen: press X and start "PSPLink (PC control)" so the logs can be copied to LOGS\gl46.
  - About as long as gl45's run.
  - USE ONLY THIS mgs2.cfg WITH THIS EBOOT. It is gl45's file with three settings added or changed (MGS2_WIT=1, MGS2_BBOX=2,
    MGS2_BBOX_REOPEN=16); every other line is gl45's.

AFTER A FREEZE: LOOK AT THE SCREEN FIRST, before anything else, and take a photo of it with your phone if it shows a red band
(below). Then, as before: start ONLY "PSPLink (PC control)", NEVER the game, copy the logs to LOGS\gl46, and please note the sound
(stopped / playing on / buzzing), the power LED (steady / blinking / off), the seconds from the freeze to the PSP switching off (if
it did), and whether the back was hot.

1. THE MEDIA ENGINE AS A WITNESS (new in gl46; MGS2_WIT=1)
  What it is. A small thread on the main CPU, above the game's priority, "ticks" a shared counter 4 times a second and leaves beside
  it what the game is doing (the phase tag, the game's vblank, the picture loop's place word, which frame buffer is shown). The ME
  checks that counter: in its own turns while it waits, and in the main CPU's turns once a millisecond (it used to sleep there in
  HALT; see "The cost" below). If the counter has not moved for 2 seconds and the run is not on its end screen, the ME decides the
  main CPU has stopped and paints, into the top of the picture (both frame buffers), in big white letters on a dark red band:
      MAIN CPU STOPPED
      PH <phase tag> VB <the game's vblank at the last tick>
      PL <place word> ME <the picture loop's ME heartbeat at the stop>
      S <seconds since the last tick> HB <the witness's own count, growing while the ME is alive>
  It repaints every half second and keeps the band there (S and HB go up while the ME still runs).
  How to read a freeze with it:
    - THE RED BAND IS THERE, S and HB go up: the main CPU stopped but the ME (and the memory and the screen) kept running. A
      stuck main CPU, not a whole-chip stop. PH / VB / PL say where it stopped.
    - The red band is there but frozen (S and HB do not change): the ME saw the stop, then stopped too.
    - NO red band, the picture just frozen: the whole chip (or the display, or the memory both CPUs use) stopped at once, or the
      ME's self-test failed (log.txt says which; see below), or the freeze came in the first 2 seconds of it.
    - The band also shows if the main CPU is only held for more than 2 seconds and then goes on (S stops, the game moves again):
      the ME stops painting when the ticks come back and the game's next pictures cover the band; log.txt's "gl46 witness:"
      line at the end counts it ("ticks back after a stop"), and the black box's W field shows S for those seconds.
  THE BOOT SELF-TEST. When the ME starts (vb 99, the picture loop's start), before it does anything else, the main CPU writes a
  test pattern into four unused spots of video memory (column 480, right of the screen, never shown or drawn) and asks the ME
  to read them. Only if the ME reads the main CPU's exact pattern does it write its answers there, and the main CPU then checks the
  answers and a small "OK" mark the ME drew in the same hidden column. log.txt then has:
      gl46 witness self-test on the Media Engine: PASS: ...
  With FAIL the ME never paints (it still watches; the black box's W field says F). Why a test: from what is public about the ME,
  the addresses where the main CPU sees video memory may be the ME's own private memory and registers on the ME's side; so the
  ME first only READS, at one spot, and writes nothing there unless that spot holds the main CPU's pattern. Whether the ME sees
  video memory at all has never been tried on this PSP: this run is the first test (UNKNOWN until then).
  If the ME does not start at all (log.txt: "me picture loop (gl19): the loop's shared words after a failed start"), the
  picture loop runs as a thread on the main CPU instead (slower), the game still runs and the hashes are still checked: please say
  so, it would mean the self-test hurt the ME's start (the self-test runs before the ME reports itself started).
  The emulator has no ME: there the loop's thread is the stand-in and the self-test runs on the main CPU. A dev switch (never in
  this mgs2.cfg) stopped the ticks on purpose on the emulator twice, in an ME turn and in a main turn: both times the band was
  painted in both frame buffers with the right numbers.

2. THE CHEAPER BLACK BOX (MGS2_BBOX=2; gl44 / gl45 used 1)
  The same file, bbox.txt (3,600 records of 128 bytes, one a second, made at full size at the start), the same fields, the same
  reader (rdbbox.py, updated). gl44's way opened, sought, wrote and closed the file every second: 18.84 ms a second on the PSP
  (gl44's log), about 1 ms of each rain step. gl46 keeps the file open and writes one aligned 512-byte block (4 records) a second;
  it closes and opens the file again every 16 records (so the file system's own records are brought up to date at least every 16
  seconds) and closes it after the exit record, as before. Each record now ends with "W" and one letter, the witness:
      w the ME watching   t the stand-in watching (emulator)   F watching, self-test failed   S it found a stop   - off
  Cost on the emulator [C emu]: 0.91 ms a second (mean over 1,115 records, max 19.13 ms; gl45 max 27.34; the package as delivered;
  0.97-1.02 in the three test runs), against gl45's 13.00 ms on the same emulator (gl45 package, same route): about 14 times
  cheaper. The opens and closes every 16 seconds are in that mean. gl44's way cost 18.84 ms on the PSP; gl46's
  figure there is UNKNOWN until this run (log.txt "gl46 black box ... write time"; rd46pc.py prints it).

THE COST (what to expect of the speed):
  - The game's code is gl45's object for object (the same profile-guided build), placed at gl45's addresses: on the cost model's
    instruction-cache simulation of both routes the code placement costs 7,837,499 instruction-fetch runs against gl45's 7,837,390
    (+0.001 %): the same [C model sim].
  - The cost model [C model, ms a PSP step, main CPU], the same 16 windows as gl45's (8 rain-wait turns t50-t57, 8 steady-deck
    turns t22-t29), gl46 minus gl45 per window: mean -0.01 ms, every window within -0.24 .. +0.27 (base turns t50 -0.04, t52
    -0.23, t54 +0.27, t56 -0.05, t22 -0.05, t24 +0.06, t26 -0.22, t28 +0.18); the ME side -0.05. That is noise: no slower. (The
    model runs on the emulator, which has no ME: it includes the tick thread and the stand-in watcher, not the ME's poll.)
  - The ME in the main CPU's turns: it now spins on its own clock and looks at four shared words once a millisecond instead of
    sleeping in HALT. Expected effect on the main CPU's speed: none measurable [I: 4 uncached reads a millisecond]. BUT the ME is
    busy where it slept: the PSP draws a little more power in the main turns, and log.txt's "gl28 me rest" lines show no rests
    (the switches as "awake") while the witness is armed. That is expected, not a fault. If the freezes have to do with power or
    heat, this could change how often they come; say so if they become more or less frequent.
  - The tick thread: 4 short wake-ups a second (each reads and writes a few words).

WHAT THE RUN SHOULD SHOW (rd46pc.py prints all of it):
  - HASHES 62/62, DIGESTS and CONTENT EQUAL, SCHEDULE CHECK none, PROBLEM COUNTERS none, XP DIFFERING 0: all as gl45.
  - "gl46 witness self-test on the Media Engine: PASS" (or FAIL with the values it read: please send the log either way).
  - The section GL46 WITNESS AND BLACK BOX: the witness's line at the end ("state 0": no stop seen; the main-turn rests polled),
    the black box's write time on the PSP.
  - rdbbox.py: REACHED ITS END / EXITED IN ORDER, and the W field 'w' in the records.
  - Turn speeds as gl45's (rain wait K-N2BV about 70 ms a step, 7.1 fps; steady deck K-N2R about 22 ms).

THE FILES OF THE RUNS BEFORE ARE KEPT, AT EVERY START (as gl44 / gl45): log.txt, battery.txt, crash.txt, steps.csv and bbox.txt
become *_prev1 (and _prev1 becomes _prev2). Copy all of them with the logs (PSPLink).

Files (md5 in MANIFEST.md5): EBOOT.PBP, ovl_d00t.bin, ovl_d01t.bin, ovl_init.bin, ovl_n_title.bin, ovl_r_title.bin,
ovl_r_tnk0.bin, ovl_w00a.bin, ovl_w01a.bin, mgs2.cfg, hashref.txt (gl45's), pad.txt, rd46pc.py, rdbbox.py, this README. The disc
pack (mgs2disc.pak) and SLES_503.83 already on the stick stay as they are.

Reading the logs on the PC:   python -I rd46pc.py <LOGS\gl46>      and      python -I rdbbox.py <LOGS\gl46>   (-p1: bbox_prev1.txt)
