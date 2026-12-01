MGS2 gl51: A SPEED MEASUREMENT OF TWO MEDIA ENGINE LEVERS FOR THE NATIVE GROUPS (M51 BIT 1: TEXTURE BY RECORD, BIT 2: THE
GS REGISTER PACKETS IN LINE). Like gl50, the end of the run switches things on and off in turns on purpose. The game is gl50's (the
same hashes to the end). Personal use only, do not share: it contains code built from your MGS2 disc.
2026-11-30. Build notes: mgs2/main/attic/gl51 (state.md sections 6-10, harness_draft.md, this README).

WHY gl51. gl50's run showed the rain wait at half rate held by the Media Engine (ME); the people (np6) cost the ME about 36.6 ms a
picture there. gl51 takes two pieces of the ME's per-group work for the native groups (people and ship) and does them a cheaper way,
with exactly the same output (the PC twin compares every GE list of the route, word for word):
  - BIT 1, TEXTURE BY RECORD: the ME's texture look-up (TEX0 / CLAMP / TEXA -> GE texture) is answered from a table of the picture's
    earlier answers when what it read is unchanged (the cache's entries, its mode words, the palette rows and their identity). The cache's
    own bookkeeping is replayed in today's order. Twin: 85 % of the look-ups answered; 3,119,248 checked against today's path, 0 differ.
  - BIT 2, GS REGISTER PACKETS IN LINE (needs bit 1 in this schedule): the native groups' A+D packets (GS register writes) go straight
    to the same register writes, without the general GIF decoder. Twin: 100 % of them (15,896,065) in line; all checked, 0 differ.
  - BIT 4 (the held call made from the stub's record): LEFT OUT. Its proof (that later calls never read the VU words the native groups
    would no longer write) and the record build are each a build of their own.
  - The plan's other parts of bit 2 (skipping per-group palette loads, one drawn mark per run, the cooked GS state) are NOT built:
    the palette rows of different loads pile up in the palette buffer, so a skipped load cannot be replayed cheaply; the drawn mark needs
    a proof not yet run; the cooked state was worth about 0.3 ms a picture [estimate].

HOW TO RUN (as gl50):
  - Run on the AC ADAPTER (the round plug), not on USB power and not on the battery alone. The in-game plugin OFF.
  - Start it from PSPLink (PC control) as before, if you can.
  - The files go over the last build's folder on the stick (renamed MGS2T_gl51). The zip MGS2T_gl51.zip holds them in one folder,
    MGS2T_gl51. USE ONLY THIS mgs2.cfg, THIS pad.txt AND THIS hashref.txt WITH THIS EBOOT.
  - It ends at vb 32,000, like gl50. THERE IS NO END TEST (MGS2_ENDTEST=0): at the end screen press X as before and start
    "PSPLink (PC control)" so the logs can be copied to LOGS\gl51.

AFTER A FREEZE: as gl50. Look at the screen first and take a photo if it shows a red band or a red record. Then start ONLY "PSPLink
(PC control)", never the game, copy the logs to LOGS\gl51.

THE TURNS (each 100 vblanks; t = (vb - 24,000) / 100; to t64 exactly gl50's). "m1" = M51 bit 1 on, "m3" = bits 1 and 2 on, "R" =
gl50's lever R (the radar lines) on:
  t65 half m0 | t66 half m1 | t67 half m0 | t68 half m3 | t69 half m0                      (vb 30,500-31,000; R off)
  t70 DRY half m0 | t71 m1 | t72 m0 | t73 m3 | t74 m0, all five with R                       (vb 31,000-31,500)
  t75 full m0 | t76 full m3 | t77 full m0                                                   (vb 31,500-31,800; R off)
  then the walk: t78 full m0 (frame digests), t79 DRY full m3 (frame digests).
  Each M51 turn is compared with its two m0 neighbours (same rate, same deck, same R). So the run measures M51 off, bit 1, bits 1+2,
  each with R off (t65-t69) and with R on (t70-t74), mostly at half rate, plus bits 1+2 at full rate.

WHAT CHANGED (each behind a switch; with M51 0 the old path runs):
  1. MGS2_M51_CYCLE (new cfg line): the M51 word per turn (1 = bit 1, 2 = bit 2, 4 = bit 4: not built). The main CPU passes the turn's
     word to the ME with each picture (the hook's begin word, bits 25-28). MGS2_M51 sets one word for the whole run (not in this cfg).
  2. Lever R moved to t70-t74 (gl50 had it in t66 t68 t71 t73 t76); the pokes, dry words, pad and digests are gl50's, so hashref = gl50's.
  3. The people timers (MGS2_NAT_SPLIT=1), gl50's freeze guards (fpu49, div49), MGS2_ENDTEST=0, the memory lines at start: as gl50.
  4. The code: gl50's profile and gl50's code order, kept to the byte for every function gl51 did not change: the changed objects were
     compiled with gl50's command lines and profile; the functions that grew left a pad of their old size in place and were put at their
     old place modulo 8 KB (the PSP's instruction cache sets). The texture look-up keeps gl50's code: the M51 version is a copy of its own.
     The cost model on the same work as gl50 (M51 off) [cost model, an estimate, not a result]: ME +0.9 ms a picture, main CPU -0.2.
  Memory: the program ends 32 KB higher than gl50's (layout pads); the heap's worst moment on the emulator has 262 KB free (gl50
     322 KB by the same measure; the gate is 32 KB), 0 textures refused.

WHAT THE RUN SHOULD SHOW (rd51pc.py prints all of it):
  - HASHES TO vb 30500 61/61 EQUAL, HASHES AFTER vb 30500 5/5 EQUAL (gl50's), DIGESTS and CONTENT of t78 and t79 EQUAL, SCHEDULE CHECK
    none, DRY CHECK equal, XP DIFFERING 0, the title gl51.
  - M51: one line a turn (look-ups, answered, recorded, not in the table, stale by cause; A+D packets in line, the generic way) and the
    totals against the emulator's (there: look-ups 237,499, answered 199,255, A+D in line 196,444). CHECK: answers only in m1 / m3 turns,
    packets in line only in m3 turns. Then each M51 turn against its two neighbours in ms a PICTURE (wall clock, main CPU, ME).
    Expected [cost model, an estimate, not a result; ME levers have given 0.5 to 0.7 of their model figures on the PSP]:
      bit 1 at half rate:        ME -0.65 ms a picture (PSP about -0.3 to -0.5), main CPU about the same;
      bits 1+2 at half rate:     ME -3.2 ms a picture (PSP about -1.6 to -2.2), main CPU about the same;
      bits 1+2 at full rate:     ME -3.1 ms a picture (PSP about -1.5 to -2.2), main CPU about the same (full rate is held by the
                                 main CPU, about 125 ms a picture, so the screen does not change there).
    The model has one instruction cache for both processors while the ME has its own, and single estimates have been off by 2x.
  - THE STOP LINE: the people's ME time a picture at half rate with every bit on, against 18.3 ms. Expected: NOT MET. gl50 measured
    36.6 ms a picture for the people at plain half rate; bits 1 and 2 are about two thirds people work, so about -1 to -1.5 ms a picture
    on the PSP [estimate]: about 35 ms a picture. The parts that would reach the line (bit 4, the palette loads, the flush by record)
    are not in this build.
  - PEOPLE NP6 SPLIT, ME BY CHAIN, MEMORY AT START, GL49 FREEZE GUARDS (fpu49 "00000e00 > 00000000", div49 0, poke49 10 entries, END
    TEST OFF, "records in crash.txt 0"), the known np6 'left' 141 at vb 29,600: as gl50.
  - rdbbox.py: REACHED ITS END / EXITED IN ORDER.

THE FILES OF THE RUNS BEFORE ARE KEPT, AT EVERY START (as gl44-gl50): log.txt, battery.txt, crash.txt, steps.csv and bbox.txt become
*_prev1 (and _prev1 becomes _prev2). Copy all of them with the logs (PSPLink).

Files (md5 in MANIFEST.md5): EBOOT.PBP, ovl_d00t.bin, ovl_d01t.bin, ovl_init.bin, ovl_n_title.bin, ovl_r_title.bin,
ovl_r_tnk0.bin, ovl_w00a.bin, ovl_w01a.bin, mgs2.cfg, hashref.txt (gl50's), pad.txt (gl50's), rd51pc.py, rdbbox.py, this README.
The disc pack (mgs2disc.pak) and SLES_503.83 already on the stick stay as they are. No new file in the tree is a hand translation
of a game function (gl51's changes are the harness's and the translator's own code).

Reading the logs on the PC:   python -I rd51pc.py <LOGS\gl51>      and      python -I rdbbox.py <LOGS\gl51>   (-p1: bbox_prev1.txt)
