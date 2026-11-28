# gl48 state (SPEED PROBE: gl47 + a half-rate probe stretch at the run's end; agent build, NOT delivered)

## 0 2026-11-28 21:25 UTC: set-up
- Task (lead): measure the half-rate plan's biggest unknown (plan_halfrate_deck.md §0.4, §5, §8 q1) before M4-M5: is the ME's rain work
  per picture (first half-rate build ME-bound near 9.3 fps [I]) or does it shrink per picture (main-bound 12.5-14.8 fps [I])?
  gl48 = gl47 + a probe stretch: from a vblank in the rain wait the game's own wait word 0x18db74 = 2 (one logic step a picture, NO
  half-rate site fixes), alternating 100-vb turns with the full-rate word, every cut on (effff9ff = e07ff9ff + ALL). Also the shown /
  unshown pipeline split per step kind (plan q2). Hashes = hashref_gl45 (298f4eab) to the probe start; a twin reference after it.
- Read: method skill, plan §0/§2/§5/§8, halfrate_m3/state.md, gl47 state / README / harness_draft, gl45 / gl46 PSP readings, gl47 cfg.
- Found [C code]: the harness already has a runtime poke: boot.c ee_poke, MGS2_POKE=<vb>:<addr>:<word>[,...] (at most 8), applied in
  the vblank hook at the vblank's start AFTER state_hash (so the hash of that vblank is the state before the poke), logged
  "poke: vb N addr = word"; same code in boot_x86.c (the twin).  PSP env: 64 keys, gl47 uses 58 -> room.  So gl48 can be CFG-ONLY:
  EBOOT and overlays = gl47's byte for byte (33f7a644...), no rebuild, no layout change.
