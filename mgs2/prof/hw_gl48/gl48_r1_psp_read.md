# gl48 run 1 on the PSP (2026-11-30 01:41:52 UTC): FROZE then switched off before the probe

Source: LOGS\gl48 on Ffm's PC (10 files, md5-checked against the stick), rd48pc.py and rdbbox.py run there; outputs
LOGS\gl48\rd48_out.txt and rdbbox_out.txt. Plugin OFF. Power: USB charge only (Ffm 02:03 "it was not in the ac adapter";
battery.txt: external power 0 the whole run, charging 1 from t 35 s, 63% 4032 mV -> 78% 4080 mV, 20 C, 333/166 MHz).

- STOP [C]: black box last record seq 949, t 972.5 s, vb 18,735, phase GS00 (the GS walk); the two before MW08 (vb 18,700),
  LG00 (18,717). rdbbox CASE: both end in the same second, the game thread's counter moved to the last record = whole chip stopped.
  Last disc read sector 0x1a6dc5, 16 sectors: VOX.DAT (a radio call's voice). Witness F (watching, self-test failed: never paints).
  Black box write 1.01 ms mean, max 19.
- log.txt stops mid-run (no END / BATTERY summary); last window vb 18,700: 38.26 ms a step (logic 11.96, pipe 6.21, IOP+sound 2.45,
  GS walk 4.20, GE wait 13.28). crash.txt: only its 3 start lines, NO crash record.
- crash.txt / log.txt: "crash catcher: self-test skipped (no answer in 15 s)": the same in every PSP run since gl8 (the self-test waits for a button: "O" or no answer); not new.
- HASHES: 37 lines vb 500-18,500, each equal to hashref.txt by vblank (the reader says DIFFERENT only because 59 were expected).
- Probe: not reached (no poke lines; the probe starts at vb 29,500). No speed numbers.
- Freeze tally: third stop in the voiced Tanker stretch (gl27 r1 vb 16,551 in a codec call, gl44 r1 vb 17,843, gl48 r1 vb 18,735).
- Ffm went to bed after the read (02:06); the screen / sound / LED / switch-off-time answers are still owed.
