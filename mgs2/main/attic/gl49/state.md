# gl49 state (gl48 + FREEZE GUARDS + a DRY-DECK TURN set; agent build, NOT delivered)

## 0 2026-11-30 02:35 UTC: set-up and design
- Task (lead): gl49 = gl48 + (1) freeze guards (nfs_psp_study.md section 2): every thread we create with the FPU exception enables
  off, no zero-division trap in our code and libgcc's 64-bit division, an end-of-run self-test of catcher 3b for causes 9 and 15 (no
  button, after every file is closed, own cfg key); (2) dry-deck turns after gl48's probe (no rain, no sea, still ropes, fixed lamps,
  no trail, no thunder / smoke) at full and half rate, both processors timed; (3) gl48's probe and MGS2_GL_STEPHOOK unchanged, the
  on-screen title fixed (said gl46).  Gates as gl48.  Read: gl48 state / README / harness_draft, gl48_r1_psp_read.md (the lead's note:
  the start self-test was skipped in every run since gl8 because it waits for a button; the freeze at vb 18,735 left no END line, so the
  FPU flags go in log.txt every window, not only at the end).
- Tree /home/claude/t49 (= t48), build folder /home/claude/main/build_gl49 (m/ links to t49; scripts as gl48's).
- ROUTE [C twin, gl48's twin tw2 + the sch48s keys]: gl48 stops at vb 30,895 (missing function 242600) after Snake starts walking
  (pad event at 30,501).  With every pad event after vb 30,500 moved 1,300 vblanks later (pad/pad_s1300.txt; first moved event
  30,501 -> 31,801) the hash lines to 30,500 are gl48's byte for byte (613 of 613) and the twin runs to vb 32,057 (the same missing
  function).  So Snake keeps standing in the rain wait to 31,800: room for 13 dry-stretch turns in the same scene as the probe.
- DESIGN, freeze guards (all as link-time wraps in ONE new object psp/fpg49.c, linked after the other objects, no change to gl48's
  objects except the division-check patch below; gl48's code order and addresses kept):
  a. __wrap_sceKernelCreateThread: each thread starts in a trampoline that clears FCR31 bits 7-17 (enables, cause) and keeps rounding,
     FS and flags; crt0's main thread too (main() then sets 0x01000001 as before).  Flags sampled per thread in wraps of
     sceKernelDelayThread / WaitSema / SleepThread(CB) (slot by stack range); a 'fpu49' line in log.txt before each window's commit when
     anything changed; the table at the end (wit_report wrap).  The game thread and me_pic are read only (the runtime's VU code reads the
     overflow flag: runtime/vu0.h VU_MO_); the others' flags are counted and cleared at each sample.
  b. Division: GCC's check is 'bnez rt; div; break 7' (2 extra words a division).  Recompiling with -mno-check-zero-division moves every
     function after the first division (gl48's lesson: a 300-byte shift cost +11% model I-misses).  Planned instead: the same effect at
     gl48's layout, every check's 'break 7' turned into 'nop' in the objects before the link (a zero divisor then gives the divide unit's
     value, no trap: what -mno-check-zero-division gives), each patched word checked to be GCC's pattern.  To be compared with a
     -mno-check-zero-division compile by the model's I-misses if time allows.  Game code: the generator guards every integer division
     (recomp.py: b == 0 -> the R5900's result), so its checks are dead code.  libgcc: __udivdi3 / __umoddi3 trap on a zero divisor
     (break 7); wrapped (count, caller, all-ones / the dividend as the result); __divdi3 / __moddi3 are not linked (no caller).
  c. End self-test, key MGS2_ENDTEST=1: in the end screen's first pad read (no button), after the black box's last record and every
     file closed: a helper thread with the Z and V enables on does 0.0f/0.0f (cause 15), then a second one 'break 7' (cause 9); for each,
     endtest.txt says whether catcher 3b took it (mgs2_exc_taken, the record's cause and EPC, the thread's state).  Only with MGS2_EXC=3
     and the system's sleep found (never on the emulator).  A note in green under each red record says it is the planned end test.
- DESIGN, dry turns: g_half bits from 0x20 (0x10 stays the twin's no-op bit): 0x20 ropes never, 0x40 lamps never, 0x80 sea (wave,
  wave2 never; the sea builder 0x13bf78 returns at entry on every step: weak-symbol wrapper as P1214a0's), 0x100 rain (body_sph,
  d_splash_camera, d_splash_motion, d_splash_parts_slow, ripple, rain_gas_pers, rain_cm, ft_splsh never; the drop sheets' near calls
  left out of the picture), 0x200 weather (thund_flash, chim_smo never).  rain.c, line_sph (V44), d_splash_floor / fall (B43) and
  charaspread (G0C) keep their dice-keeping forms (already on in every 'L' turn).  The acts skipped have no dice-keeping form: the
  guards' dice CHANGE in dry turns (the twin's hashref carries it).  Words: plain 'b', dry 'b' + 3e0 = 3eb.

## 1 2026-11-30 03:17 UTC: built; twin read; emulator gates running
- Objects (build_gl49/mku49.sh -> u49): gl48's u + main_psp.o recompiled with the title "MGS2 harness gl49" (code word for word
  gl48's, 2 string lines differ) + fpg49.o (psp/fpg49.c, -Os -mno-check-zero-division, .rodata renamed .data.fpg49r so gl48's .rodata
  and .data offsets hold) + gen.o's P13bf78 made weak (P13bf78_orig at its place) + tools/nobrk49.py over the other 55 objects: 598
  'bne; div; break 7' checks found, 598 patched to nop, 0 left [C].  No -mno-check-zero-division recompile: the patch gives its effect
  at gl48's layout.
- Final link (fl49.sh, gl48's order build_gl46/ord/s2q, pads by padfit42 vs gl45's ELF: RO_PAD 0x1e39 ME_PRE 0xd40 ME_PAD 0x1580 XL_PAD
  0x210 END_PAD 0x1940) [C]: EBOOT 6017fa13 (4,594,948 bytes); linked twice, 10 of 10 files byte-equal; padfit on the final: .rodata
  +0, .data -0xa50, .bss head +0, every .me_bss group at 0 (as gl48's); 3,769 of 4,321 main-ELF functions at gl48's address, 551
  moved +0x197c (newlib / libgcc after fpg49.o), P13bf78 now the wrapper (the original at gl48's 0x08980ae0); overlays: 6,719 / 6,513
  functions moved +0x2000 (same mod 0x2000); 23 wraps resolved, 0 undefined; imports 134 / 134, 0 differences; ME checks PASS.
  Control: the same relink with W49=0, gl48's u and title gives gl48's EBOOT 29e1f286 and overlays byte for byte.
- Model [C model, rt_new49.sh]: I-misses deck 5,570,109 (gl48 5,569,299: +810, +0.015 %), w01a 2,268,272 (= gl48's).  It does not
  see the wrappers' own instructions (a few per act call, per blocking call, per 64-bit division).
- Twin (build_gl49/tw, tw49.sh: gl48's tw2 objects + boot_x86.c ee_poke 32 entries + dry49_x86.o + gen.o P13bf78 weak; binary
  87e44838) [C twin]: c48 (gl48's keys, the shifted pad) = gl48's twin x1300 byte for byte (the twin change is state-neutral);
  sch49 = the delivery keys: lines to 30,500 = gl48's, from 30,600 its own (cfg/hashref_gl49.txt a177c93d); h049 (fh0's keys).
  Two runs of each arm gave the same hashref byte for byte.
- ROUTE [C twin]: the delivery keys run to vb 32,027 (x1300: 32,057), the same missing function 242600; disc reads, stage loads and
  pad lines equal to x1300's; so the run's 32,000 is reached.  A study arm with the sea's cut ONLY (sea1) stops at 31,804 ('missing
  function 317e58'): the route is fragile to the dice; the delivery keys pass.
- DRY COUNTERS [C twin, sch49]: sea builder 2 calls a step, 1,100 returned at entry (= 550 dry steps x 2); acts skipped exactly in the
  dry steps (wave, wave2, ripple, rain_cm ... 550 each, fade_lgt 11,000 = 20 a step, c_light 2,200, bonbori_red 1,650, ropes 1,100);
  near sheet blocks left out 350; name misses 0.  Every other act's calls equal x1300's minus the half-rate turns' steps.
- PICTURE [C twin, every-frame digests sch49d / sea1 / nsea]: a dry turn's GE list is only ~0.3 % smaller than its plain neighbours'
  (t64 21,021 words a frame, t65 dry 20,955, t66 20,648); the sea's cut alone changes ~0.2 %: the sea is not in this camera's picture
  to begin with (its builder runs, 2 calls a step, and is cut; the rain was already out of 'L' turns' pictures but the near sheets).
  So the dry turns measure mostly MAIN-CPU work (the acts and the builder), little picture work.
- cfg/mgs2_gl49.cfg 785efd2e (tools/mkcfg49.py: gl48's + header; vblanks 32000; 8 cycles to 80 turns; MGS2_POKE 10 entries; SHOT
  ..29502,31850,31950; LIVE 31800:32000:25:8; DIG 29490:32000; MGS2_ENDTEST=1); 57 MGS2_ keys + 3 set by main_psp.c = 60 of env_set's
  64.  cfg_emu (mkemu49.py): xpchk, h1, h0.  pk49 (pk49.sh): EBOOT + 8 overlays + pad_s1300 + cfg + hashref.
- Running 03:16: fin49d.sh ab (emulator f2, f3, fh1, fh0 at once).

## 2 2026-11-30 03:55 UTC: FINAL (package ready, NOT delivered); section 1's link values are superseded here
- Final link (fl49.sh; v1/ holds the first link): EBOOT 5c1543dd (4,595,076 bytes); pads RO_PAD 0x1d59 ME_PRE 0xd00 ME_PAD 0x1580
  XL_PAD 0x210 END_PAD 0x1940; linked twice, 10 of 10 files byte-equal; padfit: .rodata +0, .data -0xa50, .bss head +0, .me_bss groups
  0; 3,769 of 4,321 functions at gl48's address, 551 library functions +0x1a5c, P13bf78 = the wrapper (the original at gl48's
  0x08980ae0); overlays +0x2000; 23 wraps, 0 undefined; imports 134 / 134; ME checks PASS.  Model I-misses [C model] deck 5,570,109
  (gl48 5,569,299, +0.015 %), w01a 2,268,272 (= gl48's).  Overlays: d00t f717921a d01t fda6dd3d init ed358f1b n_title 3d734857
  r_title 16e2d645 r_tnk0 b292f60b w00a 52b40993 w01a a98ad8db.
- Division checks [C]: nobrk49 598 of 598 patched (game code 450: gen 91, w00a 111, w01a 171, d00t 35, d01t 33, n_title 9; our C
  148: boot_rt 42, iop_main 29, xl_psp 21, spu2_lite 13, ge_* 30, bbox 8, hwprobe 3, wit 2).  The generated headers (wgh/gen_elf.h,
  gen44 w00a, wg d00t d01t w01a, gen/WP n_title): every integer division (631 + n_title's 35, DIV and DIV1) sits under the generator's
  'if (b == 0)'; 0 integer / or % with a non-literal divisor outside it.  So the game code's checks were dead code.
  -mno-check-zero-division test (ge_xlate, ge_gsup2 with gl48's PGO flags): 106 of 113 functions equal but for the checks, 7 differ
  (GCC picks a real div for some divisions by 128 once the check is gone); branch counts differ by the checks only.
- HEAP: with deck 24000 the route's worst moment had 15 KB of room [C emu] (gate 32 KB; gl48 91 KB): main_psp.c mallocs the steps.csv
  record (vblanks - deck rows, 56 B each) at vb 0: 8,000 rows vs gl48's 6,800.  Fixed by cfg only: 'deck 29500' (mkcfg49.py; the
  reader's PROBE and DRY sections use steps.csv rows from 29,501 only; deck only feeds the end's deck summary and steps.csv; window lines
  unchanged; no game state).  Now 315 KB at the worst moment (vb 536), 0 textures refused.  The deck-24000 gate runs: v2_deck24000/.
- cfg a22863fe (57 MGS2_ keys), cfg_emu xpchk 616d46f3 h1 66915b2a h0 a1592247, hashref a177c93d, pad 16bd2910.
- GATES [C emu] (fin49d.sh ab 03:38-03:46, fin49e.sh): f2 f3 fh1 fh0 66/66 hash lines 0 differ (to 30,500 = hashref_gl48; fh0 =
  h049); every line to 30,500 = gl48's runs (fh1: 810 frame-digest lines differ by the malloc'd address the cfg moves, lists and
  content equal); digests vs the twin: 0 differing non-native frames, content differs 0 but frame 26007 (gl48's known one); fh1 vs fh0
  0; turnchk49 PASS f2 f3 fh1; SCHEDULE CHECK none; XP DIFFERING 0 (1,212 compared); pokes 10 as the table, WAIT WORD CHECK as the
  table; dry49 turn lines F 4300/200/200/50, H 2150/100/100/50, end line sea 11,332 calls / 1,098 returned, sheets 350, name misses 0
  (the twin: 11,386 / 1,100: the PSP stops at 32,000, one dry step fewer); fpu49 9 threads 00000e00 > 00000000, flags none (the
  emulator); div49 0; poke49 10 / 2; end test SKIPPED (3b off on the emulator); title gl49; rdbbox REACHED ITS END; heap 315 KB.
- MODEL [C model] (model49.sh d1 d2, score49.py; the runs' hashes 0 differ): dry vs plain, ms a picture: full rate main 125.2 / 142.7
  (0.877; game 55.0 / 62.7), ME 97.8 / 100.9 (0.970), main-bound 8.0 vs 7.0 fps; half rate main 83.4 / 94.9 (0.879), ME 104.4 / 107.2
  (0.974), ME-bound 9.6 vs 9.3 fps.  PSP factor x0.87 [I].  Emulator (a check, not a speed): F main -14.3 %, ME -3.3 %; H main
  -15.5 %, ME -2.5 %.
- Reader: rd49pc.py (mkpc49 on emu_f2; c2b525c7): the DRY section's regex group count fixed; CRASH now counts crash.txt's records
  as the END TEST's (saved after endtest.txt's start time) or OTHERS; END TEST PASS / FAIL / NOT RUN logic tested on a made-up folder.
- PACKAGE: build_gl49/deliver (16 files; MANIFEST.md5 6bef6b65, README.txt 657917b6) and MGS2T_gl49.zip (ad2af1fd; 16 entries,
  all under MGS2T_gl49/, no SLES_503.83 or mgs2disc.pak).  Notes: README.txt, MANIFEST_gl49.md5, harness_draft.md, src/, scripts/.
- OPEN: the end test and the FPU flags are first seen on the PSP; if 3b misses an exception the PSP stops at the end screen (README);
  the deck summary covers t55-t79 only; the route is fragile to the dice past the probe (sea-only arm: 31,804); 242600 past 32,027.
