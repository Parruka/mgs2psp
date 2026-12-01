# gl53 state (the SHIP from draw lists built once with its OWN textures; worker; design + x86 twin + model first, PSP build only if the gate passes; NO delivery)

## 0 2026-12-01 (UTC, session start ~01:40): set-up
- Task (lead): S53 = chain 3 (P04 ship, stub 0x1214a0, NGE-cooked) drawn from GE lists built once per mesh with textures converted once
  per texture record (own store, outside the emulation's texture cache); per picture only matrices + one CALL per list at chain 3's place;
  the emulation's shared state replayed only at the run's end; switch MGS2_S53 (+ per-turn cycle).  Bar E5: (a) hashref equal on the whole
  route, (b) PPSSPP shots by numbers vs gl52 at deck frames (differences small + explained; DEVIATIONS draft for visible ones; other chains'
  lists differ only via texture-cache/shared-state words), (c) as gl52.  GATE (model, gl50's windows, half rate rain): ship ME with S53
  <= ~5 ms a picture and ME total <= ~85, else stop + write why + report (no build).
- Read: method skill, memory, gl52 state (all), gl51 design_me_state + state 4-11, gl50_psp_read, native_ge_renderer_design, hd_study seam.
- Trees: t53 = gl52 (untouched).  New tree /home/claude/t54 = cp -a t53 (below).  Build folder /home/claude/main/build_gl53.
- Disk at start: 2.8 GB free.

## 1 2026-12-01: the design as decided (phase 1 "thin"; phase 2 "compact" only if thin misses the gate)
- Switch: S53 bits in the M51 word (MGS2_M51 / MGS2_M51_CYCLE, carried as M51/N52 to the ME in begin bits 25+): 0x10 S53 thin,
  0x40 ship left out (MODEL ONLY: ship cost = arm - arm with 0x40).  Masks widened 15 -> 0x7f (xme.c begin, xl_psp.c m51_at).
- Unit = one lw_nat run (the ship groups whose keys lie before the next packet-memory tag; a call never splits).  A run S53 cannot take
  whole (form, decline) goes today's path; the emulation state is consistent at run boundaries.
- Per run: groups in order; the half's block/material/header kept as POINTERS (no VU copies); per group: the cooked STATE by
  (state before, material pointer, template PRIM) -> state (transition memo; first state of a run by the incoming registers' image).
  A cooked state = the GS register image after the record's A+D, its XcGs, and its texture (cache entry PINNED: never evicted while
  cooked; valid while the texel and CLUT pages' signature (gu_pages_sig) equals the cook's, checked at its first use in a picture).
- Per call (key): VcXform from the block in guest memory (same bits as the VU image's: same function, other pointers).
- Per group: count/alpha checks as xc_nge_try, cut (xc_off on the cooked box), depth range as today (cut: xc_df0_zr rules; drawn:
  xc_nge_batch rules), drawn: the same native batch (GerXform + NgeTail, xc_state from the cooked XcGs), texture index by add_tex
  with today's key at its first use in the picture -> the GE list words equal today's (proof: list digests = 2debf225).
- Run end (once): VU memory (each half's last block, header, material; streams through the same lazy descriptors), path-1 GIF end
  state, GS registers (last value of each written; TEX2 merge), the PRIM, gs/vm generations, CLUT loads (each distinct load once,
  in order of last use), drawn areas once per context.  Nothing per group.

## 2 2026-12-01 ~01:45 UTC: PAUSED by the owner (coordinator's word, 01:44).  Clean stop; resume notes
State: design done (section 1); NO S53 code yet; no model run, so the GATE IS UNTESTED (no [C model] figure for S53).  Nothing running.
- Trees: /home/claude/t53 = gl52 (untouched).  /home/claude/t54 = t53 + ONE change: ge/xlate.c, an x86-only probe (#ifndef __psp__,
  env MGS2_S53P=1; s53p_note/s53p_print before xl_p04_fast, called after xl_nf_n[0]++).  It is off unless the env is set: the
  lists stay byte-equal (below).  Keep it or drop it when coding.
- Build folder /home/claude/main/build_gl53 (31 MB): tw53.sh (twin build from t54, ~1 min), tw_run53.sh, runs53g.sh (arms: z base,
  p probe, m<hex> MGS2_M51=<hex>, n<hex> N52 + M51), tw/x86 (twin boot 32d7a94e, outputs out_z/out_p .log.gz, hashref_z/p).
- Twin results [C twin, 01:36-01:41]: z and p: hashref = lw50; picture+natz md5 2debf225 (= lw50); 14,944 list lines.
- Ship record facts [C twin, probe p, whole route, 1,052,692 fast ship groups]: every record's A+D = exactly TEX0_1, CLAMP_1, TEX2_1,
  ALPHA_1 (NLOOP x NREG 7, 3 NOPs); T only 0x040 / 0x220 (526,056 / 526,636); FULL (block carried) 330,104 (~31 %), and every carried
  block's template has PRE (so PRIM comes from the block); 3,546 distinct material pointers; TEX0 psm 0x14 (973,695) or 0x13 (78,997),
  CLD 0; TEX2 always psm 0x13 CLD 4 (so after the merge every ship texture is T8 and its CLUT load is "load if CBP != CBP0").
- Consequences for the code (decided after the probe): the state after a group = f(material, template PRIM, the run's base registers)
  (records rewrite the same four registers fully; FRAME left out of the key) -> state table keyed (mat, PRIM), ~12 B/entry, XcGs
  de-duplicated (gl51: 129 keys), textures ~65 a picture; heap budget ~60 KB (gl52 worst moment 199 KB, gate 32 KB).  No GS registers
  need storing per state: the run's final values are the LAST group's record (+ its block's PRIM).  CLUT at run end: simulate CLD 4
  with a local CBP0, replay each load that happened once in order of last use (CLD forced 1), then set CBP0 (needs a gsup setter).
- Texture plan (replaces "pinned + gu_pages_sig" in section 1): CAPTURE, not cook.  A run with any drawn group whose state has no
  valid texture goes today's path and its lookups are captured (frame index -> f->tkey/tdata/tpal/tsize/o.t, plus k.ent/k.pal_ent
  from gl_tex/gl_tex51); valid while (a) the texel + CLUT pages' write seq (GuMap.pg) is not newer than the capture, (b) the cache
  entries are alive with those ids (as tk_n52_ok, without gen), (c) cache settings (sw) unchanged; capture only when the CLUT buffer is
  "fresh" (its canon load's pages unwritten since that load, as ld_now); at an S53 run start whose first CBP == CBP0, require the
  buffer fresh too, else today's path.  One touch per texture per picture keeps the LRU.  No pinning needed (evictions 0 on route).
- Per run: pre-pass (form as xl_p04_fast/f1 checks, NGE reference present, q->nv == header n, xc_a2(alpha from VU 0x03) == q->alpha,
  base registers equal the table's, UD room, textures valid; per call VcXform from the guest block via a pointer copy of vc_xform;
  per group the cut by xc_off on q->box); then emission in xconv (xc_df0_zr / xc_zr_df0d / xc_nge_batch's code on statics Dx, Dn,
  Dbox, Dvp, Dnge) and gelive (gl_call's lit_ok/held resets, the held-flush rule, gb_room, gb_xform_in, add_tex at first use a
  picture); then the run-end replay in xlate (VU: each half's last block / header / material by nf_copy, streams by the fast path's
  UD descriptor code oldest-first with later longer streams covering; G[1] end state; gr/F.gr of the 4 registers + TEX2 merge; PRIM
  by gs_write + gf_reg; gf_unknown; CLUT as above; gf_drew once per context; vsrc0/V.tops/V.dbf parity; xl_vm_wgen++, xl_gs_gen++).
- Next steps when resumed: (1) code the above in t54 behind M51 bit 0x10 (+0x40 ship-skip, model only); widen M51 masks 15 -> 0x7f in
  ge/xme.c (begin read) and psp/xl_psp.c m51_at; (2) twin arms z / m10 / m40 / n1b(+10): target hashref = lw50 and md5 2debf225 with
  m10; (3) PSP model build (gl50 profile via the namespace trick, padord51 order) and model on gl50 windows (build_gl52/model52m.sh
  pattern): ship = m10 - m40, gate ship <= ~5 and ME <= ~85 [C model]; only then the gl53 build (task message).  Estimate so far
  [I, basis: gl50 per-group split + ~250 drawn / ~360 cut groups a picture]: thin ship ~4-4.5 ms a picture, UNVERIFIED.
- Deletes: none.  Disk 2.8 GB free.

## 3 2026-12-01 01:45 UTC: pause CANCELLED (coordinator: owner says continue); resumed from section 2's next steps
- 02:00 code written in t54 (phase 1 thin), behind M51 bit 0x10 (0x40 ship left out, model only):
  ge/gsup2.c+gsup.h (gu_seq, gu_pages_since, gu_cbp_get/set, gu_clut_fresh), ge/texcache.c+h (tk_s53_find/ok/touch/sw), ge/vu1conv.c+h
  (vc_xform_p), ge/xconv.c+h (xc_s53_gs, xc_s53_cut, xc_s53_grp), ge/xlate.c+h (xl_s53_form, xl_s53_vq, xl_s53_end; probe s53p),
  ge/gelive.c+h (struct GlS53 ~56 KB from gl_init, gl_s53_run, s53_cook, gl_s53_cap learn hook in gl_call, gl_s53_n counts),
  ge/xlme.c (lw_s53 + hook in lw_nat), ge/xme.c (begin bits 25+ & 0x7f), psp/xl_psp.c (m51_at & 0x77, "s53 vb" turn line),
  boot/xlive_chk.c ("s53 turn" line; twin walk given the twin's frame: nlw_p.glf/now).
- Twin z after the code: hashref = lw50, md5 2debf225 [C twin].  First m10: everything declined "picture not drawn" (the twin's walk
  XmPic had no frame) -> fixed (nlw_p.glf = &glf, now = gb_now), m10 re-running.

## 4 2026-12-01 ~02:30 UTC: resumed after the container restart (new worker); why m10 took nothing
- Files intact (t54, build_gl53).  m10's log (out_m10.log.gz, run with MGS2_S53D) [C twin]:
  - "declined: record": the records write CLAMP, TEX2, TEX0, ALPHA in that order (TEX2 BEFORE TEX0); s53_cook required TEX2 after
    TEX0 (o16 < o06 -> -1), so every record failed.  Also wrong for the CLUT: the run took CLD/CBP from the FINAL TEX0 (= the record's
    TEX0, CLD 0), but the load comes from the TEX2 write (psm 0x13, CLD 4).  gu_clut_load reads only bits under TEX2's mask (+ TEXCLUT
    for CSM 1), so each record's load is a function of the record alone.
  - "declined: group form": runs whose first group has MSCAL 0x140000f0 (not the fast 0x1be form; today's path takes them by
    xl_p04_core).  Seen as short runs (1-7 groups); mixed runs UNKNOWN yet (stats added, below).
  - Tries begin at vb ~29046 because this twin run draws pictures only from there ("bound" lines: frames 17 in 29000-29100, then 50
    a turn), not a fault.  ~4 runs a picture are tried (2 form, 2 record), each run up to 256 groups a piece.
- Next: s53_cook takes either order (final TEX0 = record TEX0 when TEX2 comes first, else the merge), keeps the record's one CLUT load
  (TEX2's, or TEX0's when it has CLD 1-5; both: not taken) as st->ld; the run simulates CLD 4 from st->ld and requires, for a drawn
  indexed texture, that the buffer's CBP equal the texture's; then re-run m10.
- 02:26 m10 after the record fix (tw boot ff6fc610, gelive + xlme rebuilt; MGS2_S53D stats) [C twin]: hashref = lw50, md5 2debf225;
  "declined: record" gone.  Now each picture: 2 runs "declined: texture changed" (textures learnt 100 a turn, the same ones invalid the
  next picture) and 2-3 "group form".  Pieces (whole route): 10,317 = all fast 3,073, none fast 6,737, mixed 507 (494 fast first, one
  change of form); groups fast 427,838 (81 %), other (MSCAL 0xf0) 97,752 [C twin].  Ends still 0.
- Next: find which test of s53_tx_ok fails every picture (suspect the page write seq: the pages are re-uploaded each picture with the
  same identity; today's gl_tex memo uses gu_pages_sig, the uploads' signature); take a fast-first mixed piece's prefix.
- 02:30 code: (1) texture validity = no page written since the learning, else the texel and CLUT areas' gu_pages_sig equal to the
  learnt ones (today's memo rule, texcache.c tk_get_um); (2) lw_nat: S53 takes the fast-form PREFIX of a piece (lw_s53_form), today's
  path the following groups not of the form (goto s53_again), then S53 again; nr/f1 only for a run S53 never touched.
- 02:34 m10 (tw 634006ce) [C twin]: hashref = lw50, md5 2debf225.  Textures: 3,115 checks by signature all equal, 0 failed (pages are
  re-written every picture with the same identities).  S53 TAKES runs at vb 24100-25000 (e.g. t3: 48 runs, 2,714 groups, 2,320 cut;
  801 CLUT loads replayed) with the lists still byte-equal.  On the main deck (vb 29000-32000) still 0: of the 2 form runs a picture,
  one "declined: CLD", one "texture not learnt" ("learn: pages" ~9 a picture: gu_pages_sig gives no identity at the learning).
  Debug run m10f (tw 038a9a2f) prints why.
- 02:39-02:45 [C twin, all with hashref = lw50 and md5 2debf225]: m10f's debug: the main deck's "CLD" declines were the run's CLUT-load
  cap (S53_NLD 64; runs switch CBP up to ~256 times) -> 256, distinct loads by one backward pass; "learn: pages" = gu_pages_sig reason 2
  (a page's blocks hold different records: palettes uploaded one by one) then reason 3 (a block holds a LIST of records) -> new
  gsup2.c gu_blocks_sig (block by block, lists walked as state_id walks them; plain final records only), used when gu_pages_sig gives 2
  (GlS53Tx.bk).  m10g (tw 62f33f71): CLD declines 0; 18,040 texture checks by signature, 0 failed; first main-deck ends (vb 31900:
  10 runs, 2,560 groups).  m10h (tw 93e70239, lists walked) running.
- 02:50-02:55 [C twin, hashref = lw50, md5 2debf225 each]: m10h (lists walked): main-deck runs drawn but the big run (~250 groups)
  declined "texture not learnt": remaining learn failures = reason 4, a DRAWN record in the CLUT blocks' lists.  Today's palette
  path refuses only a LOST identity; a drawn record enters a load's identity as a constant (state_id) -> gu_blocks_sig(drawn_ok) for
  every CLUT area (texel areas still refuse drawn records: today they are render targets).  m10i (tw 94944d03): main deck 100 runs /
  ~12,900 groups drawn a turn (2 runs, ~259 groups a picture; ~10,700 of them cut), 1,100 CLUT loads replayed a turn; 64,536 texture
  checks equal, 4 refused; 1 run a picture "declined: transforms" (S53_MAXX 64: the halves alternate, so one "last block" pointer
  made a transform at nearly every group) -> a transform per half (lastb[2]/lastx[2]), S53_MAXX 128 (21.5 KB static).  m10j running.
- Model prep: build_gl53/m54 (links to t54, scripts from gl52's m53 with B=build_gl53), ns53.sh, mku53.sh (gl52's with gl53 paths).
- 02:59 m10j (tw 8b77abbf) [C twin]: hashref = lw50, md5 2debf225; S53 TAKES every form run on the main deck: 200 runs a turn (4 a
  picture), ~28,000-29,000 groups a turn (~570 a picture, ~305 of them cut), ~2,200 CLUT loads replayed a turn (~44 a picture against
  ~1,100+ a picture made today), declines 0 (one "texture not learnt" in t79).  Not taken: the MSCAL 0xf0 groups (today's path between
  pieces).  91,658 texture checks by identity, 4 refused.
- 02:59 proof arms z m10 m40 n1b (no debug env) running: runs_proof1.log.  Schedule tools: tools/sched53.py (delivery: S in t66 t68
  t71 t73 t76, 0x13 + N52 in t79; model: X = 0x40 in t68 t73), tools/mkcfg53.py -> cfg/mgs2_gl53.cfg, cfg/mgs2_gl53m.cfg.

## 5 2026-12-01 03:04 UTC: TWIN PROOF with S53 taking the ship [C twin, tw boot 8b77abbf, runs_proof1.log, no debug env]
| arm | hashref | picture+natz md5 | S53 (whole route) |
|---|---|---|---|
| z (nothing) | = lw50 | 2debf225 = lw50 | - |
| m10 (S53) | = lw50 | 2debf225 = lw50 | 6,208 runs drawn, 854,053 groups (470,834 cut), 69,629 CLUT loads replayed |
| m40 (ship left out, model only) | = lw50 | 8103ab24 (differs by design) | - |
| n1b (N52 + M51 1+2 + S53) | = lw50 | 2debf225 = lw50 | as m10; N52 18,778-20,159 native groups a turn at the end |
- t65-t69 (vb 30,500-30,999, 250 pictures), m10: 1,000 runs (4 a picture), 140,259 groups (561 a picture, 306 cut), 10,939 CLUT loads
  replayed (44 a picture).  Declines on the whole route: 2,207 "picture not drawn" (vb 25,100-25,900: the twin draws no picture there),
  161 "texture not learnt", 100 "no reference", 16 "texture changed", 4 "transforms"; 195 table resets (vb 24,000-25,000).
- So the lists ARE byte-equal by design (bar E5's fallback not needed): S53 writes the same GE words as today's path.
- Next: PSP objects (mku53.sh -> c53, u53), order ord53 (padord51 + the S53 block), link p53 (rl53m.sh), model m1 m2 (model53m.sh).
- 03:05 mku53.sh failed at ge_gelive.o: gelive.c included natsnap.h (NatGrp) only for x86 -> now on both sides (types only).
  DELETE: /home/claude/main/build_gl53/c53 (the failed partial compile of 03:04, 3.8 MB; made by this session).  mku53.sh again.

## 6 2026-12-01 03:15 UTC: PSP objects, gl50's profile kept (model prep)
- mku53.sh (03:05, second try) built u53.  Profile check (tools/pwchk53.sh: the changed objects compiled again with the profile
  warnings on, against gl52's same compile): NEW losses of gl50's profile in gl53 [C, psp-gcc warnings]: gl_call (the learn hook's
  branch), lw_walk and lw_nat_end (lw_nat, always inlined, has S53's branches); xconv's IPA changed: .text.hot.xc_off.constprop.0
  gone (xc_s53_cut calls xc_off with other arguments), xc_df0_zr and xc_nge_batch out of line (second callers in xc_s53_grp).
- Fix (gl51's way, as gl_tex / gl_tex51): lw_nat, lw_nat_end and lw_walk = gl52's code unchanged; S53's copies lw_nat53,
  lw_nat_end53, lw_walk53, picked in xm_walk by M51 0x50 (xm_walk loses its profile: once a transfer); gl_call's hook = plain stores
  (no branch), the learning done in lw_nat53 after each declined group; xc_s53_cut through Dx as xc_df0_off; xc_s53_grp's own copies
  of the two helpers.  Then twin m10 again, u53 again, the check again.
- 03:25 Done in t54 [C, tools/pwchk53.sh: no function loses gl50's profile beyond gl52's own losses; every gl52 .text section kept]:
  gl_call: plain stores (s53_gr/el/bf/bt, GlFrame's end) and gl_s53_learn after each declined group (lw_nat53); lw_nat = gl52's code;
  lw_nat53 / lw_nat_end53 / lw_walk53 with ALWAYS-INLINED copies of the walk's helpers (lw_lanes.h included again under renaming
  macros; lw_q, lw_run, lw_seen, r50_seen, r50_scan, lw_tp copied), because a second caller made GCC put lw_q, lw_run, lw_seen,
  lw_p04, lw_p06, lw_fx, r50_scan, r50_seen out of line (lw_walk 0x57f0 -> 0x3a64); xm_walk calls lw_walks[(xl_m51 & 0x50) != 0]
  (no branch: keeps its profile; +0x50 B).  xconv: xc_s53_cut through Dx; xc_s53_grp's copies of xc_df0_zr / xc_nge_batch always
  inlined (IPA ICF had folded the plain copies with the originals).  lw_walk / lw_nat_end code = gl52's but .bss offsets.
  Size changes vs gl52: gl_call +0x34, xm_walk +0x50, gl_init +0x14 (the rest equal).  Twin tw 186807d0: proof again (runs_proof2.log),
  then m010 with MGS2_S53D (learning check "s53l": registers at the call vs after its group).
  DELETE: /home/claude/main/build_gl53/c53 and /home/claude/main/build_gl53/u53 (mku53.sh's of 03:05, 73 MB; made by this session).
- 03:30 proof 2 (tw 186807d0, runs_proof2.log) [C twin]: z, m10, n1b hashref = lw50 and md5 2debf225; m40 hashref = lw50, 8103ab24
  (by design).  Order ord53 (padord53.out: P51_NEW = gl51's + gl52's N52 block + S53: a 22 KB block from mod 0x18c0, coldset52.py
  268.6 % vs mean 277.3 %: placement barely matters; lw_walk53 / lw_nat_end53 at lw_walk's / lw_nat_end's mods); link p53 (fl53m.sh:
  trial, padfit, final, again): EBOOT 7bd4e9de, gates PASS, BUT image end 0xb28b900 = gl52 + 112 KB (code ~64 KB, mod gaps 20 KB,
  statics) and GlS53 is 74 KB of heap: gl52's worst heap moment (199 KB free) would fall to ~13 KB [I, by subtraction] < the 32 KB gate.
- So (03:35): GlS53 tables 768/2048/128 -> 384/1024/96 (74 KB -> ~49 KB; the deck uses 129 states, 65 textures [C twin]) and the S53
  functions left OUT of the order (unordered tail: no mod gaps).  p53 / u53 / ord53 to be made again; twin proof 3 after the change.
- 03:34 m010 with MGS2_S53D (tw 186807d0) [C twin]: hashref = lw50, md5 2debf225; "s53l: learnt calls 9062, registers changed after
  the call 0" (learning after the group = at the call); 91,658 texture checks by identity, 4 refused.
  DELETE: /home/claude/main/build_gl53/c53, u53, p53, p53_t, p53_b (this session's, 03:26-03:29, ~277 MB); ord53 moved to the
  scratchpad (ord53_v1); padord53.out, fl53m.out renamed *_v1.out.  Twin: gelive again (tables), proof 3 (runs_proof3.log); mku53.sh.
- 03:35 u53 again (tables 384/1024/96); ord53 = padord51 with gl51's + gl52's P51_NEW only (S53 in the unordered tail; padord53.out:
  32 moved entries, simulated gaps 14 KB); fl53m.sh: p53 EBOOT c80f266b, linked twice 10/10 equal, mesec/xme/me_call PASS, 23 wraps,
  0 undefined; image end still 0xb28b900 (padfit's data alignment takes the saved gaps; pads in the heap's way 21,776 B, gl52 20,048).
  Heap [I, by subtraction from gl52's 199 KB room at the texture table's moment]: 199 - 112 (image) - 49 (GlS53) = ~38 KB vs the 32 KB
  gate: tight; measured only by the emulator gates (if the model gate passes).  Model m1 m2 started (model53m.out); twin proof 3 running.
- 03:41 PROOF 3 (tw 6e6e294f = the source of u53 / p53: restructured walk, learning after the group, tables 384/1024/96;
  runs_proof3.log) [C twin]: z, m10, n1b hashref = lw50, md5 2debf225; m40 hashref = lw50, 8103ab24 (by design).  m10's S53 totals
  equal proof 1's: 6,208 runs drawn, 854,053 groups (470,834 cut), 69,629 CLUT loads replayed, 195 table resets, 4,820 states cooked,
  957 texture entries; declines: picture not drawn 2,207, texture not learnt 161, no reference 100, texture changed 16, transforms 4.

## 7 2026-12-01 03:46-03:55 UTC: MODEL [C model] -> GATE NOT MET -> STOP (no gl53 build, nothing delivered)
- Model: model53m.sh m1 m2 on p53 (EBOOT c80f266b; u53 = t54 at proof 3), cfg/mgs2_gl53m.cfg, hash lines 0 differ (m1 62, m2 64);
  scored by tools/score53m.py (score53m.out; attic scripts/).  ms a PICTURE, [C model]:
  | half rate | ship today (-X pair) | ship with S53 thin (S - X) | ME today (m0) | ME with S53 | ME with NO ship (X turn) |
  |---|---|---|---|---|---|
  | rain (t66 S, t68 X) | 32.55 | 19.40 | 121.14 | 107.99 | 88.29 (t68) |
  | dry R (t71 S, t73 X) | 35.18 | 23.94 | 122.99 | 111.75 | 89.76 (t73) |
  Full rate rain (t76 S): ME 130.75 -> 117.32 (S pair -13.43).  GATE (ship <= ~5 AND ME <= ~85, half rate rain): NOT MET on both.
  S53 thin does save ME: -13.15 / -11.24 / -13.43 ms a picture [C model] (the PSP has given 0.5-0.7x of ME model figures: [I] ~6.6-9.4).
- Where thin's ship cost goes (tools/fn53m.py m1.1 m1.3: t66 S - t68 X = +20.23, by function) [C model]: gl_s53_run 3.75; the batch
  of each drawn group (xc_s53_grp 2.08, xc_zr_df0d 0.81, xc_state +0.33, xc_xform +0.31, xc_twopass + gb_xform_in +0.29) ~3.8; GE
  emission (gx_batch +1.57, xf_draw + xf_rest +0.51, dz_* +0.23) ~2.3; the cut (xc_off 1.58, xc_s53_cut 0.68) ~2.3; lw_s53 1.26;
  vc_xform_p 0.74; texture identity checks (gu_blocks_sig 0.60, gu_pages_sig +0.23, me_memcmp +0.65) ~1.5; run-end replay (ud_* /
  vm_all +0.55, gu_clut_load +0.23, texture +0.24) ~1.0; me_memset +0.51; lw_walk53 (no profile) +0.34.  561 groups a picture (306
  cut) -> ~36 us a group: the [I] estimate of 4-4.5 ms (section 2) assumed a cooked group would cost a fraction of today's; byte-equal
  lists keep today's per-group batch, GE words and cut, so they cost about what today's df0 path costs for them.
- S53-off turns: gl53 - gl50 on the same work ME +4.84 (gl52 +2.24); gl53 - gl52 (t65 t67 t69 mean) +3.51, mostly D-misses (gl_call
  +2,601 a picture, xl_p04_fast +2,088, xc_gs +1,955, ud_new +1,738): the data layout moved (S53's statics in .me_bss, GlFrame's tail).
- Phase 2 "compact": NOT tried, no clear path.  The X turn (ship removed outright: nothing drawn, no state replayed) is already 88.29 >
  85 with this build; at gl50's baseline (m0 ~116) ship-free would be ~83.5, so compact would have to draw the whole ship AND replay
  the emulation's shared state (CLUT loads, VU memory, texture LRU, drawn areas: ~1-1.5 ms measured here alone) in <= ~1.5 ms a
  picture, with its own texture store and visual (E5) checks.  Not a clear path.
- STOP per the task: no gl53 build, no package, no delivery; nothing touched on the owner's PC or the PSP.
- Kept for a resume: /home/claude/t54 (S53 code at proof 3), build_gl53 (tw/x86 boot 6e6e294f, u53, ord53, p53 model link, model/,
  score53m.out, logs); attic gl53/src (16 diffs t53 -> t54), scripts/ (+ tools), MANIFEST_gl53.md5.  /home/claude/t53 untouched.
- Deletes by model53m.sh itself (its emulator folders, made by the run): /home/claude/main/build_gl53/ms/m1, /home/claude/main/build_gl53/ms/m2.
  Disk 2.4 GB free.  Nothing running.
