# gl46 on the PSP: read 2026-11-28 (run 18:05 UTC, ~32 min) [C, from the PC's report of rd46_out.txt / rdbbox_out.txt / log.txt]
- To "Press X to exit", no freeze. HASHES 62/62, DIGESTS 61/61, CONTENT 61/61 EQUAL; schedule check none.
- Black box: 1,885 records over 1,906 s, EXITED IN ORDER; write 1.31 ms (rdbbox) / 1.648 ms (rd46, 1,767 records) a second, gl44/gl45 about 19 ms
  -> 17.5 ms a second = about 0.35 ms a step back [I]; the earlier "about 1 ms a rain step" estimate was too high.
- Power: external power 0 for the first 54 s, then 1 to the end (388 lines); battery 83% -> 100%, charging. An AC-adapter run that passed.
- WITNESS SELF-TEST FAILED (verbatim, cut by the log's line length): "gl46 witness self-test on the Media Engine: FAIL: probe 0 (VRAM +00780)
  read 00000010 00000010 in the ME's view at a4000000, 3d1b8e82 c2e4717d written there by the main CPU: the ME does not see VRAM ther"
  -> the ME does not see VRAM at a4000000 (uncached KSEG1 view of physical 0x04000000); it reads 0x00000010 twice. paintings 0.
  The witness watched the whole run without harm. Next: probe other ME views of VRAM (0x44000000-style uncached, 0x04000000 plain,
  0x40000000 alias), choose the first that reads the pattern; if none, the ME cannot paint VRAM and the witness must write elsewhere.
- Speed tables (rd46_out.txt) not read yet.

## Part 1 of rd46_out.txt (HEAP to TURNS; the full file stays in LOGS\gl46 on the PC) [C]
- Heap: break's highest point 0bb0e000 at vb 536, 2,615 KB room then; textures refused 0; end 2,624 KB free in 1 block.
- Rain wait base K-N2BV, main ms a step (t54 t56 t58 t60 t62 t64, digests off): 69.25 68.60 68.36 68.41 68.90 68.66 = mean 68.70
  (not the reader's n-7 mean, which includes t66, the heavier turn). CORRECTED by part 2: the reader's means compare.
- Rain wait ALL: t53 64.35, t59 62.36, t65 64.29 (main); walk ALL t69 63.20, t71 63.86. Steady deck K-N2 about 40.0 step (ME-bound, ME 39.7-40.3; main 24.5).
- K7 t39 19.32, t19 33.60.

## Part 2 [C]
- SCHEDULE CHECK none; problem counters none; XP DIFFERING 0; native step 1 declined 0; ME loop dropped 0.
- RAIN WAIT means, main, digests off: base K-N2BV 69.34 (n 7; gl45 69.72), ALL 63.32 (n 2; gl45 63.97) = 7.9 fps; walk base 71.96 (gl45 72.31),
  ALL 63.53 (gl45 64.10). gl46 - gl45 about -0.4 to -0.65 ms a step [I, two runs] = the black box's 17.5 ms a second saved (0.35 a step).
- GL45 LEVERS again (second PSP run of the same table): rain wait ALL -6.10 (3 pairs, -6.63 .. -5.64; gl45 -5.89), F -0.68, P -1.22, S -3.32;
  walk ALL -9.08 (gl45 -8.81); deck every lever within -0.36 .. +0.28 on the steady deck. The cuts' gain is reproduced.
- OPTION B, V44 and GL45 CUTS sections byte for byte gl45's (the PC compared the text).
- Witness: opens 111, reopen closes 110, failed writes 0; self-test FAIL (above); ticks 7,066, checks 23,645, state 0, paintings 0, main-turn rests polled 122.
