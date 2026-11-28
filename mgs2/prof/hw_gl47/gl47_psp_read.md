# gl47 on the PSP: read 2026-11-28 (run 20:29 UTC) [C, from the PC's report of log.txt / rd47_out.txt / rdbbox_out.txt]
- Reached "Press X to exit" (7,386 lines); black box EXITED IN ORDER; no freeze. 60 files in LOGS\gl47, 60/60 md5 equal to the stick.
  No *_prev* files (the in-place update had removed gl46's run files).
- WITNESS: every view of VRAM read 00000010 x4 at +0x780 where the main CPU wrote 3d1acdca c2e53235:
  view 0 a4000000 (kseg1 uncached), 1 84000000 (kseg0 cached), 2 44000000 (user uncached), 3 04000000 (user cached): no, no, no, no.
  Exceptions on views 0 (no fault at any view); ME started once; paintings 0; ticks 7,071, checks 23,624, state 0.
  CONCLUSION [C]: the Media Engine does not see VRAM at physical 0x04000000 through any segment; it reads its own media-unit window
  there (0x00000010), as the research (main/attic/gl47/vram_research.md) expected. LEAD DECISION (2026-11-28 19:46): witness PARKED;
  the cheap black box (mode 2) stays. A screen at a stop would need a display-register write (0xBC800100): not done, owner's word first.
## rd47_out.txt (part 2) [C]
- Heap: break's highest point 0bb12000 at vb 536, 2,599 KB room then (gl46 2,615: the 16 KB larger image); textures refused 0.
- Rain wait means, main, digests off: base K-N2BV 69.24 (n 7; gl46 69.34), ALL 63.27 (n 2; gl46 63.32) = 7.9 fps; walk base 71.88, ALL 63.45.
  GL45 LEVERS third run: rain wait ALL -6.06 (3 pairs, -6.60 .. -5.56), F -0.53, P -1.29, S -3.59; walk ALL -9.11. Steady deck 40.0-40.9 (ME-bound).
- Schedule check none; problem counters none; XP DIFFERING 0; OPTION B / V44 / GL45 CUTS sections byte for byte gl46's.
- Black box mode 2: 111 opens, 0 failed writes, write 1.637 ms a second. Battery 90% -> 98%, external power 1 at the end (charging).
## Part 3 [C]
- HASHES 62 EQUAL (a628149c02ac), DIGESTS, CONTENT EQUAL. rdbbox: 1,775 records, EXITED IN ORDER, write mean 1.32 ms (max 66).
- Power: battery alone t 0-1438 s (90% -> 87%), then the AC adapter (external power 1, charging) to the end (98%). Clock 333 / bus 166 all run.
