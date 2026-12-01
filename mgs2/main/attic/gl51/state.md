# gl51 state (design: the people's and the ship's ME state machinery; agent design task, NO PSP build, NO delivery)

## 0 2026-11-30 20:28 UTC: set-up
- Task (lead): design note attic/gl51/design_me_state.md: per-item map of the people's walk/flush and the ship's per-group cost to our
  functions and their inputs; a MEMO measured on the x86 twin (rain window at half rate and the walk: how often a group's inputs equal the
  previous picture's; invalidators); texture identity from libdg data; the cheapest exact design (people first, then ship) with a twin
  prototype and the model's ME ms a picture before/after; the code-refresh fix; a gl51 content list; a read on the stop line (people ME at
  half rate <= ~18 ms a picture).
- Read: method skill, memory (status-now, native-renderer, working-facts, me-code-rules, builds gl29-36, outlook, vita, hd-deep),
  prof/hw_gl50/gl50_psp_read.md, attic/gl50 state/README/harness_draft, native_ge_renderer_design.md, re/dg_objects.md 4-9,
  hd_study/search_req_2026-11-30_seam.md (the reference reading's request; answer not there yet).
- Tree /home/claude/t51 = cp -a t50 (t50 untouched).  Build folder /home/claude/main/build_gl51.  Disk 2.5 GB free at the start.

## 1 2026-11-30 20:30-20:57 UTC: the probes (x86 twin only, reads only)
- t51 edits (x86 only, #ifndef __psp__): ge/xlate.c (A+D quadword hash in gif_qw, VU T of the call, xl_vm_peek), ge/gelive.c (gl_tex_cb
  and gl_begin report to the probe), ge/xlme.c (MGS2_P51=<from>:<to>[:<page scan>]: memo levels per group kind, invalidators a picture,
  record-identity check, cooked-state check), ge/xconv.c (xc_gs hashed inside a probed group).  PSP build unchanged (no PSP object built).
- Twins in build_gl51: tw (memo levels), tw2 (+ record check), tw3 (+ conflict detail, level without FRAME), tw4 (+ cooked-state check);
  scripts tw51.sh / tw_run51.sh / runs51.sh (arms p51, p51b, p51r; gl50's cfg, pad and sched50.py read from build_gl50).
- Gates: every probe run's hashref = build_gl50/tw/x86/hashref_lw50.txt (cmp equal: tw, tw2, tw4); "picture:" + "natz:" lines md5
  2debf225 = gl50's lw50 log (tw, tw2, tw4) [C twin].

## 2 2026-11-30 20:57 UTC: results [C twin]
- Memo (tw3, per turn): full / geometry hit 0.000 (matrices move every picture); state with incoming GS registers 0.000-0.020 at half rate
  (t65-t74) and 0.98-1.00 at full rate; without FRAME 0.995-1.000 everywhere: FRAME (double buffer) is the only incoming register that
  changes; state without incoming registers 0.995-1.000; texture keys 0.997-1.000.  Distinct a picture: people 282 -> 49 states / 23
  textures (t64-t69), 360 -> 83 / 39 (t71-t77); ship ~600 -> ~350 / ~60.
- Invalidators a picture: uploads 43-50, local copies 0, new drawn areas 0, CLUT loads 1,095-1,170, evictions / misses / palette misses 0
  (but the t50 cut and two single palette misses), render-target textures 0, page CLUT overrides 0 of 32.
- Record identity (tw2 / tw3, vb 24,000-32,000): TEX0 and CLAMP at every look-up = the record's A+D data (ship 388,861, people 1,007,913);
  362 record keys; 3 key changes (ship record 00cfac40, page 26: same TEX0, same content, another upload identity).
- Cooked state (tw4, vb 29,500-32,000): ship 708,174 / people 782,085 GS states on 129 / 58 (records, ordinal) keys, 0 changed.
- Design note: attic/gl51/design_me_state.md (model figures [C model] e1 / e2 of build_gl50/model, split and after [I]).  NOT built: the
  substituting prototype (M51 bits); next step of gl51.
- Disk: build_gl51 123 MB (tw .. tw4 ~30 MB each); 2.4 GB free.

## 3 2026-11-30 21:00-21:06 UTC: GO, then the scope; the refresh-fix link
- Lead (via the coordinator) said GO for items 1-5. I answered that the M51 bits cannot be built exactly in one session (replaying the
  people lane's translator, GS-model and texture-cache state is the gl35 trap). The lead then narrowed the job: (1) the refresh-fix link
  with its twin gate and model figures against gl50 e1/e2 and gl49 g1/g2, with NO emulator gates, reader or package (it becomes gl51's
  base, not a PSP build); (2) the implementation plan below; (3) build_gl46 stays (build_gl46/ord/s2q is gl49's order; rl49.sh and rl51.sh
  point at it).
- build_gl51/m: symlinks as build_gl50/m (to /home/claude/t50, read only), scripts copied, env.sh B=build_gl51.  rl51.sh = rl50.sh with
  U = build_gl50/u50n, GCDA = build_gl50/gcda, ORD = build_gl46/ord/s2q, padld = build_gl50/padld, title gl51 (PARAM.SFO only).
  fl51.sh = fl50c.sh.  model51.sh = model50.sh: r1 = e1's windows, r2 = e2's, on build_gl51/psp.
- fl51.sh 21:05 [C]: trial psp_t, then padfit42 against gl45's ELF (RO_PAD 0x489, ME_PRE 0x1fc0, ME_PAD 0x1580, XL_PAD 0x210, END_PAD
  0x540; image end 0xb261900 = gl50's).  Final psp and psp_b: 10 of 10 files byte-equal.  The layout files equal s2q's.  3 LOAD
  segments; 23 wraps, 0 undefined; every object byte-equal to u50n's; xme_me / xme_rest / mesec / me_call checks PASS; imports 134/134,
  0 differences against gl50.  text 4,581,125 (gl50 4,581,117, gl49 4,579,733).  EBOOT bb21ca132028f46da9814ecd2f6fb3b8 (4,597,764 B).
- Twin gate: the objects are gl50's byte for byte, so the twin is gl50's (hashref_lw50 / sch50d and the picture lines stand).  The
  emulator hashes of the model runs are checked against hashref_gl50 (pgo.sh model's refcmp).
- Note [C, psp-nm]: the order alone does not put the ME code back at gl49's addresses.  gl50's fresh profile changed function sizes:
  xl_p04_fast is at 0x08a4c780 in both gl49 and gl50 but at 0x08a4cb24 here.  So "gl49's order" is not "gl49's layout"; the model
  decides.

## 4 2026-11-30 21:10 UTC: IMPLEMENTATION PLAN for M51 bits 1 / 2 / 4 / 8 (for a fresh worker with no context)
Read first: attic/gl51/design_me_state.md (sections 1-4), this file's sections 1-2, prof/hw_gl50/gl50_psp_read.md ("Where the people's
37 ms go"), ge/natsplit.h (the stage names).
Tree: /home/claude/t51 (= t50 plus x86-only probe code: ge/xlme.c MGS2_P51 block, ge/gelive.c gl_tex_cb hook, ge/xconv.c xc_gs hook
xc_p51_gs, ge/xlate.c gif_qw hash and xl_vm_peek; all inside #ifndef __psp__, inert without MGS2_P51).  Make t52 = cp -a t51 for the
levers; never edit t50, build_gl50, build_gl45.
Twin: build_gl51/tw51.sh <folder> [tree] builds the x86 twin.  build_gl51/runs51.sh <arm> with TW=<folder> runs it: arm sch50d =
gl50's delivery keys with every frame's digests; arm p51* = through the ME walk, MGS2_NAT_LW=2.  The reference outputs are
build_gl50/tw/x86: hashref_lw50.txt and out_lw50.log.gz.

EXACTNESS BAR (lead, 2026-11-30): (a) game state hashes (hashref) equal; (b) the GE lists equal on EVERY frame of the route.  Use the
twin's "picture:" lines, written for every frame vb 0-37,800 when MGS2_GL_DIG covers it.  Each carries the frame's list digest; 29,890
lines; gl50 lw50's md5 together with the "natz:" lines is 2debf225.  A suspect window gets MGS2_GX_LDUMP=<file>:<from>:<to>
(boot/xlive_chk.c) and a byte compare of the dumps.
Converter-internal state may differ from today's only where a twin run PROVES that no later output reads it.  Below, each item is
marked REPLAY (write it back exactly at the run's end or per group) or PROOF (leave it different; the bar above must still hold, and the
check mode below compares the item itself, to show where it differs).

SWITCHES: one new word MGS2_M51 (bits 1, 2, 4, 8) with MGS2_M51_CYCLE per turn, carried like lever R's bit.  R: boot/boot.c parses
OPT2 / OPT2_CYCLE; xl_psp.c / xlme.c xm_switch set XmPic.r50 per picture; copy that path to an XmPic.m51 field.  Each bit also gets a
CHECK mode (MGS2_M51_CHK=1, x86 twin only): run today's path AND the new one, keep today's output, count every field that differs.
The order of proofs, one bit at a time, each finished before the next starts:
0. Plumbing only (the word, the field, the cycle, log lines): m51 = 0 on the twin -> hashref and every picture line = gl50 lw50's.
1. Bit 1 in check mode over vb 0-32,000 -> 0 mismatches.  Then use mode -> the bar.  Then bit 2 the same way (it needs bit 1), then
   bit 4 (needs 1 + 2), then bit 8.  After each: an LDUMP byte compare over t65-t79 against m51 = 0.
2. Only then the PSP build: compile the changed ge objects with gl50's profile through a mount namespace (bind build_gl51/m relinked
   to t52 over build_gl50/m, as build_gl49/ns49.sh does over build_gl45/m: static functions' profile ids hash the source path).  Then
   nobrk49.py on them, U = a copy of u50n with them replaced, rl51/fl51 with the order chosen in section 5.  Then the gl50 gates:
   pk / em / fin / model / reader / package.

BIT 1, texture by record (ge/gelive.c gl_tex, ge/texcache.c tk_get_um / um_hit / tk_keep_again, ge/gsup2.c gu_clut_id / gu_pages_sig):
- The record at the look-up.  lw_nat6 / lw_nat (ge/xlme.c) set a global with the group's material pointers (NatP6.mat[0..2] /
  NatGrp.mat) around nat_p06_group / nat_p04_group.  At gl_tex, the record is the one whose TEX0 data word (its A+D list at the pointer,
  register 0x06 or 0x07) equals gr[TEX0 + ctxt].  Measured: every look-up has one (section 2).  Cache the record's TEX0 / CLAMP / TEX2
  words in a small table keyed by the pointer, and re-read the words on each use (2-3 loads), so a rewritten record is seen.
- A per-picture table keyed by (record, CLAMP, TEXA when 16-bit) holds: the frame texture index, the XcTex, the tk key, and a TkKeep
  (texcache.c: ent, pal ent, pid, UgE, UtE).  On a hit, tk_keep_again-style replay; else today's path fills the table.
- Valid while: (i) uf_gen (xfers + xfer_local + drawn + dt_fail) is the one stored, or else gu_pages_sig gives the stored sig (an
  upload with the same identity keeps it valid: the deck re-uploads 43-50 pages a picture); (ii) the palette identity is the one
  stored.  Today gu_clut_id runs on EVERY look-up and the ship makes about 1.9 CLUT loads a group.  So (ii) needs a cheap identity of
  the CLUT buffer's last load: add it in gu_clut_load (source blocks' upload identity + CBP/CPSM/CSM/CSA), prove it equals
  gu_clut_id's answer in check mode, then memo pid by (that identity, cpsm, csa, n).
- REPLAY: Ent LRU touches (touch of ent, then of pal ent, in today's order: the eviction choice reads them; evictions happen at cuts);
  pal_ma (minalpha is output); add_tex in today's first-use order (the frame's texture indices are in the lists).  PROOF: the front
  (ufe / ufm), UgE / UtE use stamps, kgen, f->memo (speed only); Ent frame / frame_bytes and every st.* counter (logs).
- Expected [I, design note]: people -4.7, ship -2.0 ms a picture in the model at half rate.  Risk: if (ii) cannot be made cheap, bit 1
  alone gains little; then its value is as the base of bit 2.

BIT 2, cooked state, no A+D decode, no per-group CLUT load or drawn mark for native groups (ge/xlate.c call / gif_qw / gf_reg path and
xl_p04_fast; ge/gsfront.c gf_reg / gf_drew / drew_ctx; ge/gsup2.c gu_clut_load / gu_drawn; ge/xconv.c xc_gs / xc_state / xc_hold_test):
- PassCook per (group records, pass ordinal): the XcGs without FRAME / offset / scissor, xc_state's flags, xc_hold_test's answer, the
  (register, value) pairs the record's A+D list leaves, the CLUT load it makes, the tk key.  Measured: a function of its key
  (1,490,259 GS states on 187 keys, 0 changes; tw4).  Fill it on first use from today's path; in check mode compare every field.
- REPLAY at the native run's end: gr[] (the last value of every register written in the run: later non-native calls read gr);
  the GS front state that gelive / xlate keep (PRIM, the A+D / packed mode); the CLUT buffer (make the run's LAST load for real through
  gu_clut_load, so its contents and identity are today's for the next non-native look-up).  Inside the run, the native look-ups take
  pid from bit 1's load-identity memo.  So bit 2 needs bit 1.
- Drawn areas: today one gu_drawn per draw.  PROOF that one mark per run gives the same dt state.  Within a run there are no
  transfers, so gu_drawn's "mark again only after a transfer" makes the repeats no-ops; check that FRAME / ZBUF / the rect do not
  change inside a run (the probe saw FRAME change only between pictures).  Then replay one mark per (FRAME, ZBUF, rect) per run.
- PROOF: the loads counter in gen_of (gelive.c: f->memo's validity, speed only; or REPLAY it by adding the skipped loads, which is
  cheaper than proving); gu stats.
- Expected [I]: people -4.5 (A+D 11.1 + GS state + drawn 2.6 us a group on the PSP), ship -5.5 (gu_clut_load 3.04, gf_reg, gu_drawn,
  part of xl_p04_fast) ms a picture in the model.

BIT 4, the held call written from the stub (people; ge/xlate.c xl_lane_p06 / call, ge/xconv.c xc_hold / xc_hold_pass / hold7, ge/gelive.c
gl_call / gl_pass):
- Today xl_lane_p06 registers each UNPACK (ud_new / ud_eager: the VU block, materials and header copied into VU memory, own marks), sets
  the VIF state (V.cl / V.wl / row, vsrc0, usrc, vcmd), counts (St.words / cmds / wd, xl_lane_groups), then call() decodes T+0..0x14
  and gl_call holds the call.  Instead: build XcHeld from the stub record (streams p / num / kind / row), PassCook (d), bit 1 (t), the
  VU image (img: T+0..0x15 copied from the stub's source block, not from VU memory), hy, fogcol and the passes' slots.
- VU memory and own marks: PROOF first.  Check mode: at every non-native call after a native run, compare the VU words that call reads
  with the words it would read if the native groups had not written them.  The ME code's own-mark logic (ud_ok / own_fill) says which
  words a call takes from VU memory without uploading them.  If any are read, REPLAY those (or the run's last group's block) at the run's
  end.
- VIF state: REPLAY the end values (cheap).  Counts St.*: logs only, PROOF; better REPLAY the sums, they feed the "nats" digest lines.
  UD records (ud_n): PROOF.
- Expected [I]: register 12.7 + call's rest 3.2 + to the hold 21.2 + passes' look-ups 24.0 us a group (PSP), shared with bits 1-2;
  model people about -4 beyond bits 1 + 2.

BIT 8, the flush's cook check: AS DESIGNED IT IS ALREADY TODAY'S CODE.  xc_c2n_cook (ge/xconv.c) finds the cooked mesh by the walk's
reference (ng6), with no content check.  The PSP stage "cook's check" (NS_P6_COOK, 3.7 / 7.5 us) is xc_c2_bound + xc_c2n_cook +
xc_state + the depth range's row (vc_p06_c2box or xc_c2_zin).  What a bit could still take: xc_state from PassCook (bit 2) and the
depth range's w row from the cook's box, which is today's when q is set.  Expected about -0.3 ms a picture [I]: fold it into bit 2,
or drop it.

SCHEDULE for the PSP run (tools/sched50.py -> sched51.py): the rain wait mostly at half rate.  Turns: M51 off / bit 1 / bits 1+2 /
bits 1+2+4 / all, each also with lever R on in its own turns, so the base matches gl50.  Keep the people split timers (NS_B6W /
NS_B6F), gl50's freeze guards, MGS2_ENDTEST=0.  The reader (rd51pc.py = rd50pc.py plus an M51 section) prints the stop-line line: people
ME at half rate with every bit <= 18.3 ms a picture.

## 5 2026-11-30 21:17 UTC: the refresh fix in the model: FAILED (worse, not better) [C model]
- model51.sh r1 r2 on build_gl51/psp (EBOOT bb21ca13): hashes r1 62 lines, r2 64, 0 differ against hashref_gl50.  Scored by
  build_gl51/tools/score51.py (score50's cost and sides); output in build_gl51/score51.out.
- gl51 - gl50, all 13 windows: ME +7.59 ms a picture (walk +0.71), main +4.72; I-misses a picture ME side +37,492, main side +23,385.
  Half rate: ME +7.68, main +3.89.  Full rate: ME +7.31, main +7.50.  On the 8 R-off windows against gl49: gl51 ME +10.20, main +4.74
  (gl50 - gl49 there: ME +2.73, main -0.06).
- Read: an order is tied to the code it was searched on.  With gl50's profile the functions have other sizes, so s2q's list puts them
  on other cache sets, and both sides lose.  "gl49's order" on gl50's objects is NOT gl49's layout (section 3's address note).
- So the refresh fix needs one of:
  (a) gl49's PROFILE as well: compile with gl45's gcda through gl46-gl49's mount-namespace trick (build_gl49/ns49.sh) and link with s2q.
      Changed functions lose their profile; the rest get gl49's sizes back.
  (b) A new search that keeps the ME's code apart: a second I-cache for ME code in layout_sim41 and PspProf.
  Each is a build of its own, NOT done here.  Until then, gl50's own order (ord_c/s2) is the better base [C model: gl50 beats this
  link by 7.6 ms ME].
- build_gl51/psp (and psp_t, psp_b) stay for a look; they are not a base.  Disk: build_gl51 402 MB, 2.1 GB free.  Nothing deleted outside
  build_gl51; build_gl46 untouched.

## 6 2026-11-30 21:19 UTC: gl51 BUILD (worker): set-up
- Task (lead): implement M51 bits 1 / 2 / 4 per section 4 (bit 8 folded into bit 2), prove each on the x86 twin (hashref = gl50's,
  every "picture:" line equal: md5 with natz 2debf225 for m51 = 0), then the PSP build (gl50's profile via the ns trick, gl50's order
  ord_c/s2), schedule, gates, reader rd51pc.py, package build_gl51/deliver + MGS2T_gl51.zip.  No delivery.
- Tree /home/claude/t52 = cp -a t51 (21:19).  Disk 2.1 GB free.

## 7 2026-11-30 21:44 UTC: step 0 and bit 1 PASSED on the twin [C twin]; bit 2 scope; bit 4 left out
- Twin tw52 (t52 as of 21:31; boot md5 2d15d2a1), arms through the ME walk (MGS2_NAT_LW=2, gl50's delivery keys, every frame's
  digests vb 24000-32000 as runs51.sh; build_gl51/runs52.sh), against build_gl50/tw/x86 lw50:
  m51z (no word): hashref = lw50; "picture:"+"natz:" md5 2debf225 = lw50's; 14,944 list lines.
  m51c1 (MGS2_M51=1, MGS2_M51_CHK=1): the same; check compared 3,119,248 look-ups, differing 0 (vb >= 30500: 497,153, 0).
  m51u1 (MGS2_M51=1, use): the same hashref and md5; answered 3,119,248 of 3,650,954 look-ups that passed the one-entry memo
  (85 %; vb >= 30500: 497,153 of 592,380, 84 %); stale by generation 952; by mode, entries, CLUT rows, CLUT id: 0.
  (The lead's 29,890 = the picture plus natz lines; the list lines are 14,944.)
- Bit 1 as built (ge/gelive.c gl_tex, ge/texcache.c tk_m51_*, ge/gsup2.c gu_m51_rows / gu_m51_same): a per-picture table of 256
  answers keyed by (TEX0, CLAMP, TEXA) as the look-up sees them, each holding the cache's record (texcache.h TkM51: the entry and
  palette entry ids, uf_gen, the cache's mode word, and the CLUT's identity).  CHEAP CLUT IDENTITY: DONE, exact by construction: the
  CLUT row words the look-up reads (1 row for 16 entries, 2 for CT32/CT24: csa & 31, or csa & 15 and +16) plus the named loads' ids;
  256-entry palettes compare gu_clut_id's value.  A hit replays the Ent touches (ent, then palette ent) and pal_ma, in today's order;
  add_tex runs as today.  Stale: uf_gen moved (any transfer, local write, drawn mark or failed draw), or the cache's mode words
  (tk_blk, tk_flags, tk_t16, tk_umemo, tk_ufront: TkCache.sw).
- BIT 2, scope as built (the plan's full PassCook is NOT built): the lane calls' A+D packets decoded in line (ge/xlate.c kick_ad:
  one PACKED GIF tag, EOP, no PRE, NREG 1, descriptor A+D, NLOOP 1..64 -> the same gf_reg / gs_write calls in gif_qw's order, the
  same xl_gs_gen and counts, the path's end state; any other packet goes to kick_vm).  Exact by construction; check mode
  (MGS2_M51_CHK=1) records kick_vm's (register, value) pairs and compares.  NOT done, and why:
  (i) per-group CLUT loads skipped: rows of different CSA ranges accumulate in the CLUT buffer, so a skipped load is not replayable
  without rebuilding the rows; the load's memo path (ld_now + rows) is already its cheap form.  (ii) one drawn mark per run: needs a
  PROOF on dt_clock stamps (the LRU's order) not run; gl35's K1 keep stays the drawn-area path.  (iii) XcGs / xc_state from a cook
  (the plan's bit 8 remainder): xc_gs_ + xc_state are ~80 instructions a pass, about -0.3 ms [I]; not worth a key check.
- BIT 4: LEFT OUT of gl51.  Not attempted: the VU-memory proof (every non-native call after a native run compared on the words it
  reads) and the held-call build from the stub record are each a build of their own; this build ships bits 1 and 2 only.

## 8 2026-11-30 22:00 UTC: bit 2 PASSED [C twin]; the PSP build p51 linked, gates passed
- Bit 2's first form (one PACKED tag, NREG 1, A+D only) took NO packet: every native A+D packet has NREG > 1 or NOP descriptors
  (twin counters: 15,896,065 of 15,896,065 rejected on "NREG / descriptor").  Widened (ge/xlate.c kick_ad): any NREG whose
  descriptors are all A+D (0xe) or NOP (0xf), NLOOP x NREG <= 64 quadwords, PRE taken as gif_qw takes it, every quadword read through
  vmq as gif_qw reads it.  Twin tw53 (t52 at 21:55; boot md5 0f8afb19), runs52.sh against lw50:
  m51z: hashref = lw50, md5 2debf225.  m51c3 (bits 1+2, check): hashref = lw50, md5 2debf225; texture check 3,119,248 compared,
  0 differ; A+D check 15,896,065 compared, 0 differ.  m51u3 (bits 1+2, use): hashref = lw50, md5 2debf225; 15,896,065 A+D packets in
  line (100 %; vb >= 30500: 722,316), 0 the generic way; texture answers as m51u1.
- PSP objects (build_gl51/mku51.sh, mkx51.sh; ns51.sh binds build_gl51/m52 -> t52 over build_gl50/m): every ME-safe ge object,
  ge_fxthin, xl_psp, main_psp compiled again with gl50's command lines and profile.  THE NAMESPACE TRICK HOLDS: the 10 unchanged ge
  objects came out byte-equal to gl50's u50n after nobrk49.py.  ge_xconv.o differed only by t51's probe split of xc_gs (x86-only code):
  t52's xconv.c now compiles t50's function on the PSP and ge_xconv.o is byte-equal to gl50's again.  Replaced in u51 (text bytes,
  gl50 in brackets): ge_gelive 19,660 (18,112), ge_gsup2 44,984 (44,636), ge_texcache 14,564 (13,128), ge_xlate 44,210 (42,634),
  ge_xme 9,352 (9,320), xl_psp 162,449 (160,049), main_psp (title only; code equal to gl50's).
- Link (fl51m.sh / rl51m.sh, gl50's order build_gl50/ord_c/s2, padld build_gl50/padld): pads RO_PAD 0xfe9 ME_PRE 0x1d80 ME_PAD 0x1580
  XL_PAD 0x1d0 END_PAD 0x540 (padfit42 against gl45's ELF: every section at the target's offsets); linked twice: 10 of 10 files
  byte-equal; imports 134 / 134, 0 differences (g4 against gl50); xme_me_chk, xme_rest_chk, mesec_chk, me_call_chk PASS; 23 wraps,
  0 undefined.  ELF text 4,589,721 (gl50 4,581,117); _end 0x0b263900 (gl50 0x0b261900: +8 KB of heap).  EBOOT 808f3a07.
- Schedule (tools/sched51.py, cfg/mgs2_gl51.cfg by mkcfg51.py): gl50's pokes, dry words, pad and digests, so hashref = gl50's.
  Half rate plain R off: t65 m0, t66 m1, t67 m0, t68 m3, t69 m0.  Half rate dry R on: t70 m0, t71 m1, t72 m0, t73 m3, t74 m0.
  Full rate: t75 m0, t76 m3, t77 m0.  Walk with digests: t78 m0, t79 m3.  Each M51 turn against its two m0 neighbours.
- Running: twin references sch51 / sch51d / h051 (runs51s.sh, tw53); emulator f2 + fh1 (fin51d.sh a) on pk51.

## 9 2026-11-30 23:34 UTC: the layout regression fixed; gl_tex's profile kept; bit 2's kick shape; twin re-proofs; final link and model
- The regression [C model, model51m.sh / tools/score51m.py on gl50's windows]: gl51 in gl50's order (EBOOT 808f3a07) against gl50 on the
  5 windows with the same work (M51 0: t65 t67 t69 t75 t77): ME +9.95, main +3.95 ms a picture, ME I-misses +44,629 a picture.  Causes:
  (1) grown functions in gl50's order shifted all code after them (I-cache sets: 16 KB 2-way, 64-byte lines, set = address mod 8 KB);
  (2) gl_tex LOST gl50's profile: its control flow changed (arcs 69 -> 110) and the compile's -w hid the coverage-mismatch warning;
  (3) GCC outlined kick_vm (4 call sites after kick_m51; gl50 inlined it at 2).
- Fixes (each relinked and modelled; old model outputs kept in build_gl51/model_o1..o4):
  1. tools/padord51.py -> build_gl51/ord51: each order entry of a changed object whose size changed becomes a pad of gl50's size in its
     place, and the entry moves before the pin line at its gl50 address mod 8 KB ('. = . + ((M - .) & 8191);' with M taken relative to
     .text's start 0x880403c: '.' is section-relative there; ABSOLUTE(.) broke the link with relocation overflows).  New hot functions get
     a place by env P51_NEW (ord51/p51_new.txt): kick_ad at 0x0bc0 (the coldest ME-side 1.4 KB window of gl50's model, tools/coldset51.py),
     gl_tex51 at gl_tex's sets (0x11cc: gl_tex is idle in M51 turns), the bit-1 helpers tk_m51_* / gu_m51_* at 0x0180-0x083c.
     Result: every function of the ordered part not resized keeps gl50's ADDRESS; 3,545 of 4,318 same-size functions keep gl50's address
     mod 8 KB (the 773 others are in the unordered tail behind grown per-turn code).
  2. ge/xlate.c: kick_m51 makes one kick_vm call, kick_ad noinline: kick_vm is inlined again as in gl50.
  3. ge/gelive.c: gl_tex = gl50's function unchanged (disassembly equal to gl50's .text.hot.gl_tex), gl_tex51 = the M51 copy (noinline),
     gl_tex_d picks by f->m51 & M51_TEX at both call sites.  GCC matches a profile by the function's name and control flow, and each new
     call adds an arc; xl_psp_frame, mq_frame, nat_tline, nat_t0set (main side, once a frame or a turn) lost their profile: left so.
- Twin tw55 (t52 at 23:05 UTC, boot ecca4fbb) through the ME walk against lw50: m51z, m51c1, m51u1, m51c3, m51u3: hashref = lw50,
  "picture:" + "natz:" md5 2debf225 (14,944 list lines) [C twin].  Check modes: texture 3,119,248 compared, 0 differ; A+D 15,896,065
  compared, 0 differ.  Use: 3,119,248 of 3,650,954 look-ups answered (85.4 %); 15,896,065 A+D packets in line, 0 the generic way.
  Schedule references on tw55: sch51 and sch51d hashref = gl50's, sch51d md5 2debf225 = sch50d; h051 = h050.  (tw54, the kick change
  alone: m51z / m51c3 / m51u3 the same.)
- Scoring fix: score51m.py took a function's object from its NAME; gif_qw is defined in boot_rt.o and in ge_xlate.o, so the ME's gif_qw
  was counted on the main side (score50's split had the same fault: gl50's model "ME" lacks the ME's gif_qw).  Now by (name, size).
- Final link build_gl51/p51 (ORD=ord51, u51): EBOOT 7a431e07; pads RO 0x3a9 ME_PRE 0x1d80 ME 0x1580 XL 0x1d0 END 0x540; linked twice
  10 of 10 equal; imports 134/134, 0 differences; mesec_chk, xme checks, me_call_chk PASS; 23 wraps, 0 undefined; _end 0x0b269900
  (gl50 +32 KB: pads and the mod-8K gaps of the moved block).
- Model, final [C model; ms a picture; the PSP has given 0.5-0.7x of ME model figures]: same work gl51 - gl50 ME +0.92, main -0.17 (ME
  I-misses +1,006).  M51 1 at half rate (t66, t71): ME -0.65, main +0.09.  M51 3 at half rate (t68, t73): ME -3.17, main +0.05.  M51 3
  at full rate (t76): ME -3.08, main +0.36.  On the way (same work, ME): gl50 order +9.95; pad order +2.90; mod 8 KB +2.43; gl_tex split
  +0.97; helpers placed +0.92 (the last with the scoring fix).  In M51 turns gl_tex51 and the helpers run without a profile (their
  I-misses are the cost: bit 1's pair alone is small).
- Deletes (my own, literal paths): build_gl51/p51, p51_t, p51_b before each relink; ord51 versions moved to the scratchpad.

## 10 2026-11-30 23:55 UTC: gates PASSED on the final EBOOT; package; attic mirror
- Package build_gl51/pk51 (pk51.sh) from p51: EBOOT 7a431e07.  Emulator (fin51d.sh abe, fin51e.sh against the twin tw55):
  f2 / f3 / fh1 / fe: 61 hash lines to vb 30,500, 0 differ (= gl49's), 5 after, 0 differ (= sch51); fh0: 66 lines, 0 differ against
  h051.  Every picture / content line of the whole run against gl50's emulator run of the same kind: lists, counts and content equal; the
  'frame' field differs (f2 / f3 / fe 100 lines from vb 31,801; fh1 1,560) only through the image end's addresses (+32 KB), as gl50 against
  gl49; fh0 0 differ.  fh1 against the twin's sch51d: 0 differing non-native frames but gl48's known 26007; fh1 against fh0: 0.
  turnchk PASS; 10 pokes; dry49 lines as gl50 (2150 / 100 / 100 / 50 in t70-t74, name misses 0); fpu49 9 threads 00000e00 > 00000000,
  flags none; div49 0; END TEST off; fe hash lines = f2's.  M51 on the emulator: look-ups 237,499, answered 199,255, A+D packets in
  line 196,444, the generic way 0 (f2 = f3 = fh1 = fe; fh0 237,901 / 199,657 / 216,444).  Heap: the hooks' lowest room + top 262 KB
  (gl50 322, the first gl51 link 286; gate 32 KB); the break's worst moment in the route 231 KB of room; 0 textures refused.
- Reader rd/rd51pc.py made again from the new emu_f2 (mkpc51.py); on emu_f2 every section reads; M51 CHECK none; the emulator's
  pairs (a check, not a speed): bit 1 half ME +0.06, bits 1+2 half ME -3.26, full ME -3.92 ms a picture; STOP LINE (emulator) NOT MET
  18.84 against 18.3 (M51 0 half: 19.62).
- Deliver: build_gl51/deliver (16 files; MANIFEST.md5 f504d6e5; EBOOT 7a431e07, README.txt 813b6662, rd51pc.py 1b26c6a6, rdbbox.py =
  gl50's fa63aa7e, hashref a30952c1 = gl50's, pad = gl50's) and build_gl51/MGS2T_gl51.zip (bbb0a46f; 16 entries under MGS2T_gl51/,
  each equal to deliver/).  NOT delivered (the lead copies it).
- Attic (this folder): README.txt, harness_draft.md, MANIFEST_gl51.md5, src/ (13 diffs t50 -> t52), scripts/ (build_gl51's *.sh, tools/,
  rd/, cfg/, cfg_emu/, ord51/p51_new.txt; the order itself = padord51.py on build_gl50/ord_c/s2 with that P51_NEW).
- Kept in the container (my own, deletable): build_gl51/model_o1..o4 (earlier model runs), emu_o1 (the first EBOOT's emulator runs),
  tw52..tw55 twins (tw55 is the reference), psp / psp_b / psp_t (the first gl51 link).  Deleted: none beyond section 9's relink folders.

## 11 2026-11-30 23:5x UTC (lead): decision and disk
- gl51 is NOT delivered on its own: bits 1+2 are exact but small (model ME -3.17 a picture at half rate, ~-1.6..-2.2 on the PSP [I]),
  and the people's stop line (18.3) cannot be met on the byte-equal bar. Its code stays as gl52's base (M51 bits 1+2 for the ship and
  as an A/B), and the next build draws the people natively (E5 standard: game hashes equal, other chains' GE lists equal, the people's
  draws checked by content and shots), as told to Ffm on 2026-11-30 20:3x.
- Disk freed by the lead (not referenced by any script of gl45-gl51, checked with find -lname and the scripts' paths): deleted
  build_gl44/{lay,model,pgochk_u,rh,rh3} and build_gl43/{model,rh,lay}; 3.4 GB free after.
