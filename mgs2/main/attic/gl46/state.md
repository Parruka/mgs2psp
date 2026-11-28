# gl46 state (harness only: the ME as a witness of a stop + a cheaper black box; agent build, NOT delivered)

## 0 2026-11-28 16:50 UTC: set-up
- Task (lead): gl46 = gl45 + (1) ME WITNESS (prof/hw_gl44/gl44_r1_psp_read.md "Idea for the next harness step"): a high-priority main
  thread ticks a shared uncached word ~4/s; the ME checks it (ME turns and main turns); ticks stopped 2 s and not at the end screen ->
  the ME paints its finding into the shown frame buffer (big digits: "MAIN CPU STOPPED", phase tag, vblank, place word, its heartbeat)
  and keeps it; a boot self-test (ME writes VRAM, reads the buffer's address from shared memory), logged; a dev switch for a fake stop
  (emulator only); (2) CHEAPER BLACK BOX (19 ms of writing a second) keeping a record a second and the exit marker, cost [C emu].
  Game logic, hashes, hashref (gl45's 298f4eab), cfg words and turn table unchanged.  Package like gl45, NOT delivered.
- Read: the method skill, attic/gl45/state.md, psp_harness.md gl28 / gl44 / gl45 entries, freeze_study.md, gl44_r1_psp_read.md,
  me_edram_probe_notes.md, psp/bbox.c, psp/xme_me.c, psp/xme_rest.S, psp/main_psp.c, psp/xl_psp.c (ME start, rest, thread wait),
  scripts/psp.sh, build_gl45's fl45 / rl45 / rt45a / em45 / gates45a.
- KEY FACT FOR THE DESIGN [S: mcidclan psp-media-engine-reload README "Memory Map", read 2026-11-28]: on the ME, 0x04000000 holds its
  own ping-pong buffers (0x04000000-0x0401FFFF, 0x04020000-0x04031FFF), the VME datapath at 0x040F8000, the primary DMAC's registers at
  0x040FF000 (listed as 0x440FF000+), the VLD unit 0x04100000-0x04200000 (registers 0x44100000+).  So the main CPU's VRAM addresses
  (0x04000000 / 0x44000000) may NOT be VRAM from the ME, and a frame-buffer-sized write there could hit ME registers.  Whether the ME
  reaches VRAM at all is UNKNOWN (me_edram_probe_notes.md left it out on purpose).  => the self-test READS first, at one spot inside
  the ping-pong range only (VRAM offset 0x780: FB0 row 0, column 480, never shown or drawn), and the ME writes nothing in that window
  unless what it read there is the pattern the main CPU wrote into VRAM; paints only inside the offsets the self-test proved
  (FB0 / FB1 top bands, all below 0xF8000), never the text screen (0x154000).  The whole self-test runs BEFORE the ME's state 1, so a
  fault or a hang there is hle_me_start's clean "heartbeat DEAD" (the ME held in reset; the main CPU makes the picture).
- Tree /home/claude/t46 = cp -a t45 (unchanged so far); build_gl46/m = links to t46 + gl45's scripts (env.sh B=build_gl46; build_mg
  links to build_gl46/m).
- RUNNING 16:48: u0 = PGO=use build of the UNCHANGED t46 with gl45's gcda (build_gl46/u0, u0.out): does another folder's path change
  any object against build_gl45/u?  (psp.sh's note: static functions' profile ids hash the source path through build_mg.)
- Next: write the code (psp/wit.c, psp/wit_core.h; hooks in xme_me.c, main_psp.c, bbox.c, xl_psp.c on existing lines only).

## 1 2026-11-28 (later): code written, PGO build, first link
- u0 (plain PGO=use build in build_gl46): 19 objects differed from gl45's u: GCC's profile match uses the source path strings.
  FIX: build_gl46/ns46.sh = private mount namespace (unshare -m) binding build_gl46/m onto build_gl45/m, so gl46 compiles from
  gl45's path strings.  u1 (unchanged t46 through ns46.sh): 54/54 objects and EBOOT 0d4ccd8c identical to gl45's u.  => PGO "as
  gl45 was": the same gcda, the same order s2p, pads refit.
- Code (t46): psp/wit_core.h (shared block WitSh 128 B, 5x7 font, wit_check, wit_paint, wit_selftest; static, ME-safe: no
  division, no memset loops, no 64-bit), psp/wit.c (main side, -Os, no profile: setup, tick thread 0x0f 250 ms, self-test pre/post,
  emulator stand-in, DEV fake stop + BMP dump), hooks in xme_me.c (wit_rest poll in main turns instead of HALT when on; check at
  each wait; self-test before state 1), xl_psp.c (3 hooks on existing lines), main_psp.c (setup/go/vb/end/report), bbox.c
  (MGS2_BBOX=2: kept open, one 512-B aligned sector write a second, reopen every 16 records, W field).  xme_me_chk PASS, names gate OK.
- cfg/mgs2_gl46.cfg = gl45's + header, MGS2_BBOX=2, MGS2_BBOX_REOPEN=16, MGS2_WIT=1 (all other keys gl45's).  hashref = gl45's.
- u build: game objects byte-identical to gl45's u; only bbox.o ge_xme_me.o main_psp.o xl_psp.o differ (+ wit.o).
- fl46 (first): pads fitted, 10/10 files, ME checks PASS, _end +16 KB.  BUT rt_new46: 8,751,243 I-miss fetch runs vs gl45 7,837,390
  (+11.7 %): mq_wait_thr (0x78->0x8c) and host_vb_begin (0xa98->0xaa4) are in gl45's order and grew, shifting 3,631 functions.
