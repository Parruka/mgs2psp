# DEVIATIONS.md entry draft for gl45's cuts: for the lead to place; NOT in DEVIATIONS.md

Three cuts, two entries. **F needs no entry**: it is a runtime fast path under the STRICT standard (with F on from the boot the x86
twin's hash file is gl44's byte for byte over route i to vb 37,800: the EE state hash, the IOP hash, the dense VU hashes; pictures,
seed log and act log identical; `boot/f45_spr.h`, `OPT2_F45`, MGS2_OPT2 bit 23). The same holds for P's part b alone (`OPT2_P45B`,
bit 25: another checksum inside the native people's reuse check; hash file byte for byte gl44's). The entries below are P's part a and
S, whose proof is E5's ("Exact skips (not deviations)"): every load the game makes outside the draw pipeline is at the same address
in every vblank, with the same bytes except leftovers no code acts on, and the virtual time, the sound state and every picture are
equal. Suggested place: section E5, two more bullets beside G0H, H3, NBS, G0C, H3R, G0R and V44.

Wording note for E5 as a whole: the hash line's `vfb` field is the count of VFPU group fallbacks (MGS2_VFPU_STAT), not a
frame-buffer hash (gl44's README and the V44 bullet call it "frame-buffer hashes"). It is equal in all arms here too; the picture
proof is the live lines, the digest (frame) lines and the content lines.

- **P45: the old people builder returns at once on unshown steps of native-people turns; the reuse check's cheaper sums (`OPT2_P45A`,
  `OPT2_P45B`, MGS2_OPT2 bits 24, 25 = 0x03000000; t45/boot/np6_stub.h `np6_lite_skip`, t45/boot/nge_stub.h `n6_csum2`; built and
  gated in attic/gl45).**
  - **What:**
    - a (bit 24): P12e8b8 (the game's people builder) is already stubbed on every FULL pipeline call of a turn whose people are
      native (rt_nat_p06, arm 3). On a REDUCED call (`g_dg_lite`: the step's picture is not shown, the game's clock is stopped,
      `g_zt`) it still ran and built packets for a picture that is never shown. With the bit on, a reduced call returns at once when the call's arm is 3
      by the rule rt_nat_p06 uses for a full call (the turn's digit, the arrays there, the people's start reached; decided once per
      pipeline call). Nothing is recorded and nothing of the game's is written; the game's own memo (the template words, SPR 0xd2c)
      stays as the set-up left it, as on a stubbed full call. With the arm not 3 the builder runs as before (counted).
    - b (bit 25): n6_same compares a second checksum kept from each entry's cook (n6_cs2: over the same words in the same runs, s0 =
      the words' sum, s1 = the sum of s0 after each word) instead of n6_csum's sum and rotate-xor. Both are kept per entry, so the bit
      can change from turn to turn. Not a skip: a different detector of "the mesh's data changed"; on the route it decides the same
      in every call (reused, cooked and re-cooked counts equal; hash file byte for byte gl44's with b alone).
    - c (cfg): MGS2_NGE_HPROBE=0, gl42's timing probe of the reuse check off (two timer reads a people call less).
  - **Impact [C twin, x86 twin of gl45, route i to vb 37,800]:**
    - Screening, each part alone on from the boot on gl44's table: b: hash file = hashref_gl44 byte for byte. a: EE state hash differs
      (133 of 685 lines), IOP hash equal at all 685; xlive 37,800 / digest 14,203 / content 14,203 lines equal; seed log (sv 27,764,
      sd 98,024, st 12,310) and act log (13,059 passes) identical; read hash: counts AND values equal in all 37,799 vblanks (no load
      outside the pipeline reads anything the builder's reduced run wrote).
    - Final table (arms never / in its turns / every word): seed and act logs identical, IOP hash and all pictures equal; read hash
      0 differing vblanks in P's own rain turn t55 (the differing vblanks of the other arms are S's, below).
    - State hash differs by design: the reduced builder's packets and its book-keeping in the packet area: of a picture that is never shown, and no load outside the pipeline reads them.
    - Counters: rain turns 2,200-3,100 builder calls returned a turn; steady deck 50 a turn; t0-t72 on the emulator 14,759 builder calls returned, 0 run on a reduced call.
  - **Impact [C emu]:** gl45's final build on the emulator: 62 of 62 hashes = hashref_gl45; the content of the 61 digest frames (t67
    base, t73 ALL) = the twin's; XP check in every plan: 120,645 compared, DIFFERING 0; the "g45 turn" counters name each turn's
    cuts as the schedule has them (turnchk45 PASS); heap gate 122 KB at vb 536 (gl44 122), textures refused 0.
  - **Cost [C model, gl45's final build, ms a PSP step, main CPU]:** rain wait t55 minus its K-N2BV neighbours -1.63 (runtime
    and plan -1.50, hash -0.24; one pair, no range); steady deck t27 -0.03; the first deck scenes' t8 -5.68 and t17 -8.09 are no
    readings (two base turns differ by up to 15 ms there). PSP about 0.87 x [I]: about -1.4 in the rain.
  - **What you see:** nothing changes on screen.
  - **Undo:** clear bits 24 and 25 of MGS2_OPT2 and of the MGS2_OPT2_CYCLE words; MGS2_NGE_HPROBE=1 for the probe.
  - **Status:** gl45 = a measurement build (P alone in t8, t17, t27, t37, t47, t55; with F and S in the ALL turns). Not on by
    default (OPT2_DEFAULT leaves bits 23-28 out).

- **S45: StoreMatrixObjs and the sea's builder return at entry on unshown steps (`OPT2_S45_SM`, `OPT2_S45_SEA`, MGS2_OPT2 bits 26,
  27 = 0x0c000000; t45/boot/dg_lite.h `GEN_S45`, boot/gen_pre.h and boot_g0/gen_pre.h FN_ENTER, t45/boot/s45_stub.h `rt_s45`;
  anatomy: pipeline_anatomy_2026-11-27.md section 5; built and gated in attic/gl45).**
  - **What:** on a reduced pipeline call (`g_dg_lite`) the translated functions 0x120860 (StoreMatrixObjs: the objects' matrices
    for the picture's packets) and 0x13bf78 (the sea's builder) return at their entry. The pipeline call runs with the game's clock
    stopped (rt_dg_call: OPT_ZT, the time set back at its end), so no game time is owed for the skipped polls. Not done: the
    functions' VU0 work and their stores (matrices and packets of a picture that is not shown, scratchpad work bytes); registers
    they would leave (their write-back lists: r1, r4-r15, r25, f1, f2; r1, r2, r6-r15, f0-f2), VU0's registers and its clip flags
    keep older values.
  - **Dropped leaf:** DG_WritePrimPacks 0x12d910 (was bit 28): its caller 0x121d54 copies the leaf's 10 quadwords from scratchpad
    0x70000290 into the packet chain whatever the step; with the leaf skipped the twin stopped at vb 3,599 ("missing function
    15d9a0", a jump through leftover data). Model gain was 0.22 ms a rain step [I]. No word sets bit 28.
  - **Impact [C twin, x86 twin of gl45, route i to vb 37,800; arms: the cuts never on (never), in their turns as delivered (sch),
    on in every word (every); before that each leaf alone on from the boot on gl44's table (sm, sea)]:**
    - **Seed and time.** The seed log is identical in all arms: every act's seeds and game time at entry (27,764 lines from vb
      23,000), every seed change with the act that drew it (98,024) and the splash acts' times (12,310). The act log's 13,059
      scheduler passes have the same acts, seeds and times.
    - **Sound and pictures.** IOP hash equal at all 685 points; every picture equal: 37,800 live lines, 14,203 digest and 14,203
      content lines.
    - **Off is gl44.** With every new bit off the twin's hash file is hashref_gl44 byte for byte (685 lines).
    - **Read hash.** Every load outside the draw pipeline, hashed per vblank (rh45.sh, natives on in the trace build): read counts
      equal in all 37,799 vblanks in every arm. Values: sch differs from never in 317 vblanks (49 in each of t53, t59, t61, t65,
      t69, t71: every step of a rain turn with S; 1 in the turn after each; 8 in t73; 9 in 37,506-37,572, where the cycle has
      wrapped to an S turn in the tanker stage); 0 in the deck, in F's turns and in P's turn. every differs in 1,139 (every rain
      step t50-t73, 1 each in t0, t2, t6, 11 in 37,498-37,572). Logged load by load in 86 vblanks in two passes (12.2 M loads
      an arm; rl2/extra_p1.txt, extra_p2.txt: the three early deck vblanks, 1 to 3 vblanks of every rain turn, all 8 of t73, all 9
      of the late ones for sch): never vs sch 112 loads differ in 37 of its 317 differing vblanks, never vs every 358 in 41 of its
      1,139; the address never differs. Three classes, nothing else (sch: 28 of class 1, 84 of class 3; every: 32, 272 of class 2,
      54):
      1. One load a rain step: S_w00a_P331160 (an effect's clip test) runs three VCLIPs (0x331674-7c), stores cfc2 vi18 to its
         stack slot sp+84 (0x1b4818), reloads it and tests `& 0x3330`: bits of the three newest judgements, its own. The differing
         bit (22) is in the oldest judgement, left by the last VCLIP before it: the sea builder's when it ran. The register copy
         (r8) is not read again. No other load of the slot.
      2. w lanes of scratchpad quadwords in the deck's first scene (stage d01t; writers S_d01t_P2aca20 / P2a55c8 / P2b0ba8, the
         same in both arms), loaded only by the stage's plain quadword copy (S_d01t_P329668).
      3. Bytes 20-23 of 32-byte scratchpad records S_w01a_P350100 builds with 16-bit stores at +0..+18 and +24..+30 (it never
         writes +20..+23: they keep what the scratchpad held, and StoreMatrixObjs's work area is the scratchpad), loaded only by the
         stage's plain quadword copy (S_w01a_P3a3f90).
      The screening arms (each leaf on from the boot) showed the same classes over the other stages: sm 14 differing vblanks, 361
      loads, all leftover lanes (356 by the stages' quadword copies, 4 w-lane loads, 1 by 0x125f18, which uses x, y, z and a
      constant 1 for w); sea 1,234 vblanks, the clip-flag slot (5 of the 331 logged loads) and w lanes carried by the copies (326).
      The anatomy's open point (does game code read flags or LOD the sea's builder writes?): on this route no load outside the
      pipeline sees a different value but the clip-flag slot's untested bits.
    - **Poison (dev, x86 only, MGS2_S45_POISON=1).** At each skipped return (134,520 StoreMatrixObjs, 3,196 sea, the cuts in every
      word) every register of the function's write-back list was filled with a marker: the hash file (EE, IOP), the masked hash,
      the pictures and the seed and act logs are byte for byte the every arm's. No caller uses a register the two functions leave.
    - **State hash.** The EE state hash differs by design (never vs sch 124 of 685 lines from vb 24,500; never vs every 138):
      the matrices and packets of unshown steps and the scratchpad's work bytes. gl45's hashref is its own (md5 298f4eab).
    - **Counters.** Rain turns: 1,000-1,350 StoreMatrixObjs returns and 100 sea returns a turn; first deck scene (t4) 293 and 100;
      steady deck 50 and 0 (one reduced call a step with one object): the deck's S turns are nearly inert.
  - **Impact [C emu]:** gl45's final build on the emulator: 62 of 62 hashes = hashref_gl45; the content of the 61 digest frames (t67
    base, t73 ALL) = the twin's; XP check in every plan: 120,645 compared, DIFFERING 0; the "g45 turn" counters name each turn's
    cuts as the schedule has them (turnchk45 PASS); heap gate 122 KB at vb 536 (gl44 122), textures refused 0.
  - **Cost [C model, gl45's final build, ms a PSP step, main CPU]:** rain wait t61 minus its K-N2BV neighbours -3.62 (game
    -1.36, runtime and plan -2.26; one pair, no range); steady deck t25 -0.34, t33 -0.08; t11 -0.46. PSP about 0.87 x [I]: about
    -3.1 in the rain. With F and P in the ALL turns: rain wait -6.92 (3 pairs, -7.85 .. -6.19), walk -11.02 (2 pairs, -12.34,
    -9.71).
  - **Not done:** a NAT_CHECK-style compare (the skipped stores are the difference by design); a marker test of VU0's registers
    (VF, VI, the flags): no write-back list exists for them, and a caller may keep its own values there; they are covered as in
    V44, by the seed and time log, the pictures and the read hash in two different leftover states (never, every).
  - **What you see:** nothing changes on screen.
  - **Undo:** clear bits 26 and 27 of MGS2_OPT2 and of the MGS2_OPT2_CYCLE words. NOTE: gl44's words (ff9ff9ff, ffbff9ff, fffff9ff)
    carry bits 23-28: with gl45's EBOOT they turn every cut on in every turn.
  - **Status:** gl45 = a measurement build (S alone in t11, t25, t33, t45, t61; with F and P in the ALL turns t4, t13, t23, t29,
    t35, t41, t53, t59, t65, t69, t71, t73). Not on by default.
