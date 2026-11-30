# gl49 on the PSP: runs 1 and 2 read (2026-11-30)

Build gl49 (attic/gl49; harness "Build gl49"): gl48's half-rate SPEED PROBE + freeze guards (fpg49.c) + dry-deck turns + the end test.
Logs: Ffm's PC LOGS\gl49 (31 files, md5-equal to the stick; run 1 kept as *_prev1; reader outputs rd49_out.txt = run 2,
rd49_run1_out.txt = run 1, rdbbox outputs, log_lines_for_thread.txt). Marks: [C] read in the logs, [I] inferred.

## The runs

| | run 1 | run 2 |
|---|---|---|
| start | 11:37:29 UTC, launched from the PC (pclink) | ~12:13 UTC, started by Ffm from the XMB |
| power | AC adapter: external power 1, charging 1 all run (79% -> 100%) | battery: external power 0 all run (100% -> 84%) |
| heap headroom at start | 11,488 KB | 7,392 KB (the XMB-start 4 MB gap, as gl42in) |
| end | vb 32,000, black box "EXITED IN ORDER" (t 1,800 s) | vb 32,000, "EXITED IN ORDER" (t 1,892.5 s) |
| hashes to 30,500 (gl48 route) / after / digests / content | EQUAL / EQUAL / EQUAL / EQUAL | DIFFERENT from vb 24,500 / DIFFERENT / DIFFERENT / EQUAL |
| crash.txt | 0 records | 0 records |
| PSP switched off | in the END TEST (planned) | in the END TEST (planned) |

Ffm saw both as "crashed, PSP turned off". Neither stopped in the game: both passed the voiced radio-call stretch (vb 16,551-18,735,
where gl27, gl44 and gl48 froze) and every later scene [C].

## END TEST [C]

