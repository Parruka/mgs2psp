# gl50 state (gl49 + ME levers S (ship group state cooked) and R (chain 10), people timers, memory log; agent build, NOT delivered)

## 0 2026-11-30 13:30 UTC: set-up
- Task (lead): gl50 = gl49 + lever S (NGE-referenced ship groups, chain 3: the per-group derivations the ME re-reads from the group's
  packet data moved to cook time / the stub, a compact record the ME reads, the same GE words), lever R (chain 10 radar lines: the ME
  stops walking / converting most of it, exact), people timers (np6 path split, logs only), memory at start (logs only; the second
  frame memory earlier only behind a switch), MGS2_ENDTEST=0, gl49's half-rate probe and freeze guards kept, a turn schedule of the
  levers' A/B in the rain wait (mostly half rate), PGO + code order refreshed, gates as gl49, rd50pc.py.  Not delivered.
- Read: method skill, memory (native renderer, working facts, ME code rules, builds gl29-36, status), attic/gl49 state + README,
  gl49_psp_read.md, gl45 / gl46 / gl48 state (PGO chain: pgo_a45 -> chain45 -> rt45a (u, pgochk, traces) -> rt45b (merge, order s1/s2)),
  code: ge/nge.h natp04.h natsplit.h xlme.c (lw_nat, lw_walk) xlate.c (call, xl_p04_fast) xconv.c (xc_call, xc_nge_try, xc_nge_batch,
  xc_line) gelive.c (gl_call, gl_tex) gsfront.c gsup2.c (gu_drawn) texcache.c (use stamps) boot/nge_stub.h (nge_rec) natsnap.h.
- Tree /home/claude/t50 = cp -a t49.  build_gl50/m = links to t50 + gl49's scripts (env.sh B=build_gl50, psp.sh TITLE gl50); m/build_mg
  links now to build_gl50/m (a fresh PGO: gl46-gl49 compiled from gl45's paths through the ns trick to keep gl45's profile).
