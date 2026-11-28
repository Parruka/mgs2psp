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
- Read: method skill, memory (halfrate-study, mainline, index), halfrate_study.md, sizing (all, §8 = M2), rate_sites, hd_study §8,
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