- FIX in progress: tools/padgl46.py -> ord/s2q = s2p with those two lines replaced by gaps of gl45's size (both functions go to the
  linker's default place); relink + rt_new46 recheck next.

## 2 2026-11-28 ~17:30 UTC: layout restored, package, fake stops proven
- tools/padgl46.py -> ord/s2q (gaps of gl45's size for mq_wait_thr 0x78 and host_vb_begin 0xa98); fl46 OD=build_gl46/ord s2q:
  10/10 byte-equal, pads RO_PAD 0x8f9 ME_PRE 0x1dc0 ME_PAD 0x1580 XL_PAD 0x210 END_PAD 0x1940, .rodata / .bss head / every .me_bss
  group at gl45's offsets mod 0x2000 (.data +0xd00: its 9 KB), _end 0x0b257900 (gl45 +16 KB), imports 134/134 0 differences, all
  ME checks PASS.  rt_new46 [C model sim]: deck 5,569,233 + w01a 2,268,266 = 7,837,499 (gl45's 7,837,390: +109, +0.001 %).
  EBOOT acc34bf90c17a32c88c4b3fecf6c9ab2.  First link's logs kept in build_gl46/fl46a.
- .me_bss 0x7f500 -> 0x7f580 (+0x80 = wit_sh), same 64-alignment groups.
- pk46 = psp + cfg/mgs2_gl46.cfg + hashref (gl45's) + pad.txt (gl45's pk_f45; build_gl38/pk_f38 is gone).
- FAKE STOPS on the emulator (DEV cfg_emu, never delivered): fk1 (vb 3050, an ME turn) and fk2 (vb 3150, a main turn): both painted
  ("MAIN CPU STOPPED / PH LG00 VB 03035 / PL 0500 ME 2C90AD / S 0003 HB 00015F") in both frame buffers, state 1, paints 2, viewed in
  the container only.  Self-test (stand-in) PASS 84/84.  Game folders deleted.
- RUNNING: fin46.sh (f2 package, f3 XP check, fh1/fh0 heap pair; k0cmp45, turnchk45, rd46pc, rdbbox).  Then: pack46, README, notes.

## 3 2026-11-28 ~18:10 UTC: gates passed, package made and checked; gl46 COMPLETE (NOT delivered)
- fin46.sh [C emu] on pk46: f2 / f3 / fh1 62/62 = hashref_gl45 (298f4eab), fh0 62/62 = hashref_gl38; f2 / f3 digests + content =
  twin sch arm (0 differing frames); fh1 vs fh0 as gl45; turnchk45 PASS x3; XP DIFFERING 0 (f3 120,645 plans); rd46pc_f: HASHES /
  DIGESTS / CONTENT EQUAL, SCHEDULE CHECK none; rdbbox REACHED ITS END.  Heap worst vb 536 71 + 34 = 106 KB (gl45 122; gate 32);
  picture (ME) heap lowest 94 KB (gl45 110); textures refused 0.  Self-test (stand-in) PASS 84/84 in all four runs; witness state 0.
- Black box [C emu]: f2 0.907 ms mean (max 19.13), f3 1.015, fh1 0.974, fh0 0.998 vs gl45 f2 13.00 (max 27.34).  0 failed writes.
- Speed [C model] model46.sh r1 + d3 (score46_r1_d3.txt): 16 windows gl46 - gl45 main mean -0.01 ms (-0.24 .. +0.27), ME -0.05.
- ME memory: ge_xme_me.o 1,140 -> 4,174 B (main RAM, font included), .me_bss +0x80; deepest new frames wit_paint 136 B under
  xme_me_wait 32 B in the ME's 16 KB region stack (the loop thread's deepest use on the emulator 5,320 B); eDRAM not used by it.
- build_gl46/deliver (pack46.sh, 16 files; every file checks against MANIFEST.md5): EBOOT acc34bf90c17a32c88c4b3fecf6c9ab2,
  mgs2.cfg 6e57d15851ec53465bf7da85711ff89c, hashref 298f4eab0c1a654ded36b64cfa7f08c1, rd46pc.py 12a129e8, rdbbox.py fa63aa7e,
  README c72c3c7a, MANIFEST.md5 f85cfd60d9c8fdd9abe97b03b79da247.  No MGS2_WIT_FAKE in the delivered cfg (checked).
- Attic: README.txt, harness_draft.md, score46_r1_d3.txt, src/ (the 6 changed sources + psp.sh, env.sh, MD5.txt), scripts/ (build
  scripts, tools, rd, cfg, cfg_emu).  The project tree mgs2/main is NOT mirrored (gl46 not adopted yet; gl45's mirror stands).
- Scratch deleted (literal paths): build_gl46/u0, u1, the first link's psp / psp_t / psp_b, ms/em_fk1, em_fk2, em_f2/f3/fh1/fh0
  (fin46), the model's ms folders (model46.sh).  Kept: build_gl46/u, psp, psp_t, psp_b, pk46, model (90 MB), emu_*.
- OPEN: the ME's VRAM reach (the self-test's first run is on the PSP); the poll's power in main turns; FAT data with the file kept
  open (reopened every 16 s); the ME-side self-test / paint path runs only on the PSP; ME work to be described to the owner first.