endtest.txt (run 2; run 1's was overwritten: the build keeps no endtest_prev1) holds only its start line ("started 1899 s after
power-on at the end screen (vb 32000) ... crash catcher 3b on"). fpg49.c writes a line for test 1 in every outcome (3b took it / the
instruction went through / not taken in 10 s), so NO LINE = the PSP stopped within seconds of test 1: a helper thread (priority
0x20) with the Z and V enables on doing 0.0f/0.0f (Cause 15). Test 2 (break 7) never ran.
- FACT [C]: a float exception in a thread with its enables on switches the PSP off at once, and catcher 3b (default exception
  handler; it took Cause 4 in gl4b's self-test 2026-10-28) does not see it. Same signature as the freezes: picture stops, PSP off,
  no record.
- So "no crash record" never excluded a float trap. Before gl49 every thread we create started with FCR31 0x00000e00 (O, Z, V traps
  ON); gl49's guard clears them. The game thread runs 0x01000001 (traps off) from main(); the ME sets 0x01000001 itself
  (psp/xme_me.c:132) [C code].
- What did NOT happen [C run 2]: no helper thread raised any FPU flag in 30 min (cb, diag_power, diag_low, battery, exc_writer,
  ps2rc_me_pwr, bbox, wit_tick: "flags none"); the game thread raises I, U (from vb 33) and O (from vb 5,627) all the time, with its
  traps off; 64-bit divisions by zero: 0. So nothing in these runs would have tripped a trap: the old freezes' cause stays UNKNOWN [I];
  two clean runs prove nothing yet (recent stop rate ~1 run in 3).
- Break 7 (Cause 9): whether 3b sees it is UNKNOWN. gl49 nop'd all 598 GCC checks, so our code no longer raises it.

## SPEED: the half-rate probe and the dry deck (rain wait, ms a PICTURE) [C]

Run 1 (pclink, AC, EXACT) is the reference run; run 2's waits were ~20% longer (see below).

| | run 1 | run 2 |
|---|---|---|
| full rate: wall / main / ME | 127.9 (7.82 fps) / 125.8 / 107.5 | 152.2 (6.57 fps) / 125.6 / 111.5 |
| half rate: wall / main / ME | 106.1 (9.42 fps) / 77.1 / 103.3 | 129.7 (7.71 fps) / 75.4 / 107.5 |
| ME half / full | 0.96 | 0.96 |
| dry FULL: wall dry vs plain / main / ME | 113.4 vs 129.5 (8.82 vs 7.72 fps) / 110.4 vs 127.2 (-13.2%) / 107.0 vs 110.2 (-2.9%) | 137.3 vs 154.9 / 110.9 vs 128.0 (-13.3%) / 111.4 vs 114.6 (-2.9%) |
| dry HALF: wall dry vs plain / main / ME | 112.2 vs 114.7 (8.91 vs 8.72 fps) / 68.0 vs 78.5 (-13.4%) / 110.9 vs 113.8 (-2.6%) | 137.3 vs 140.8 / 67.1 vs 77.6 (-13.5%) / 116.6 vs 119.7 (-2.5%) |

Run 2 detail [C]: main a STEP at half rate 75.05 (logic 41.43, pipe 24.56) vs full rate 62.82 (logic 36.66, pipe 19.82); at full rate
a shown step's pipe 24.2 vs an unshown one's 15.5 (0.64); logic on shown steps 34.2, unshown 39.1. ME walks a picture: H 93.0, F 96.4.
The later turns (t68-t77) are heavier on the ME than t55-t64 (+8-10 ms a picture): the scene, not the cut.
- READING: half rate takes the main CPU from ~126 to ~77 ms a picture but the ME barely moves (its work is per picture, ~104-111):
  the rain wait at half rate is ME-BOUND at ~9.4 fps [C run 1] (plan_halfrate_deck.md section 5's first case: "near 9.3").
- The dry deck (no rain acts, no sea, still ropes and lamps, no thunder or smoke; guards' own logic kept) saves 13% of the main CPU
  and 3% of the ME: the rain and sea were barely in the picture already (twin: GE lists -0.3%). Tanker-edition ceiling with today's
  ME: ~8.9 fps [C]. With the ME not limiting, the dry half-rate main CPU is 68 ms a picture = 14.7 fps, before the sound mix
  (+7.5 ms a step, unpaid) and before the five exact logic levers (~2.2 ms) [I].
- The walk (t78/t79, digests on): ME 190-195 ms a picture, main 130-146: a hint only (digests cost, one neighbour).
- gl45 levers on the deck (run 2 pairs): F -3.0 main, P -6.5, S -1.1, ALL +0.1 (noisy; scene changes inside the turns).

## RUN 2's DIFFERENCES [C]

- Hashes: equal to vb 24,000, first difference at vb 24,500 (ee 6c6e9889390d7c4b, reference e773fda25ddd3428; vfb equal 456450),
  different ever after; the frame digests differ, the pictures' CONTENT (t78, t79) is EQUAL. split.24500 (EE RAM) written on the stick.
- Waits: main and ME busy times equal run 1's, but the main CPU waits ~26 ms more a picture for the GE / ME at full rate (gew 26.6)
  and ~23 ms more at half rate: the GE side is slower in run 2 [I].
- Two causes are possible and mixed in run 2: the XMB start (4 MB less heap, other memory map) and the battery. gl42in r2 (an XMB
  start) was exact on the indoor route, so the XMB start alone is not known to break exactness [C notes].
- EE RAM at vb 24,500 [C]: split.24500 (PSP) against the twin's dump (a forced split, same keys and pad): 509 of 512 blocks of
  64 KB equal; the 3 that differ (0x1b5, 0x1d4, 0x1d5) hold DMA/VIF packet data (the draw pipeline's buffers). Game state is equal.
- CAUSE [C, log lines]: run 2 printed "the second frame memory NOT made: no memory (one frame on the GE side)" and "step 2: the
  carve after the opening needs mode 4's loop and two frame memories: none (each region 256 KB); the people stay the builder's";
  np6 records in the probe 0 (run 1: 58,920 calls, 364,650 groups). So in run 2 the game's people builder wrote its packets
  (native step 2 refused): the packet bytes differ, game state does not; and one frame memory on the GE side = the longer waits
  (ME GE waits 20-40 ms a picture in run 2, 0 in run 1). Root: the XMB start's 4 MB less (newlib's heap ends at 0b99bfff vs
  0bd9bfff: the user partition's top is 4 MB lower; CWCHEATPRX and Stargate are loaded then; cause UNKNOWN). Lowest headroom
  run 2 816 KB (without the 2 MB second frame memory) vs run 1 2,864 KB (with it): an XMB start is ~1.2 MB short even if the
  frame memory were taken first. FIX before a play build: find the 4 MB (start-up log of modules and free blocks) or trim ~1.5 MB.

## THE MEDIA ENGINE BY CHAIN (rdme49.py, run 1 = exact reference; ms a PICTURE; full output LOGS\gl49\rdme49_out.txt on the PC) [C]

Pictures counted from the ME's lists read (~50 a 100-vb turn at both rates). Run 1, rain wait:

| | plain full | plain half | dry full | dry half |
|---|---|---|---|---|
| ME busy (walks + records + lists + fills) | 107.8 | 109.6 | 107.0 | 110.9 |
| walks | 92.8 | 94.0 | 91.9 | 94.8 |
| records / frame ends and lists | 5.1 / 9.8 | 5.5 / 9.9 | 5.0 / 9.9 | 5.7 / 10.2 |
| ME idle | 22.9 | 3.4 | 9.3 | 3.9 |
| walk: chain 2 people (native step 2) | 37.0 | 37.1 | 37.7 | 39.4 |
| walk: chain 3 ship (native: 610-621 groups, ~46.5 us a group) | 29.8 | 30.2 | 30.4 | 30.3 |
| walk: chain 6 sorted prims + meshes | 13.0 | 13.0 | 12.7 | 12.3 |
| walk: chain 10 stage program (radar lines, 418 calls) | 6.6 | 6.6 | 6.6 | 6.5 |
| walk: the transfers' ends (held calls) | 2.4 | 3.2 | 2.8 | 4.4 |
| walk: chain 5 sea | 2.4 | 2.4 | 0.3 | 0.3 |
| walk: chains 0, 1, 4, 7 | 1.4 | 1.4 | 1.4 | 1.4 |

- Ship native group by stage (us, timed groups, each stage holds one clock read ~0.5 us): texture 8.7, A+D 6.3-7.0, register
  5.8, host call + GS state 5.7, GE transform + batch data 4.7-4.9, cut test 4.8, walk + pointers 4.5, transform 3.9, the rest
  ~9; sum ~54 timed = 46.5 untimed. Per-group fixed work, as gl34; gl35's keeps took only -2.5 us (the ME pays for READING the
  group's data, not for the work) [C gl35, I].
- People: 37 ms for ~317 groups a picture (~117 us a group) and NO split (the gl38 people timers only time the old path): the
  largest chain and unmeasured inside.
- The dry deck barely touches the ME (sea -2, the rest the same): the rain's ME cost was already cut (V44, gl44).
- By turn the later turns (t68-t77) are +8-10 a picture, all in chain 2 (people 36 -> 40) and the ends: the scene (Snake standing
  near the crew), not the rate.
- Run 2 the same shape, people +4-5 (the builder's packets walked instead of the native records).

## GO / NO-GO (lead, 2026-11-30 13:3x; told Ffm)
To be main-bound at half rate the ME must reach ~77 (plain) / ~68 (dry) a picture; 15 fps needs <= 66.7 on BOTH processors (ME -43,
-40%). Costed ME levers [I, history says the ME levers deliver ~0.5x of their estimates]: ship groups with their state cooked at
the stub (no re-read of the group's A+D, GS and texture data on the ME) -9..-16; radar lines (chain 10) cooked per stage -4..-5;
people: UNKNOWN until timed (37 ms, the largest); chain 6 native (design step 3) -4..-8; records/lists -3..-5. Outlook [I]: rain at
half rate ~12-14 fps, 15 with the dry deck, 20 out of reach. DECISION: GO for gl50 (ME build: ship state cooked, chain 10 cooked,
people timers; each in turns, exact); the STOP LINE is re-checked on gl50's log: if its measured ME cuts do not project the dry
half-rate deck to >= 15 fps, recommend stopping the deck at its best version.

## Other lines [C]

- fpu49: 9 threads made through the guard, 0 untracked; FCR31 at start 00000e00 for every one, 00000000 after the guard.
- poke49: 10 entries, 2 applied by fpg49 (the 8 probe pokes by boot.c), all on the table's vblanks. dry49 counters equal the
  emulator's run exactly.
- Black box: run 2 write time mean 2.98 ms, max 999 ms; wake lateness max 980 ms. Heap headroom low point ~796 KB (run 2).
- Witness: the ME cannot read VRAM (as gl47): never paints. Catcher 3b's start self-test skipped (no button), as in every run.
- Schedule check: only the known "no people records" and "P turn without a builder return" notes (as the emulator).
