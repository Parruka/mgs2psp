# gl52 state (the PEOPLE drawn natively on the ME; E5 standard; worker build, NO delivery)

## 0 2026-11-30 (UTC, session start): set-up
- Task (lead): native people walk for np6 groups (texture from the record, GE state from the pass kind + record ALPHA/CLAMP, matrices
  and passes from the stub record, straight to today's flush xc_lit_c2; no VIF/VU registration, no A+D decode, no per-group CLUT
  load, no per-group drawn mark), new switch MGS2_N52 with a per-turn cycle; bar (a) hashref equal on the whole route, (b) every
  other chain's GE output equal on every frame (replays listed), (c) the people's draws equal by content + PPSSPP shots by numbers,
  (d) A/B turns. Then the gl52 PSP build on gl51's base, gates, model, reader rd52pc.py, package build_gl52/deliver + zip. No delivery.
- Read: method skill, gl51 state.md (0-11) and design_me_state.md, hd_study seam answer, gl50_psp_read.md, native design 1.2/2.2/5.
- Tree /home/claude/t53 = cp -a t52 (t52 untouched). Build folder /home/claude/main/build_gl52. Disk 3.4 GB free at the start.

## 1 2026-12-01 ~00:30 UTC: design as built (N52 = bit 8 of the M51 word; MGS2_N52 / MGS2_N52_CYCLE set it per turn)
Aim: the native people groups produce the SAME XcHeld records as today's path (so the flush xc_lit_c2 makes byte-equal batches),
without the PS2 emulation per group; the leftovers replayed once per native RUN (consecutive np6 groups of one lw_nat6 call).
Per np6 group (ge/xlme.c lw_nat6 -> nat_n52_group, ge/natp06.h): pointers as today (NATP_PTR); pre-check without side effects
(xlate.c xl_n52_pre: vleft 0, V.mode 0, the streams' ud_ok, a P06 entry, path 1 idle, each needed A+D list one PACKED A+D/NOP tag
with EOP, no vertex / transfer register in it, the halves' regions apart; xconv.c xc_n52_test = xc_hold_test's lane-2 test from the
record's header and streams; gelive.c gl_n52_room = gl_call's hold conditions and room); any refusal ends the run and today's path
(nat_p06_group) draws the group.  Commit: T and the double buffer flip as call(); the half's last-sent pointers (block, materials,
streams, header) kept per half (unknown: read from VU memory, which the run does not write); the material's A+D register writes
into the translator's gr[] and the GS front's F.gr as gif_qw would (PRE PRIM, TEX2 merge), the template's PRIM, gf_unknown; CLUT
loads (TEX0/TEX2 with an index psm) DEFERRED: CLD 1-3 kept in a per-run list (deduplicated, in last-occurrence order), CLD 4/5
done at once after the list is flushed; the texture by a per-picture table keyed by TEX0/CLAMP/TEXA (+TEXCLUT) valid when the
pass's own A+D made the load its look-up reads ("covered") and the cache's generation/entries are as recorded (tk_m51_again
replays the LRU touches); else the list is flushed and today's look-up runs and is recorded.  f->memo kept in "today's" generation
(real + loads deferred); the hold (XcHeld) filled as xc_hold does (XcGs from gr, image from the block/header/material pointers).
Run end replays (listed for the bar): VU memory per half (block, header, materials, last group's streams), V (CL/WL 1, vsrc0, last
entry), path-1 GIF state, the CLUT list, f->memo's generation back to real, the drawn areas (first draw of each context real at its
place, one more per context at the end in last-occurrence order), xl_gs_gen / xl_vm_wgen bumped.

