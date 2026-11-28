# Half-rate game M3: running log (study and twin work only; no PSP build, no mainline change)

Task (lead, 2026-11-28): find and fix the cause of Snake's and the camera's 5-13 vb lateness on the x86 twin (M3), measure the
twin's error against the full-rate reference (Snake, camera, guards) over the deck's play stretch, write
/mnt/project-files/mgs2/plan_halfrate_deck.md. Marks: [C], [C twin], [C model], [I], UNKNOWN. Game data stays in the container.

Work folder (container only): /home/claude/hr3 (run.sh = M2's /home/claude/hr/tw/run.sh with the gl39 schedule tool copied from
main/attic/gl39/tools/sched39.py, since build_gl39 is gone; outputs in hr3/runs/<tag>/). M2's binaries are reused read-only from
/home/claude/hr/tw: boot_base (62421fda, = gl39 twin), boot_hrK (f44028f4, M1+G+C+B+L+V+K).
Error metric (M1/M2's, unchanged): 3D distance in world units between the half-rate run and the full-rate reference at the SAME
vblank (half-rate step k vs full-rate step 2k), wait word 2 from vb 30,000 on route i; worst and mean over samples every 20 vb.

## 2026-11-28 20:40 UTC: set-up
- Read: method skill, memory (halfrate-study, mainline, index), halfrate_study.md, sizing (all, §8 = M2), the private rate-site notes,
  gl45 state.md (builds now: gl45-47 trees; the twin method unchanged), M2's /home/claude/hr/state.md.
- First fact [C twin, M2's traj]: the pad presses LEFT at vb 30,501. Full rate starts moving at about 30,508 (7 steps later); the
  half-rate run at about 30,516 (7 steps later = 14 vb). So the start-up is a fixed number of STEPS, not scaled.
- Next: dense RAM dumps of the run start (A every vb, B every 2 vb) to find the step-counted words in Raiden's start-up.

## 2026-11-28 21:00 UTC: Snake's start-up found [C twin + C code]
- Dense dumps (runs ad: full rate every vb 30,496-30,532; bd: M2's boot_hrK + fix-ups every 2 vb 30,496-30,552), tools/rs.py
  (words that follow the same-STEPS timeline after the press, not the same-time one).
- The press (LEFT, pad script vb 30,501) is seen by full rate's step at 30,501 and by half rate's at 30,502 (+1 vb: pad sampling).
- Then, the same 5 STEPS in both runs before Snake's run motion is set (full rate 30,506, half rate 30,512), and his root motion
  plays at the right speed afterwards (channel time +6 a vb / +12 a 2 vb; root distance B at 30,514 = A at 30,507). So the whole
  lag (7 vb at the start) is a chain of step-quantized state transitions, not a speed:
  1. step 1: Raiden's stand handler (w00a 0x27a3f8) sees the pad direction d = |pad dir - facing| (P141ca0) > 256 / 4096,
     snaps the facing (+106) and stores a TURN WAIT of (d >> 10) + 1 = 1..3 steps in the state counter actor+0xa80 (0x27a7bc);
     here 2;
  2. steps 2-3: the wait counts down (0x27a6f0);
  3. step 4: the run handler 0x27a870 is entered (actor+0xa54);
  4. step 5: it sets the run motion (actor+0x538 motion 0x2e, time reset);
  5. step 6: the first root-motion advance moves Snake.
  At 25 Hz each of these is 2 vb, so the chain costs 6 steps = 12 vb (+1 pad) instead of 6.
- Fix batch T (tools/patch_m3.py): the turn wait ceil(n/2) at 0x27a7b8 and its twin 0x27bdb8. Saves 1 step (2 vb) here.
  The other 4 one-step transitions are the state machine's structure: at 25 Hz they cost 4 extra vb whatever the constants
  [C code for the chain; I for "unavoidable without running Raiden's act twice a step"].
- bin/boot_T (d3fb5e1d) = boot_hrK's objects with w00a_T.o. Run bT (traj every 20 vb to 30,810) started 20:58.

## 2026-11-28 21:25 UTC: T measured; Raiden's state clock (R); the step clock rejected (S); camera sway found (W)
- bT (boot_T) [C twin]: run motion set 2 vb earlier (first move at 30,512 instead of 30,514), but Snake's same-vblank error at
  30,800 only 995 -> 951 (mean 275 -> 259): he loses the time again in the first 4-6 run steps.
- Second dense compare (bTd vs ad, from the motion set) [C twin]: Raiden's act (w00a 0x2918b4) adds the PAL tick 6 to his state time
  actor+0xa58 each step (unscaled), +1 to a state step count actor+0xa60; every state entry (0x2949f0 / 0x294a9c and 3 handlers)
  sets a 4-step hold in byte actor+0xf53 (0x2717d0 counts it down); MT_ActSequence (0x3c2d88) adds its stored 6.0 per step to a
  sequence clock (0x1431010 here), not covered by M1's playback patches. Batch R = state time x2, hold 4 -> 2 (5 sites), sequence
  speed x2. bin/boot_TR (30f2b5ea) = w00a T+R + M2's ELF. Run bTR started 21:24.
- Batch S (ELF 0x13ee6c: the game's step clock GV_Time 0x1e6c34 += 2 a step) REJECTED [C twin]: within 20 vb RAM is corrupted (wait
  word 0x18db74 reads 45d2efff, the deck reloads). The step clock's parity drives double buffers [I by symptom]; it must stay +1.
- Camera sway [C code + C twin]: words in slow motion during Snake's wait include two float phases at ELF data 0x17d3a8 / 0x17d3b0
  (+0.0123 and +0.0092 a step), advanced in ELF 0x10b720 at 0x10b994 / 0x10b998 (speed from 0x17d368, constant 0x17d3bc), then
  sin() of each moves the eye. Batch W (patch_elf_m3.py): both adds done twice at half rate. Compiling nat_W.o; the control compile
  of M2's unpatched ELF header equals gen_nat_hrK.o byte for byte (tools/ccelf.sh reproduces M2's ELF object).

## 2026-11-28 21:55 UTC: R, W and X measured; Snake's and the camera's main cause is the unscaled ROTATION APPROACH [C twin]
Same-vblank error vs M2's full-rate reference A1 (route i, wait word 2 from 30,000, 40 samples 30,020-30,800), max / mean:
| run | batches | Snake | w1 | w2 | w3 | camera |
| B5 (M2 end) | M1+G+C+B+L+K + fix-ups | 995 / 275 | 2,112 / 742 | 1,023 / 333 | 1,025 / 199 | 1,198 / 432 |
| bT | + T | 951 / 259 | = | = | = | 1,116 / 416 |
| bTR | + R | = bT (hashes differ, trajectories equal) | = | = | = | = |
| bTRW | + W (camera sway) | = | = | = | = | 1,115 / 343 (0.0 until Snake moves) |
| bX | + X (rotation approach) | 452 / 122 | 2,112 / 742 | 1,023 / 333 | 1,025 / 214 | 684 / 208 |
- X: GM_ActControl (ELF 0x106d70) turns every actor's rotation (CONTROL+32 = actor+0x60) toward its target (CONTROL+40) once a step
  with ELF 0x142ca8 (unnamed, between GV_NearExp8PV and GV_NearExp16PV; not in M2's batch L). Dense dumps showed Snake's yaw and
  lean following the full-rate values STEP for step at half rate (half the turn rate in real time), so he ran off-line longer at
  every start and turn. Wrapped to run twice a step at half rate (patch_elf_m3.py batch X). Snake's error halves; the camera follows.
- What is left of Snake (about 300 units = 4 vb, flat while he runs): the pad sampling (+1 vb) and the one-step transitions of his
  state machine (detect + turn wait, state entry, motion set, first advance), each 2 vb at 25 Hz instead of 1 [C twin dense dumps:
  entry 3 vb late, first move 5 vb late before X]. These are the step quantization of a 25 Hz game, not a missing constant [I].
- bin/boot_TRWX (6401eb9e) = w00a T+R (obj/w00a_TR.o) + ELF L+K+W+X (obj/nat_WX.o). Long runs started: aL (full rate, 31,412),
  bXL (TRWX, 31,412), traj every 20 vb.

## 2026-11-28 22:20 UTC: the play stretch measured; D tried; M3 result
- Long runs, traj every 20 vb [C twin]: aL (full rate, boot_base, to 31,412; its first 41 rows equal A1's byte for byte) and bXL
  (boot_TRWX + fix-ups). bXL STOPS at vb 30,976: "missing function 242600 (left out of the reduced build)": the half-rate game
  takes a guard path the full-rate route never ran, and the twin holds only covered code. So the measurable stretch today is
  30,000-30,960 (48 samples). Coverage of the half-rate route is a milestone of the plan.
- bXL vs aL, 30,020-30,960, max / mean: Snake 505 / 173, w1 2,112 / 638, w2 1,023 / 308, w3 1,281 / 215, camera 1,560 / 285
  (the camera's 1,560 at 30,840 is Snake's turn at the 30,855 press: it follows his lag).
- Batch D (guards' walk-to-point deceleration 9.6 x4 instead of M1's x2; boot_TRDWX 04d2acdc, run bD to 30,810): w2's arrival
  overshoot 188 -> 147 units, means w1 742 -> 728, w2 333 -> 313, w3 214 -> 203, worst cases up by 44-55. Mixed: kept OUT of the
  M3 set until the counter n at 0x2294c0 is read (if n counts steps, x4 is the right factor).
- w1's error is one exact 20-vb shift from the switch on (B at 30,040 = A at 30,020 to the unit): a live timer loaded at full rate
  before the switch (the same artefact as w2/w3's fix-up). A half-rate game switched on from the boot has no such artefact.
- M3 SET = M2 + T + R + W + X (bin/boot_TRWX 6401eb9e). Rejected: S (step clock). Tentative: D.
- Next: write /mnt/project-files/mgs2/plan_halfrate_deck.md.

## 2026-11-28 22:35 UTC: Gate O check of the M3 twins; the wait-word switch proven unsafe
- Hash lines before the switch vs aL [C twin]: bT, bTR, bTRW equal at all 607 lines to vb 30,000. bX / bD / bXL (X wrap) differ at
  40 lines between vb 4,300 and 15,000 and at 23,800: the opening's in-engine cutscenes, where the GAME sets the wait word to 2,
  so HR_ON (= wait word 2) turns the wrap on there. The state re-converges (equal at every other line, equal at 30,000), so the
  post-switch comparisons stand. For the build: the switch must be its own flag, applied only when the game's wait word < 2.
- Plan written: /home/claude/hr3/plan_halfrate_deck.md -> /mnt/project-files/mgs2/plan_halfrate_deck.md (next).

## 2026-11-28 22:45 UTC: M3 DONE; plan delivered
- /mnt/project-files/mgs2/plan_halfrate_deck.md (md5 c330161f, 226 lines; read back 10 s after the copy, equal).
- Nothing running. All RAM dumps deleted (my own, by literal path). Kept in /home/claude/hr3 (container only): bin/boot_T, boot_TR,
  boot_TRW, boot_TRWX (the M3 twin), boot_TRDWX, boot_S (rejected); obj/ (w00a_T, w00a_TR, w00a_TRD, nat_W, nat_WX); gen/ headers;
  runs/*/traj.tsv + log.txt; tools/. To resume: next is plan milestone M4 (the switch as its own flag + the rate table in the
  generator), not more twin patches on hand-edited headers.
