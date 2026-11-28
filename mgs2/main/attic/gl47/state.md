# gl47 state (harness only: gl46 + a witness self-test that looks for the ME's working view of VRAM; agent build, NOT delivered)

## 0 2026-11-28 set-up
- Task (lead): gl46 ran on the PSP 2026-11-28 18:05 UTC (prof/hw_gl46/gl46_psp_read.md): exact, no freeze, black box 1.31 ms/s, BUT
  the witness self-test FAILED: the ME read 00000010 00000010 at a4000000+0x780 where the main CPU had written 3d1b8e82 c2e4717d.
  gl47 = gl46 with a self-test that probes a short list of ME views of VRAM (read-only first, safest first), logs each read in full,
  uses the first view that reads the pattern exactly; fallbacks documented; game, hashes (hashref_gl45 298f4eab), cfg game words
  unchanged.  Package like gl46 + MGS2T_gl47.zip with a top folder.  NOT delivered.
- Found: gl46's FAIL line was cut by wit.c's own buffer (w_why[160]: the cut text is exactly 159 characters), not by the log.
- Research notes: vram_research.md (this folder).

## 1 2026-11-28 ~19:05 UTC: research done, code written, building
- vram_research.md written: no public source shows ME loads/stores reaching VRAM (PSPTEK's ME map has none; reload README: the ME's
  0x04000000 is its VME ping-pong window, bit 5 of 0xBC100050 off here; Copetti: the ME bus meets the rest at the DDR controller;
  mcidclan's samples reach the screen through a main-RAM frame buffer + sceDisplaySetFrameBuf, DMACplus, or the CSC unit).  Expected:
  no view works; one run settles it [C].  Fallbacks documented (main-RAM screen at a stop needs an ME write of 0xBC800100: owner's OK).
- Tree /home/claude/t47 = cp -a t46; build_gl47/m links to t47 (+ build_mg, scripts with B=build_gl47); ns47.sh binds build_gl47/m
  over build_gl45/m (gl45's path strings for the gcda).
- Code (t47/psp): wit_core.h (views list wit_views_me: a4000000, 84000000, 44000000, 04000000; probe 0 only at each view, probes 1-3
  only after probe 0 matched; st_log record, st_at, st_mask in the old pad words; cached views: dinval around reads, dwbinv_all after
  writes and paints), xme_me.c (WIT_* macros = hle_me.h's; selftest over the list), wit.c (per-view log lines, w_why 400 (gl46's FAIL
  line was cut by w_why[160]), start-again after an exception on a view (MGS2_WIT_RETRY, at most 4 starts), MGS2_WIT_SKIP mask, the
  stand-in's own list decoy / 04000000 / 44000000, DEV MGS2_WIT_FAKE_FAULT emulator-only), xl_psp.c mq_me_start: the start in a loop
  while wit_st_post asks.  No new import (sceKernelDcacheWritebackInvalidateRange for the stand-in's line drops).  xme_me_chk PASS.
- cfg/mgs2_gl47.cfg = gl46's + header + MGS2_WIT_RETRY=1, MGS2_WIT_SKIP=0.  hashref = gl45's (298f4eab).
- Scripts in build_gl47: u47.sh, rl47.sh, fl47.sh, rt_new47.sh, g4_47.sh, em47.sh, fin47.sh, fk47.sh (DEV fake stops + fake fault),
  pack47.sh, tools/mkemu47.py, rd/mkpc47.py + rd47pc.tpl.py.

## 2 2026-11-28 ~19:25-20:00 UTC: built, fake stops proven, gates running
- First u build failed: WIT_* macros were defined after the include in wit.c (fixed); then me_call_chk FAIL: it keys functions by
  name, and wit.c's copy of wit_paint (static, same name as the ME's) calls sceKernelDcacheWritebackInvalidateAll -> wit.c renames
  wit_core.h's static functions (wit_* -> wm_*) before the include.  No new import: the stand-in drops lines with
  sceKernelDcacheWritebackInvalidateRange (sceKernelDcacheInvalidateRange is not in the ELF's imports).
- On the emulator xl_psp.c never starts an ME (mq_me_try needs !mq_emu()), so wit_st_post and the start loop never run there; the DEV
  key MGS2_WIT_FAKE_FAULT now runs the same pre/post sequence from wit_go with every start refused (start-again path + mask exercised).
  The first package (EBOOT 43445e19) was dropped for that; its outputs in build_gl47/first.
- u (PGO=use, gl45's gcda, ns47.sh): 52/55 objects byte-identical to gl46's u; only ge_xme_me.o (4,174 -> 5,165 B text), wit.o and
  xl_psp.o (only mq_me_start 0x260 -> 0x288, not in the order) differ.  xme_me_chk / xme_rest_chk / mesec_chk / me_call_chk PASS.
- fl47 (OD=build_gl46/ord s2q): pads RO 0x19d9 ME_PRE 0x1b40 ME 0x1580 XL 0x210 END 0x1940; 10/10 byte-equal on relink; imports 134/134
  0 differences; _end 0x0b25b900 (gl45 +32 KB, gl46 +16 KB); rt_new47 [C model sim] 5,569,249 + 2,268,272 = 7,837,521 (gl46 7,837,499,
  gl45 7,837,390).  EBOOT 33f7a6445d1bc90d85fdd09b01a865f8.  pk47 = psp + cfg/mgs2_gl47.cfg + hashref (gl45's) + gl46's pad.txt.
- fk47 [C emu]: fk1 (vb 3050) and fk2 (vb 3150): stand-in self-test PASS through view 1 (04000000 cached; the decoy read 0 -> no);
  ff1 (fake fault at view 1 + stop at 3050): "start 1 failed ... DEV FAKE exception", view 1 left out, start 2 -> stand-in PASS through
  view 2 (44000000 uncached).  All three: paints 2, state 1, rows 0-127 of both buffers all band pixels (red/white, 61,440 each);
  ff1's band read in the container: "MAIN CPU STOPPED / PH LG00 VB 03036 / PL 0500 ME 2CB001 / S 0003 HB 00015E".
- fin47: f2 / f3 / fh1 62/62 = hashref_gl45 (refcmp).  The first chain was stopped by the session's 30-min background limit at the
  start of fh0 (nothing run; its folders deleted); fin47b.sh = fh0 + the analyses, RUNNING.
- The speed model (model46.sh) is not run: gl47's game objects are gl46's byte for byte; the only change is boot-time code.

## 3 2026-11-28 ~20:10 UTC: gates passed, package made and checked; gl47 COMPLETE (NOT delivered)
- fin47 [C emu]: f2 / f3 / fh1 62/62 = hashref_gl45 (298f4eab), fh0 62/62 = hashref_gl38; f2 / f3 digests + content = twin sch arm
  (0 differing); fh1 vs fh0 as gl46 (kind c one content frame); turnchk45 PASS x3; XP DIFFERING 0 (f3 120,645 plans); rd47pc_f:
  HASHES a628149c02ac / DIGESTS / CONTENT EQUAL, SCHEDULE CHECK none; rdbbox REACHED ITS END.  Heap worst vb 536 55 + 34 = 90 KB
  (gl46 106; gate 32); picture heap lowest 78 KB; malloc at the end 48 KB; textures refused 0.  Black box 1.023 ms/s mean.
- build_gl47/deliver (pack47.sh, 16 files, all check): EBOOT 33f7a6445d1bc90d85fdd09b01a865f8, mgs2.cfg 25cc5e96962029df80a86e0718293d87,
  hashref 298f4eab0c1a654ded36b64cfa7f08c1, rd47pc.py a3184332, rdbbox.py fa63aa7e (gl46's), README bd3432cc, MANIFEST.md5
  9258c03627e63fd8776c692618b5b00f.  No MGS2_WIT_FAKE* in the delivered cfg.  MGS2T_gl47.zip 2fa60f432158671329a3ffb895a50385
  (16 entries, all under MGS2T_gl47/, each equal to deliver/).
- Attic: README.txt, harness_draft.md, vram_research.md, MANIFEST_gl47.md5, src/ (4 changed sources + MD5.txt), scripts/.
- Scratch deleted (literal paths): build_gl47 psp_t, psp_b; the first package's u/psp/pk47/emu_fk*; ms/em_*; scratchpad web, cc47.
  Kept: build_gl47 u, psp, pk47, deliver, emu_* (logs), first/ (the first link's outputs).
- The first fin47 chain was killed by the session's 30-min background limit at fh0's start (nothing run); fh0 + analyses rerun as
  fin47b.sh (2-hour limit).
- OPEN: which view (if any) the ME sees on the PSP; the start-again path on the PSP; if none works, painting needs a register write
  (vram_research.md: the ME writing the display's 0xBC800100 at a stop, or DMACplus) and the owner's OK first.