- Found [C emu gl47 f2 steps.csv]: at wait 2 (the opening's cutscenes) the vblank rows alternate a step row (full=1: every step shown)
  and an empty row (no step, GE wait); window lines count VBLANKS ("100 steps" = 100 vblanks).  So ms a picture = 2 x the per-vblank
  mean at both rates; ms a step = per-vblank mean (full rate) or 2 x it (half rate).

## 1 2026-11-28 ~21:35 UTC: design, twin references, gates running
- Design (tools/sched48.py, container build_gl48): gl45's table to t54; from t55 (vb 29,500) every turn K-N2BV + ALL (effff9ff).
  MGS2_POKE=29600:18db74:2,29700:18db74:0,29800:18db74:2,29900:18db74:0,30000:18db74:2,30100:18db74:0,30200:18db74:2,30300:18db74:0 (8 =
  ee_poke's limit).  Turns t55 F (the common point: the full-rate state at 29,500), t56 H, t57 F, t58 H, t59 F, t60 H, t61 F, t62 H,
  t63 F, t64 F (rain wait; Snake stands until the pad press at 30,501), F to the end.  Pairs: each H against the mean of its two F
  neighbours (4 pairs) + t56 vs t55 (from the common point).  The probe's start = vb 29,500: its hash line is taken in the vblank hook
  BEFORE ee_poke and before the turn's first step, so hashes 500-29,500 (59 PSP lines) = hashref_gl45.
- Twin (gl45's binary 29d11f32 via build_gl48/tw, runs48.sh) [C twin]: sch45 (control) = hashref_gl45 byte for byte; sch48: lines to
  29,500 = gl45's (602 of 602), 29,600-30,800 differ (13); h048 (nothing native, cuts off, the same pokes): to 29,600 = hashref_gl38.
  Pokes logged at the 8 vblanks.  turnchk48 on the twin PASS: in the H turns P's and S's returns are 0 (every step shown), F stores
  138k vs 235k a turn.
- FOUND [C twin]: both probe arms STOP at vb 30,895: 'missing function 242600 (left out of the reduced build)': after the probe the
  guards are where the full-rate route never had them (M3's half-rate twin met the same function at 30,976).  So gl48's run ends at
  vb 30,800 (cfg 'vblanks 30800'): t55-t67 run, t68-t73 (walk) and t73's digests not; digests/content of t67 checked against the twin.
- cfg/mgs2_gl48.cfg 4c618227 (tools/mkcfg48.py: gl47's + header, OPT2_CYCLE from t55, MGS2_POKE, vblanks 30800); cfg/hashref_gl48.txt
  68804c4a (= twin sch48, 615 lines; to 29,500 = hashref_gl45).  pk48 = pk47's EBOOT 33f7a644 + overlays + pad + these.
- Running: fin48a.sh (emulator f2, f3), model48.sh p1 (PspProf [C model], windows t56-t63).  Then fin48b.sh (fh1, fh0), fin48c.sh.
- Reader rd/rd48pc.tpl.py + mkpc48.py: hashes split at 29,500 (gl45's fingerprint to it, gl48's after), PROBE section (pokes, the wait
  word per vblank from steps.csv, ms a picture / a step main & ME, logic / pipe / rest / ME walks, pairs, shown/unshown pipeline split).

## 2 2026-11-28 ~22:05 UTC: EMPTY FRAMES at the wait word 2 -> a harness fix behind a new key (EBOOT rebuilt)
- FOUND [C twin, C emu]: at the wait word 2 the translator's frames are EMPTY.  The hook rule ("a frame begins after a vblank with full
  draw-pipeline calls and collects the next vblank's transfers") assumes a step a vblank; at wait 2 a step's transfers come with the NEXT
  step (one vblank later), so the frame ends at the step-less vblank before they come.  Twin xlive gb: t56 1 of 50 frames non-empty, t58
  0 of 50.  Emulator f2 (gl47 EBOOT + gl48 cfg): in the H turns the ME's 'frame ends and lists' 6.4 ms vs 301.6 at F, list batches 0.
  So the H turns' ME and picture times on gl47's EBOOT are NOT a reading of the picture work.  The same holds for the opening's in-engine
  cutscenes on the mainline [C twin: frames empty at 4,500-8,500, 9,000-15,500, 20,000-23,000, 25,000-26,000]: an open item for the lead.
- Fix (gl48 only, behind MGS2_GL_STEPHOOK=<vb>, cfg 29500): from that hook, a hook after a vblank with no draw-pipeline call (full or
  reduced) keeps the frame open: no end, no begin, skip_now as it was; every other part of the hook (ME queue, turns, shots) as before.
  psp/xl_psp.c (xl_psp_vblank, xl_psp_frame, mq_frame; a log line at the first held hook and a count at the end) and boot/xlive_chk.c
  (xlive_chk_vblank) in /home/claude/t48 (= t47 + these).  At full rate every vblank has a step: nothing changes; before 29,500 gl47's path.
- Twin tw2 (build_gl48/tw2/x86): gl45's objects + xlive_chk.o from t48; the same link with gl45's xlive_chk.c = gl45's boot 29d11f32 byte
  for byte (build_gl40/x19 is gone: units from build19/x86, gen_s_w01a.o from hr/tw/obj).  PSP: u48 (gl47's PGO=use compile via the ns
  trick with t48), fl48 (gl45's order s2p, padfit to gl45's ELF).  Runs: runs48s.sh (sch48s, h048s, sch48 key-off control).

## 3 2026-11-28 ~22:40 UTC: the fix rebuilt as a link-time wrap; gates PASS; package ready (NOT delivered)
- The first rebuild (the hold inside xl_psp_vblank / xl_psp_frame / mq_frame) lost those functions' PGO profile (CFG changed) and moved
  every later hot function (+240..+316 B; model I-misses 6.19 M vs gl47's 5.57 M, deck trace) -> discarded (build_gl48/v1, v2 logs).
- Final: t47's xl_psp.c UNCHANGED above, three functions APPENDED (__wrap_xl_psp_vblank, __wrap_xl_psp_frame, __wrap_xl_psp_gl_end),
  linked by -Wl,--wrap=xl_psp_vblank,--wrap=xl_psp_frame,--wrap=xl_psp_gl_end (rl48.sh / u48.sh XLD).  At a held hook: real vblank
  (gl_full 0), skip_now restored, gl_now held 0 through the real frame call and given back.  Order build_gl46/ord/s2q (gl47's), padfit
  to gl45's ELF: pads RO 0x17b9 ME_PRE 0x1b40 ME 0x1580 XL 0x210 END 0x1940; 10/10 byte-equal on relink; every gl47 text symbol at
  its gl47 address except 778 cold-tail ones (+544 B, after the wrappers); model I-misses deck 5,569,299 (gl47 5,569,249), w01a
  2,268,272 (= gl47); u48 objects = gl47's u except xl_psp.o; imports 134/134; xme_me / xme_rest / mesec / me_call PASS.
  EBOOT 29e1f286ffb464f705442cbe8ca08f9f; ovl_w00a b661fee2 (others = gl47's).
- cfg/mgs2_gl48.cfg bf2a19f8519c43026dce04924e38e401 (+ MGS2_GL_STEPHOOK=29500; 56 keys); hashref_gl48 68804c4a unchanged.
- Twin tw2 (key on): sch48s hashref = sch48's byte for byte; H frames full (gb 872 batches) where tw's were 0; key-off tw2 = tw (3 log
  lines differ: times, a host heap address).  sch48d = sch48s + digests every frame (fh1's keys).
- Emulator (fin48d a, b; fin48e.out): f2 f3 fh1 fh0 61/61 hashes = refs (to 29,500 = gl45's / gl38's; after = tw2 sch48s / h048s);
  every hash/picture/content line to 29,500 = gl47's runs for f2 f3 fh0; fh1: 311 frame digests to 29,500 differ from gl47's fh1, lists
  and content 0 differ: the cfg's longer strings move a malloc'd native region (0b9718c0 -> 0b969580) whose GE address the frame
  digest holds; the gl47 EBOOT with gl48's cfg gives the same lines as gl48 (0 of 5,224 differ).  fh1 vs tw2 sch48d every frame: kind L
  (t55-t67, the H turns too) 700 frames, content 0 differ (native kinds' list/frame differ by design); the one non-native difference
  26007 content (before the probe; gl47's fh1 has the same line).  fh1 vs fh0: 0 differing.  turnchk48 PASS x3.  STEPHOOK: 200 holds
  from vb 29,602 (4 H turns x 50).  Heap: lowest room+top 111 KB (gl47 78), headroom probe 80 KB, gate 32 KB.
- Reader on f2 (emulator figures, not PSP): main a picture H 33.97 F 55.46 (0.613), ME thread H 46.72 F 48.92 (0.955); pipe split
  F shown 13.50 / unshown 7.73 ms a step (0.57), H shown 13.58; empty vblank main 1.04 ms.  np6 'left' 141 at 29,600 (the switch step;
  also in the gl47-EBOOT run).
- [C model] p1 (score48.out, the rebuilt EBOOT): main a picture H 90.85 F 139.62 (H/F 0.651); ME H 96.41 F 96.49 (H/F 0.999): the
  ME's rain work is PER PICTURE; H ME-bound 10.4 fps model, F main-bound 7.2.  (gl47 EBOOT, empty frames: ME H 33.6, invalid.)
- Package: build_gl48/deliver (16 files, MANIFEST dffc21dc...), MGS2T_gl48.zip eb09d012d93411bbe12e7470c44b1a8c (16 entries under
  MGS2T_gl48/).  NOT delivered.