- Disk 4.5 GB free at the start (gl45's PGO chain used ~3 GB of its folder: lay 1.2 GB, model 0.7, ms 0.4, g_* 0.36).
- Cost model per function [C model, gl49 model/d2.3 = t73 half-rate plain, 40 pictures; scratch agg.py]: the ME's ship-group functions
  are spread out: xl_p04_fast 5.9 ms a picture (I-misses 8,468 a picture), xc_call 4.8 (im 7,380), tk_get_um 4.0, gu_clut_load 3.2 (1,127
  calls a picture from xl_p04_fast: the materials' TEX0 / TEX2 writes), gl_call 2.0 (im 3,940), xc_off 2.0, gl_tex 2.0, xc_state 1.1,
  vc_df0_xf_k 0.8, xc_xform 0.8, gu_drawn 1.4; lw_walk 7.8 (all chains); me_memcpy 8.6 (dm 22,339: mostly xm_fill, the record copies).
  The model's ME total at half rate (107) matches the PSP (109.6).

## 1 2026-11-30 14:03 UTC: lever R built and proven on the twin; S decided; people timers and memory log written
- Chain 10 [C twin dump, vb 29,650]: one transfer, CALL into 0x1b00000: GS state, the stage program's header (REF 92 qw V4-32), BASE 0xb0 /
  OFFSET 0x1a0, MPG 104 qw from 0x201f70, STROW; then ITEMS of 3 tags: REF 1 qw (STMOD 0, UNPACK V4-32 1 -> TOPS+0: a 16-byte record),
  REF q qw static 0xf09xxx (STMOD 1, UNPACK V4-16 2q -> TOPS+1), CNT 0 (FLUSHE, MSCAL 0x12 = entry 0x202008); STCYCL 1 1 + STROW tags among
  them.  Entry 0x202008 is not converted (gelive.h gl_conv_entry / gl_c4_entry), its rule reads VU address 9 only (no A+D kick, no copy,
  no passes): an item's only lasting effects are its VU writes, the VIF state and counts, the call's PRIM / GS front state (the same
  every item), the converter's 'other' count and the drawn areas (gf_drew).
- LEVER R (OPT2_R50 = bit 30, 0x40000000; off in OPT2_DEFAULT; the records carry it, xm_switch sets XmPic.r50): ge/xlme.c lw_walk reads
  the run of items ahead (r50_scan, at most 512 entries, STCYCL+STROW tags inside), marks from the end back every item whose 2q is at or
  below a later item's of the same TOPS half (all its quadwords are written again before the run ends; nothing reads them in between),
  and passes a marked item's 3 tags with ge/xlate.c xl_r50_item: the VIF counts (words, commands, census), MODE 1, the VIF command state,
  the two registrations' xl_vm_wgen, and the REAL call(0x12) (PRIM, GS front, converter callback, gf_drew).  Not read: the item's data, the
  tags' TTE decode, the UNPACK registrations (UD, own marks).  Every other tag as before; the twin's capture callback replayed.
- PROOF [C twin, gl49's sch49d keys + MGS2_NAT_LW=2 (the ME's walk), every frame's digests; build_gl50/tw_r50 boot c3f303e5]: lw0 (R off),
  lw1 (R on in every turn), d0 (the runtime's walk, R off): hashes 627/627 equal and = gl49's hashref a177c93d; picture / list / frame /
  content / natb / natz / natq / nats (translator state: VM, GS, front, VIF, counts) lines 89,664 of 89,665 equal (the other: a host-time
  'reuse hash us' figure); chain 10's state after EVERY chain-10 transfer (5 digests + the whole VU memory, 4,096 words) dumped by
  MGS2_R50_DUMP: lw0 and lw1 files byte-identical, 213.5 MB = ~13,009 transfers.  R counts (lw1): runs 3,168, items 657,360, passed
  646,272 (98.3 %), STROW tags 20,592, runs with none passed 1,584, items out of form 0.
- LEVER S: DROPPED (numbers in README / section 3).  Basis [C model gl49 d2.3, half-rate rain, a picture]: the ME's cost is instructions
  75 ms, I-misses 20, D-misses 33 (not mostly data reads); the ship group's large stages are STATE machines that run on the ME's own state
  and cannot be cooked at the stub or per model exactly: texture identity (tk_get_um 4.0 + gl_tex 2.0 + tk_pal 1.1 + gu_clut_id 0.95 +
  gu_pages_sig 0.86 + add_tex 0.68, use stamps / LRU), CLUT tracking (gu_clut_load 3.2, 1,127 calls), the GS model (gf_reg 1.6), drawn
  areas (gu_drawn 1.4); the stub runs a picture apart from the ME (gl41: the stub's NgeXf read late differed in 61,814 of 62,101 batches).
  The data-only parts (A+D decode, transform, box) are small and gl35 replayed all per-group state exactly for -0.5 ms [C model gl35].
- People timers (logs only): ge/natsplit.h banks NS_B6W (np6 walk), NS_B6S (scratch at the flush), NS_B6F + 0/1/2 (today / N-ref / N-copy),
  sub-stages NS_P6_COOK / ZW / COPY / RUNS in xc_lit_c2; ge/xlme.c lw_nat6 picks one np6 group in ~16; gelive.c gl_flush resolves the
  scratch bank by xc_lit_c2's path (g_ns.p6k) and restores a suspended group's own bank; psp/xl_psp.c 'people np6 split' line (with the
  NG6 cook counts) and 'lever r' line per ME turn; gl38's people line keeps its fields.
- Memory (logs only): psp/main_psp.c 'memory at start (gl50)' lines before the harness's own blocks (partition free total / largest, newlib
  break, every queryable module's text / data / bss / segments, the user-range total); MGS2_GE2_EARLY=1 (+ MGS2_ME_PIC_GE2): the second
  frame memory memalign'd at main's start (psp/xl_psp.c xl_psp_ge2_early), gl_setup takes it; off = gl49's order.  Imports: none new
  (sceKernelGetModuleIdList / QueryModuleInfo / Total / MaxFreeMemSize already imported, v21).

## 2 2026-11-30 14:23 UTC: gl50's schedule on the twin; the PGO chain started
- Schedule (tools/sched50.py; cfg/mgs2_gl50.cfg c2cf45fe, 57 keys, MGS2_OPT2 a01ff9ff, MGS2_ENDTEST=0): gl49's t0-t64 with bit 30 CLEAR in
  every word (gl49 had it set and unused), then t65 H, t66 HR, t67 H, t68 HR, t69 H (half rate plain), t70 DH, t71 DHR, t72 DH, t73 DHR,
  t74 DH (half rate dry), t75 F, t76 FR, t77 F, t78 F / t79 DF (the walk, digests, R off).  Pokes: gl48's 8 + 30,500 = 2, 31,500 = 0.
- Twin (build_gl50/tw, gl50's objects) [C twin]: sch50 (the delivery keys) = cfg/hashref_gl50.txt a30952c1 (627 lines): lines to vb 30,500
  = gl49's hashref (612 of 612), from 30,600 its own (15); runs to vb 32,027 (the same missing function 242600 as gl49), so 32,000 is reached.
  sch50d (every frame's digests), lw50 (sch50d through the ME's walk MGS2_NAT_LW=2, R as scheduled), lw50off (the same, R off in every
  word): hashrefs all = sch50's; digest lines (picture / list / frame / content / natb / natq / nats / natz) 89,666 of 89,667 equal in all
  three (the other: the host-time 'reuse hash us' figure); chain 10's state after every chain-10 transfer (5 digests + 4,096 VU words, 213.5
  MB) lw50 = lw50off byte for byte.  R counts (lw50): runs 500, items 103,750, passed 102,000 (98.3 %), STROW tags 3,250, runs with none
  passed 250, out of form 0.  h050 (fh0's keys: nothing native, words a01ff9ff) for the heap gate's reference.
- PGO pre-check [C twin]: gl45's training keys (runs45b.sh pgo / pgo0 arms, R ON in every word e0..., the plain pad) on gl50's twin =
  hashref_gl45pgo / hashref_gl45pgo0, 685 of 685 lines each: the training cfg and its references hold for gl50's code.
- Plain compile of t50 (build_gl50/p0): every object rc 0; the link needs the wraps (fpg49.o's __real_ names), as gl49's: p0l (RELINK p0 +
  the wraps) links, mesec_chk / me_call_chk / xme_rest_chk PASS.  Intermediates p0, p0l, the lever dumps deleted or to delete (own).
- PGO chain (gl45's procedure, a FRESH profile from build_gl50/m's paths, no namespace trick): chain50.sh = pgo_a50.sh (5 instrumented
  builds + trainings on gl45's training cfg, every build with gl48's and gl49's wraps) -> rt50a.sh (use build u, pgochk, traces t0-t3 at
  gl45's windows, model mu) -> rt50b.sh (merge, caps, order search s1 / s2 seeded with gl45's order_s2 = gl46-gl49's s2q).  Then mku50.sh
  (u50n = u + nobrk49), fl50.sh (trial link, padfit to gl45's ELF as gl46-gl49, final link twice, rt_new50, g4_50), model50.sh (e1 e2 on
  gl50, g1 g2 = gl49's EBOOT on the same windows: R pairs with a control, the code refresh window by window), pk50 / fin50d / fin50e.
- Disk at the chain's start: 4.2 GB free (lever dumps deleted: 4 x 213.5 MB, own intermediates).

## 3 2026-11-30 14:29 UTC: lever R's direct word compare of the GE lists
- boot/xlive_chk.c (twin only, not in the PSP build): MGS2_GX_LDUMP=<file>:<from>:<to> writes each frame's GE list as built (its words,
  then its own vertex / index bytes from aux + alow) after a header {vb, words, aux bytes}.  Twin rebuilt (ONLY=chk, boot 1e83e428).
- lw50g (sch50d + the ME's walk, R as scheduled) and lw50goff (R off in every word), frames vb 30,501-31,800 (t65-t77: every R turn
  and its neighbours) [C twin]: 650 frames, 14,223,440 list words + 19,451,312 own vertex / index bytes; the two files BYTE-EQUAL
  (76,352,872 bytes, md5 cb229042); lw50g's R counts = lw50's (runs 500, passed 102,000); hashes = sch50's.  Dumps deleted (own).

## 4 2026-11-30 15:24 UTC: the trainings (pgo_a50.sh) PASS
- Five instrumented builds (g_game, g_rtb, g_pic, g_w00a, g_w01a), each with 23 wraps resolved, 0 undefined; trainings on gl45's
  training cfg [C emu]: rtb and pic = hashref_gl45pgo (124 lines each, 0 differ); game, w00a, w01a (MGS2_ME_PIC=0, the memory cut) =
  hashref_gl45pgo0 (124 / 63 / 124 lines, 0 differ; against hashref_gl45pgo they differ from vb 24,500 as gl45's did).  20 .gcda files in
  build_gl50/gcda (md5.txt).  14:21-15:24.  Then rt50a.sh (u, pgochk, traces t0-t3, model mu) and rt50b.sh (order s1 / s2).

## 5 2026-11-30 17:22 UTC: the use build, traces and the new code order
- u (PGO=use, gl50's profile; 23 wraps, 0 undefined) 15:28; pgochk rc 0; traces t0-t3 and model mu: every hash line 0 differ against its
  reference (t0-t2: hashref_gl45pgo; t3, mu: hashref_gl38) [C emu].  mku50.sh: u50n = u + nobrk49 (598 of 598 checks, 0 left; title gl50;
  P1214a0 / P13bf78 weak with their _orig).
- Order search (rt50b.sh, seeded with gl45's order_s2 = gl46-gl49's s2q) [C model, layout_sim41 on gl50's own traces]: s2 8 of 8 guard
  windows under their caps; whole traces: deck (t0n, 24 windows) 5,581,832 I-misses + test 180,588; w01a (t1n) 2,412,227 + test 309,555
  (seed order on u: 10,185,191 / 3,738,670 'hot functions packed'; s1 5,732,138 / 2,468,303).  gl49's final on gl45's traces (same
  windows, other code): deck 5,570,109 (+0.2 % for gl50), w01a 2,268,272 (+6.3 %): different traces of different code; the like-for-like
  comparison is model50.sh (both EBOOTs on the same windows).  lay/t1.it deleted (t1n.it holds it, own).

## 6 2026-11-30 17:33 UTC: the first final link does not hold the search's order; a corrected search
- fl50.sh on rt50b's order (EBOOT 9f867472, now build_gl50/psp_r1): every link / ME / import gate PASS, but rt_new50.sh [C model, real
  addresses on gl50's traces]: deck 7,233,605 + test 236,708, w01a 2,864,749 + test 350,375, against the search's 5,581,832 / 2,412,227
  (u, no order: 8,424,591 / 3,287,233).  gl49's real addresses had equalled its search; this one does not, so it is not accepted.
- Cause, read in the ELF and the ld script [C]: (a) fpg49.o, wit.o and bbox.o (gl49's, built without function sections) are not in
  layout_order.py's object list: the search moved 20 of their functions one by one into the hot list, the linker kept them at the end of
  .text, and every function after each one sat off its simulated place (first at position 191 of 1,159, 136 bytes); (b) the order's
  'P13bf78' is u's fpg49.o override (60 bytes), but layout_order.py resolved it to gen.o's weak P13bf78 section, the 30,020-byte original
  (P13bf78_orig): 30,020 bytes in the middle of the hot list (position 792) the search never saw.  The four <name>_orig functions
  (P1214a0 0x1fc8, P12e790 0x3f0, P12e8b8 0x2c88, P13bf78 0x7544) have no size in the ELF, so the lists left them out and the sim kept
  their fetches at u's addresses.  Taking (a) alone out of the sim (those 21 fixed at u's addresses) gives 6,386,869, still not 7.23 M.
- Fix (build_gl50/tools50: copies of m/tools/layout_order.py and layout_funcs.py): the three objects are units (each one's .text moves
  whole, as the linker moves it); a weak <name> with a <name>_orig alias resolves to the overriding object, <name>_orig to the weak code's
  own section and is listed with gen.o's size.  Checked on a test order: P13bf78_orig -> gen.o(.text.P13bf78 ...), P13bf78 ->
  fpg49.o(.text), 0 left to the linker.  rt50c.sh = rt50b's search (same traces, bases, caps; seed gl45's order_s2 with its P13bf78 read
  as P13bf78_orig) in build_gl50/lay_c and ord_c, started 17:32; then fl50c.sh (fl50 on ord_c/s2) and rt_new50c.sh (real = simulated).
- Meanwhile model50.sh g1 g2 (gl49's EBOOT, the control) started 17:28.

## 7 2026-11-30 18:50 UTC: the corrected order links to its simulation; the final build
- rt50c.sh (17:32-18:48) [C model, layout_sim41 on gl50's traces]: seed = gl45's order_s2 (7 bb_* names gone into the bbox.o unit,
  10 newly hot appended: the three object units, the four _orig, ...); s1 deck 5,805,851 / w01a 2,407,654; s2 deck 5,628,889 + test
  189,275, w01a 2,339,237 + test 299,430, 8 of 8 guard windows under their caps; layout_order: 1,145 input sections, 62 in shared
  sections, 0 left to the linker.  u's current placement unchanged by the new lists (8,408,300 / 3,176,038): the lists are consistent.
- fl50c.sh (18:49): trial link, padfit42 against gl45's ELF: RO_PAD 0x9a9, ME_PRE 0x1fc0, ME_PAD 0x1580, XL_PAD 0x210, END_PAD 0x540 (image
  end 0xb261900; gl49 0xb25d900: +16 KB, of which 15,504 pad bytes); final link twice 10 of 10 files byte-equal; .rodata / .bss head /
  every .me_bss group at gl45's offsets; 3 LOAD segments; 23 wraps, 0 undefined; text 4,581,117 (gl49 4,579,733).
  rt_new50c.sh: REAL = SIMULATED to the miss: deck 5,628,889 + test 189,275, w01a 2,339,237 + test 299,430 [C model].
  g4_50: imports 134 / 134, 0 differences, the stub sections equal, no object with a new sce* reference; xme_me_chk, xme_rest_chk,
  mesec_chk, me_call_chk PASS.  EBOOT 10de022c1e711aa531c396bd9dd6e2a3 (4,597,764 B).  psp_r1 (rt50b's order) kept for the record.
- model50.sh g1 g2 (gl49's EBOOT, control) done 17:41, hashes 0 differ.  Now: pk50 (from this psp), model50.sh e1 e2, fin50d a (f2, fh1).

## 8 2026-11-30 19:07 UTC: the model (model50.sh e1 e2 g1 g2, score50.py) [C model]
- Hashes: e1 62, e2 64, g1 62, g2 64 lines, 0 differ against hashref_gl50.  f2 and fh1 (fin50d a, 18:50-18:59): 66 hash lines each, 0 differ.
- LEVER R pairs (ms a picture, ME side; R window minus the mean of its two neighbours): t66 -3.19, t68 -4.73, t71 -1.44, t73 -3.44,
  t76 -3.90; mean -3.34 (walk -1.37), main -0.04.  gl49's same windows (control, no lever): +0.74 -0.81 +2.49 +0.36 +0.05, mean +0.57.
  LEVER R ESTIMATE: ME -3.91 ms a picture net of the control [C model] (x 0.87 PSP factor [I]: about -3.4); single estimates have been
  off by 2x.  Half rate is ME-bound in every window (ME 106-120 against main 70-81), full rate main-bound (main 130 against ME 118-122).
- CODE REFRESH (fresh PGO + the new order; gl50 - gl49 on the same R-off windows, mean of 8): main 89.34 vs 89.40 (-0.06), ME 116.31 vs
  113.58 (+2.73 ms a picture), I-misses a picture 170,993 vs 161,408 (+5.9 %: ME side about +10,000, main side about -1,000).  Per function
  (t65, t75): spread over many ge_* functions (gu_clut_load +1,021 / +1,147 I-misses a vblank, call, xl_lane_p06, gl_tex, ...; xc_call
  -1,089), not a few; ME-walk also +11 k instructions a vblank in lw_walk and +3 k in lw_nat6 (gl50's people timers, MGS2_NAT_SPLIT=1, on
  in every turn).  So the refresh is better in its training traces (deck 5.63 M against the seed order's 7.63 M on the same code) and
  worse on these windows' ME side.  Caveat [C, PspProf.cpp]: the model has ONE I-cache for both sides (the emulator runs the ME's work on
  the main CPU), and the order search simulates the same one cache; the real ME has its own I-cache, so the ME side's I-miss change
  measures conflicts with main code the ME never sees [I]: its sign on the PSP is UNKNOWN.  Kept (asked for); an open item in the report.

## 9 2026-11-30 19:16 UTC: gates, reader, package, notes
- Emulator runs on pk50 (EBOOT 10de022c) [C emu]: f2, f3 (XP check), fh1 (digests every frame), fh0 (nothing native, REF the twin's
  h050), fe (+ MGS2_GE2_EARLY=1): 66 hash lines each, 0 differ.  fin50e.sh: to vb 30,500 61 lines = hashref_gl49 and = gl49's emulator
  runs line for line (f2 f3 fh0 0 differ; fh1 810 frame digests differ, all 'frame' only: lists, counts and content equal, the malloc'd
  address the image end moves, as gl49 against gl48); after 30,500 5 lines = the twin's sch50 / h050.  Digests: f2 / f3 against sch50
  0 differing non-native frames; fh1 against sch50d (= lw50 = lw50off) 0 but gl48's known 26007 content; fh1 against fh0 0.  turnchk50
  PASS (f2 f3 fh1); 10 pokes; dry49 2150/100/100/50 in t70-t74; fpu49 9 threads 00000e00 > 00000000, flags none; div49 0; endtest off.
  Lever r lines 78; totals runs 500, items 103,750, passed 102,000, STROW 3,250, none passed 250, out of form 0 = the twin's lw50 (fh0: 0).
- Heap [C emu]: the route's worst moment 299 KB of room above the break (gl49 315 KB: the image end +16 KB; gate 32 KB), 0 textures
  refused; at the end 304 KB.  fe (GE2_EARLY): the second frame memory 2,048 KB taken at the start (break 0b465000); the start's headroom
  12,496 -> 10,448 KB, the route's worst moment the same 299 KB, the boot's peak room 603 -> 607 KB: no cost at the worst moment here.
- rd50pc.py: the first run on f2 found its turn labels one turn late for the lines logged as 'vb X-Y' with X a multiple of 100 (lever r,
  me chains, me turn, people np6 split: the template used (X - 24001) // 100, right only for the dry49 lines' 'vb 31001-31100'); fixed in
  rd/mktpl50.py ((X - 24000) // 100, and the run's last partial line 32000-32000 left out), regenerated; on f2 rc 0, every section
  present, R CHECK none, SCHEDULE CHECK none, chain 10's walk 4.3 -> 2.3 ms a picture in R turns, the emulator's pairs ME -2.6 (H),
  -2.3 (DH), -4.4 (F) [C emu, a check, not a speed].  stdlib only (sys, os, re, hashlib), one file, md5 d0caf387.
- pack50.sh: build_gl50/deliver (16 files, MANIFEST.md5 7b958814) and build_gl50/MGS2T_gl50.zip (a2c3ffac; 16 entries under
  MGS2T_gl50/, each equal to deliver/).  Notes: README.txt, harness_draft.md, MANIFEST_gl50.md5, scripts/ (with tools50/), src/ (11 diffs,
  checked equal to t49 -> t50 now).  No hand translation of a game function in gl50.  Kept: psp_r1 (the first order's build), psp_t,
  psp_b (fl50c's trial and second link), emu_* (logs and the runs' pictures, in the container only).