## 2 2026-12-01 00:25 UTC: code in t53 (first cut), twin tw built, first arms running
Files changed in /home/claude/t53 (all behind M51 bit 8; with the bit off every new path is skipped):
- ge/xlate.h/.c: XlN52, XlN52Fn, xl_on_n52, xl_n52_group (pre-check + commit), xl_n52_end (run end replays), xl_n52_img, xl_n52_cov,
  xl_n52_clut (deferred CLUT list, max 32, dedupe by TEX0 CLUT+PSM bits and TEXCLUT, last-request order), counters xl_n52_n[N52_*];
  xl_lane_p06's static record R moved to file scope (p06R) so both paths keep one record.
  Refusals (today's path takes the group, run ends first): vleft/V.mode/eager off; path 1 busy; entry not P06; a stream's ud_ok;
  stream list full (4 per slot per half); a stream span meeting VU 0..63 or either half's block (T..T+0x17) or materials (T+0xe8..0xff);
  an A+D list not one PACKED A+D/NOP tag with EOP within 7 qw or holding 0x01-05/0a/0c/0d/53/54; the host's test (gl_n52 PRE).
  VU replay at run end: every kept write (block, materials, header, stream writes no later one of the same half and slot covers) in time
  order, ud_eager / ud_new with V.tops of its half.  Path 1 end state from the last A+D tag; V.cl/wl 1; vcmd/vn/dqn 0.
  Drawn: first draw of each context in a run real at the group's end; at the run end each drawn context once more in last-draw order;
  an A+D write changing 0x40/41/47/48/4c-4f flushes that first.
- ge/xconv.h/.c: xc_n52_test (xc_hold_test lane 2 + C2 bound from the record header), xc_n52_hold, xc_n52_pass.
- ge/gelive.h/.c: GlN52 table (64, GlFrame.n52t at the end), gl_tex52 (memo in today's count gen_of + xl_n52_gofs; table hit when the
  pass's own load covers it; else CLUT flush + gl_tex's look-up, recorded when covered), gl_n52 (PRE/HOLD/PASS/END).
- ge/texcache.h/.c: tk_n52_ok (tk_m51_ok without the CLUT rows).
- ge/natp06.h: nat_n52_group (same NATP_PTR calls; fallback = xl_n52_end + xl_lane_p06 / FED).  ge/xlme.c: lw_nat6 picks it when
  xl_m51 & 8, run end after the loop (timed into g_ns.n52e/n52en); xm_on_n52 registered in xm_install.  ge/natsplit.h: n52e, n52en at end.
- boot/xlive_chk.c: n52_at (MGS2_N52, MGS2_N52_CYCLE) ORed into m51_at; on_n52 (refuses under sync/digest/tex check/census/probe);
  "n52 turn" line per turn.  psp/xl_psp.c: same n52_at (& 15 kept), "n52 vb" line per turn, run-end time in the np6 split line.
Twin: /home/claude/main/build_gl52/tw (tw52.sh tw; boot md5 815e4d7d), runs53.sh arms n52z (must = lw50), n52u, n52m3.

## 3 2026-12-01 00:28-00:45 UTC: twin proofs [C twin]; table fix; size; PSP objects and order
- First cut (tw boot 815e4d7d): n52z, n52u (N52 alone), n52m3 (N52 + M51 1+2): hashref = lw50 and "picture:"+"natz:" md5 2debf225
  (14,944 list lines) for all three.  Counts (n52u): 498,747 native groups in 5,366 runs; people's CLUT loads are ALL CLD 4/5
  (none deferred: the list never holds anything; each CLD 4/5 is made at once after the (empty) list); textures by record 0.
- Fix 1: the table hit now takes gl51's rows check (tk_m51_ok) when the record or the look-up is not covered; covered = the CLUT buffer's
  last load (made or waiting, tracked in xlate.c n5_lk/lc/lg, kept across runs when no load happened between) has the look-up's CLUT
  fields and the texture sources' generation is the same.  Stream list 4 -> 8 per slot (177 refusals a turn at the end of the route).
  Re-run (tw 39d855a9): all three again = lw50 / 2debf225.  Last turn: 20,159 groups in 150 runs; look-ups 5,400 (was 28,920) with
  23,697 answered by record (rows check), memo 6,562; refusals only "host" (50: hold room / hold_max).
- Fix 2 (size): n5_clut, n5_drew_end noinline; xl_n52_img a table loop (0x524 -> 0x200 B).  ge_xlate.o 54,442 text bytes (gl51 44,210).
  N52's hot code ~13.5 KB (xl_n52_group 4.8 KB).  Twin tw 67bdca7f re-run (runs53_a.out).
- PSP: build_gl52/m53 (links to t53), ns52.sh, mku52.sh -> c52, u52 (replaced: ge_gelive ge_gsup2 ge_texcache ge_xconv ge_xlate ge_xlme
  ge_xme main_psp xl_psp; the rest byte-equal to gl50's).  Order build_gl52/ord52 = gl51's padord51.py on gl50's ord_c/s2 with
  P51_NEW = gl51's entries + p52_new_n52.txt (the N52 block contiguous from mod 0x1d00: tools/coldset52.py on gl50's e1 windows with
  the people's today's functions left out; the best start meets 156 % against a mean of 164 %: placement barely matters for 13 KB).
- Schedule tools/sched52.py, cfg/mgs2_gl52.cfg (tools/mkcfg52.py): t65 H m0, t66 H m3, t67 H m0, t68 H N, t69 H m0; t70 DHR m0, t71 DHR N,
  t72 DHR m0, t73 DHR N3, t74 DHR m0; t75 F m0, t76 F N3, t77 F m0; t78 F m0, t79 DF N3 (N3 = N52 + M51 1+2).  hashref = gl51's (= gl50's).

## 4 2026-12-01 00:41-00:55 UTC: delivery schedule on the twin, emulator gates started, model and reader scripts
- PSP link p52 [gates]: linked twice equal, imports 134/134, ME checks (xme_me_chk, xme_rest_chk, mesec_chk, me_call_chk) PASS, 23 wraps,
  text 4,639,541 B (gl50 4,581,117), _end 0x0b271900.  Package build_gl52/pk52 (pk52.sh; EBOOT 53db49c6...).
- runs52s.sh (twin tw): sch52 hashref = hashref_gl50; sch52d picture+natz md5 2debf225 = gl50 sch50d (14,944 list lines); h052 hashref
  = hashref_h050.  CAUTION: sch52 / sch52d run the TWIN walk (nat_x86.c), which never reaches lw_nat6, so N52 does nothing there (n52
  turn lines all 0).  New arm lw52 = sch52d + MGS2_NAT_LW=2 (the ME's walk, as gl50's lw50): the delivery schedule with N52 acting.
- fin52d.sh a (f2, fh1) running from 00:41; model52m.sh m1 m2 (gl50's e1/e2 windows; tools/score52m.py with a people-named ME column)
  from ~00:47.  Reader: build_gl52/rd/mkpc52.py + rd52pc.tpl.py (= rd51pc.tpl.py + rd/n52_sec.py: n52 lines vs the emulator's, pairs,
  people's ME time a picture with the runs' ends, STOP LINE lines for N52 alone and N52 + M51 1+2 at half rate); n52_twin.txt to write.
- Next: lw52 result; fin52d b, e; fin52e (turnchk, heap gate, rd); shots (pk52 vs build_gl51/pk51 at people frames); model score; package.

## 5 2026-12-01 00:53-01:03 UTC: lw52 (N52 acting in the delivery schedule), emulator a/b, model [C model], reader
- lw52 [C twin] (sch52d + MGS2_NAT_LW=2): hashref = hashref_gl50; picture+natz md5 2debf225 (14,944 list lines) = gl50's; N52 turns
  t68 14,050 / t71 17,958 / t73 17,950 / t76 17,830 / t79 20,159 native groups; every other turn 0.  No replay beyond the run's end state.
- Emulator [C emu]: f2, fh1, f3, fh0 hash lines 66, 0 differ (fh0 against the twin's h052).  f2's n52 lines: 87,947 native groups in
  700 runs, today's way 250 (host: hold room, 1 a picture), t79 equal to the twin's counts; boundary turns t69/t72/t74 281-359 groups
  (the ME's first picture of the turn).  Textures: covered hits ("by record") 0, rows-check hits 23,697 in t79 (cov never set: a
  record keeps the cov of its first look-up, which is uncovered at a run's start: a next lever, not built).
- f2 pictures vs gl51's f2 [C emu, image data]: 17 compared, 0 pixels differ except shot_24784 (354, max channel 4) which is run-to-run
  noise (gl50 vs gl51 347, gl51 f2 vs gl51 fh1 468; vb 24,784 is before the schedule's turns, N52 off).
- Model [C model] (model52m.sh m1 m2; tools/score52m.py -> score52m.out): pairs ME: t68 N -5.42, t71 N -2.56 (mean N52 alone half
  -3.99, main -0.33), t73 N3 -5.73, t76 F N3 -6.64, t66 m3 -2.03.  gl52 - gl50 on the same work (m0): ME +2.24, main -0.10.  People at
  half rate with N52 [I] = 36.6 (gl50 PSP) + pair x 0.5-0.7: N52 alone 33.8-34.6, N52 + M51 1+2 32.6-33.7 ms a picture: STOP LINE NOT MET.
  By function (t68, t71): removed gif_qw, xc_hold, call, tk_get_um, xl_lane_p06, ud_new/ud_eager, gl_call, gl_tex (~-17 ms); added
  xl_n52_group +3.7/+4.5, xl_n52_img +2.2/+2.7, n5_ad + n5_adok +2.6/+3.1 (the A+D lists are still read a group, leanly: the GS state
  comes from them), gl_tex52 +1.5, gl_n52 +0.9/+1.2, tk_m51_ok (rows) +0.7, xc_n52_hold/test +1.3/+1.5.
- Reader build_gl52/rd/mkpc52.py (template from build_gl51/rd/rd51pc.tpl.py + rd52pc_hdr.txt + n52_sec.py) on f2: rc 0, every section,
  N52 CHECK none, the hashes/digests/content EQUAL, title gl52.

## 6 2026-12-01 01:03-01:12 UTC: gates, shots, package, attic (DONE; nothing delivered)
- fe 66 hash lines 0 differ.  fin52e.sh (fin52e.out): hashes to 30,500 vs hashref_gl49 and after vs the twin 0 differ (f2 f3 fh1; fh0 vs
  h052); every hash/picture/content line of the whole run vs gl51's emulator runs: 0 differ in f2 f3 fh1 fh0 fe with the frame field
  (image-end addresses) masked; fh1 by kind vs the twin's sch52d: 0 differing frames but gl48's known 26007; turnchk PASS (f2 f3 fh1);
  10 pokes; heap's worst moment 199 KB (gl51 231; gate 32 KB), textures refused 0; n52 totals equal in f2 f3 fh1 fe (fh0: none).
- Shots (shots52.sh; tools/bmpdiff52.py, image data; pictures stay in build_gl52/emu_s5x/pic): pk52 vs build_gl51/pk51 with the same
  shot list + 30852 30878 31152 31352 31652: 22 pictures, 0 pixels differ but shot_24784 (233; run-to-run noise, before the schedule).
- Package: build_gl52/deliver (16 files, MANIFEST.md5 c58a62b5, EBOOT 53db49c6) and build_gl52/MGS2T_gl52.zip (68032e2a); rd52pc.py
  fd53bb00 (mkpc52.py on f2).  Attic: README.txt, harness_draft.md, MANIFEST_gl52.md5, src/ (13 diffs t52 -> t53), scripts/.
- No DEVIATIONS note: no people draw differs (twin byte-equal lists and content; emulator 0 pixels at the N52 frames).
- Left out: step 2 (flush's header / bones / lights from the stub's joint data); covered texture hits; GS state from the record
  instead of the A+D pass; N52 profiles.  Build trees kept: build_gl52 (tw, p52, u52, model, emu_*, deliver); nothing deleted in build_gl51.

## 7 2026-12-01 01:2x UTC (lead): decision
- gl52 is NOT delivered. Its model (N52 + M51 1+2: ME -5.7 a picture at half rate; people ~33-35 at 0.5-0.7x vs the 18.3 stop line)
  says the stop line cannot be met this way, and a run would not change the decision. Lesson [C model, gl51 + gl52]: as long as the
  new path keeps the PS2 emulation's shared state in step (texture cache LRU, CLUT buffer, GS registers, VU images, drawn areas) and
  still reads each group's A+D list, it adds back about what it removes (N52: -17 old, +13 new per picture).
- Next (gl53, last attempt on the rain before stopping): the ship (chain 3, ~615 groups, ~30 ms) as draw lists built once with its OWN
  textures (converted once per texture record, pinned outside the emulation's texture cache), per picture only the matrices and one
  call per object; the emulation's state replayed only at the run's end; pictures checked by shots (E5, visible differences logged).
  Stop line: ME at half rate in the rain <= ~80 ms a picture on the PSP (main-bound), else stop and make the deck playable as it is.
