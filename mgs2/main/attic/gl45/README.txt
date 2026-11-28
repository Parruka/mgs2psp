MGS2 gl45: THREE CUTS OF THE MAIN CPU'S TIME, EACH IN ITS OWN TURNS: F (a short path in the runtime for the game's scratchpad
transfers), P (the game's own people builder left out on steps that are not shown, and a cheaper reuse check), S (two picture-only
functions left out on steps that are not shown). NONE CHANGES ANYTHING ON SCREEN. A MEASUREMENT build like gl39 to gl44: from the
deck on (vblank 24,000), turns of 100 vblanks switch things on and off, and in some turns NOT EVERYTHING or NOTHING is drawn, ON
PURPOSE. Personal use only, do not share: it contains code built from your MGS2 disc.
2026-11-28. Build notes: mgs2/main/attic/gl45 (state.md, deviations_draft.md, harness_draft.md, score45_final.txt).

HOW TO RUN (please follow this):
  - Run on the AC ADAPTER (the round plug), not on USB power and not on the battery alone.
  - The in-game plugin OFF.
  - The files go over the last build's folder on the stick (renamed MGS2T_gl45). At the end ("Press X to exit") the build WAITS
    on its end screen: press X and start "PSPLink (PC control)" so the logs can be copied to LOGS\gl45.
  - About as long as gl44's run.
  - USE ONLY THIS mgs2.cfg WITH THIS EBOOT: gl44's cfg words (ff9ff9ff, ffbff9ff, fffff9ff) have the new bits set and would turn
    every cut ON in every turn.

THE FILES OF THE RUNS BEFORE ARE KEPT, AT EVERY START (as gl44). Before it writes anything, the build renames the files of the run
before: log.txt, battery.txt, crash.txt, steps.csv and bbox.txt become log_prev1.txt, battery_prev1.txt, crash_prev1.txt,
steps_prev1.csv and bbox_prev1.txt, and the _prev1 files of the run before that become _prev2 (older _prev2 files are deleted).
The shots (shot_*.bmp, live_*.bmp, zbuf_*.raw) are not renamed. Copy all of them with the logs (PSPLink).

AFTER A FREEZE: start ONLY "PSPLink (PC control)", NEVER the game, and copy the logs to LOGS\gl45 (the black box and the _prev
files make a frozen run readable). And please note, no tool needed (it tells power, heat and a stuck chip apart):
  - the sound: did it stop, go on playing, or buzz (a short sound repeating)?
  - the power LED: steady, blinking, or off?
  - how many seconds from the freeze until the PSP switched off (if it did)?
  - was the back of the PSP hot?
On the PC:   python -I rdbbox.py <LOGS\gl45>   (-p1 reads bbox_prev1.txt) says how the black box ends.

THE BLACK BOX (MGS2_BBOX=1, on in this mgs2.cfg, as gl44): bbox.txt is made at its full size at the start (3,600 lines of 128
bytes, 461 KB) and one line a second is written into it from the first window on by a thread above the game's priority (the
file's size never changes, so a power-off cannot cut it short). rdbbox.py prints the last 20 lines and which case the end is:
"the game counter STOPPED while the heartbeat went on N s" (the system survived a stall; the tag says where the game thread was),
"BOTH END IN THE SAME SECOND" (the whole chip stopped), or the run's own end. gl44's README has the line's fields.

THE THREE CUTS (new in gl45). Each has its own bits in the turn's OPT2 word (a bit SET = the cut on in that turn) and is on only
in its own turns (the table below). All three leave out or shorten work whose result is never shown or is the same.
  F (bit 23, 00800000), runtime only. The game's screen pass moves its data through the scratchpad with two DMA channels; each
    transfer is 7 register writes and 1 read, and each write went through the runtime's general store path (the address decoded
    twice, a copy into the register page, and for the start bit a routine written for all ten channels). With F the runtime does
    the same end result at once for these two channels: the same bytes copied in the same order, the same registers, the same
    interrupt and the same game time. Anything unusual (chain mode, a transfer leaving the scratchpad, each channel's first four
    transfers) still goes the general way.
  P (bits 24 and 25, 03000000).
    a: on a step whose picture is not shown, the game's own people builder (0x12e8b8) builds packets for a picture that is never shown. In a turn
       whose people are drawn natively it is already left out on shown steps; with P it also returns at once on unshown steps.
    b: the native people's reuse check (is the mesh cooked earlier still the game's?) adds the same words up with a cheaper pair
       of sums.
    c (cfg, whole run): MGS2_NGE_HPROBE=0, the reuse check's timing probe (gl42) off.
  S (bits 26 and 27, 0c000000). On a step whose picture is not shown, two functions that only make packets for the picture return
    at once: StoreMatrixObjs (0x120860, the objects' matrices for the picture) and the sea's builder (0x13bf78).
    (A third function, DG_WritePrimPacks 0x12d910, was tried and DROPPED: its caller sends what the function leaves in the
    scratchpad even on an unshown step, and the twin stopped at vblank 3,599. No word sets its bit.)
  What you see: NOTHING CHANGES on screen. Checked on the PC twin of this build [C twin, route i to vblank 37,800; three arms on
  this table: the cuts never on / in their turns as delivered / on in every word; and, before that, each cut alone on from the
  boot on gl44's table]:
  - With every new bit off the twin gives gl44's hash file byte for byte (685 lines).
  - F alone, on from the boot: the hash file is STILL gl44's byte for byte (the game's whole state, the sound state), and every
    picture, seed and time is equal. F changes nothing the game or the screen can see; it only costs less.
  - P's part b alone: the same, byte for byte.
  - P's part a and S: the seed log is identical in all arms: every act's seeds and game time at entry (27,764 lines from vblank
    23,000), every seed change with the act that drew it (98,024) and the splash acts' times (12,310); the act log's 13,059
    scheduler passes have the same acts, seeds and times. The sound state's hash is equal at all 685 points. Every picture is equal:
    37,800 live lines, 14,203 digest and 14,203 content lines.
  - Read hash (everything the game reads outside the draw pipeline, vblank by vblank, in the emulator's trace build): the number of
    reads is equal in all 37,799 vblanks in all arms. P (a and b) changes no value read: 0 vblanks differ in its turn. With S the
    values differ in 317 vblanks of the delivered table (49 in each rain turn with S and 1 in the turn after, 8 in t73, 9 late in
    the route) and 1,139 with S in every word. Looked at load by load in 37 of the 317 and 41 of the 1,139 (86 logged vblanks,
    12.2 million loads an arm): 112 and 358 loads differ, never an address, and all are leftovers no code acts on:
      * one load a rain step: an effect routine (0x331160) keeps VU0's clip flags in a stack slot and tests only the three newest
        judgements (its own); the bit that differs belongs to the oldest one, left by whoever clipped before it (the sea's
        builder, when it ran);
      * the w lane of scratchpad quadwords in the deck's first scene, and four unwritten bytes of 32-byte scratchpad records late
        in the route (the tanker): read only by the stages' plain quadword copy, which carries them along; no other load ever
        sees them.
    So what the anatomy left open (does game code read a flag or a level of detail the sea's builder writes?) is settled for this
    route: nothing the game decides on differs.
  - A second check of S (dev, PC only): at each of 134,520 + 3,196 returns every register the skipped function would have written
    was filled with a marker; the run's hashes, pictures and seeds stayed byte for byte the same. No caller uses what the two
    functions leave in a register.
  - The game's state hash differs with P's part a and S by design (packets and matrices of steps whose picture is never shown,
    which no game code reads; 124 of 685 lines from vblank 24,500), so hashref.txt is gl45's OWN (md5 298f4eab...).
  - Also on this table: with F alone or P's part b alone in EVERY word the hash file is the never arm's byte for byte, and with P
    (a and b) in every word no vblank's reads differ.
  On the emulator [C emu]: 62 of 62 hashes = gl45's hashref; the content of the two digest turns' frames = the twin's; the
  cuts' counters ("g45 turn" lines) are the twin's turn for turn.
  WHERE THE CUTS WORK. In the rain the unshown pipeline calls carry real work, so P and S find it: a rain turn has about 2,200 to
  3,100 people-builder returns, 1,000 to 1,350 StoreMatrixObjs returns and 100 sea returns. On the steady deck the unshown call
  has almost nothing in it (about 50 returns a turn, no sea; the first deck scene t0-t9 a little more), so THE DECK'S P AND S
  TURNS MEASURE ALMOST NOTHING BY CONSTRUCTION (P's part b and F still work there, F on about a tenth of the rain's transfers on
  the steady deck). The rain is where gl45 is read.

Option B and V44 (gl43's and gl44's) are now the baseline of the rain: ON IN EVERY RAIN TURN t50-t73 (V44 off only in the anchor
t57). IN B TURNS THE FAR RAIN, THE SPLASHES AND THE RIPPLES ARE MISSING ON PURPOSE (as gl43 and gl44: only the streaks and the
nearest drop sheet stay; Ffm's consent 2026-11-22). gl44's two full-rain anchors (t50, t56) and its standing-picture turns in the
rain (K7B, K7BV) are gone: the rain's picture moves in every turn.

What it is: gl44's build + the three cuts. A new EBOOT, the 8 files next to it, and these changes in mgs2.cfg, each marked 'gl45':
  1. The OPT2 words: e01ff9ff (B, V44 and the cuts off: before the turns, the deck's base, the anchors), e03ff9ff (B), e07ff9ff
     (B + V44), and each with a lever's bits: F +00800000, P +03000000, S +0c000000, all three ("ALL") +0f800000.
  2. A new turn table (below): the deck's base is K-N2 (ship + people native) with a lever in every second turn; the rain's base
     is K-N2BV (gl44's best kind) with a lever in every second turn.
  3. MGS2_NGE_HPROBE=0 (P's part c).
  4. hashref.txt is gl45's own (above).

THE TURNS (100 vblanks each; B = option B; V = V44; F, P, S = the cuts; + on, - off; OPT2 word = MGS2_OPT2_CYCLE's; NGE =
MGS2_NGE_CYCLE's digit; bound = MGS2_BOUND_CYCLE's kind; XP as gl40-gl44; digests: none exist before vblank 29,490):
  vblanks       turn kind                        B V F P S  OPT2 word  switches             digests               shots        scene
  24000-24099   t0   K-A all drawn, today        - - - - -  e01ff9ff   NGE 0  bound 0  XP 3  none (before 29,490)  -            deck, change of scene
  24100-24199   t1   K-N2 ship+people native     - - - - -  e01ff9ff   NGE 2  bound 0  XP 3  none (before 29,490)  -            first deck scene
  24200-24299   t2   K-A all drawn, today        - - - - -  e01ff9ff   NGE 0  bound 0  XP 3  none (before 29,490)  24246        first deck scene
  24300-24399   t3   K-N2 ship+people native     - - - - -  e01ff9ff   NGE 2  bound 0  XP 3  none (before 29,490)  -            first deck scene
  24400-24499   t4   K-N2 + ALL                  - - + + +  ef9ff9ff   NGE 2  bound 0  XP 3  none (before 29,490)  -            first deck scene
  24500-24599   t5   K-N2 ship+people native     - - - - -  e01ff9ff   NGE 2  bound 0  XP 3  none (before 29,490)  -            first deck scene
  24600-24699   t6   K-N2 + F                    - - + - -  e09ff9ff   NGE 2  bound 0  XP 3  none (before 29,490)  -            first deck scene
  24700-24799   t7   K-N2 ship+people native     - - - - -  e01ff9ff   NGE 2  bound 0  XP 3  none (before 29,490)  24786        first deck scene
  24800-24899   t8   K-N2 + P                    - - - + -  e31ff9ff   NGE 2  bound 0  XP 3  none (before 29,490)  -            first deck scene
  24900-24999   t9   K-N2 ship+people native     - - - - -  e01ff9ff   NGE 2  bound 0  XP 3  none (before 29,490)  -            first deck scene
  25000-25099   t10  K-N2 ship+people native     - - - - -  e01ff9ff   NGE 2  bound 0  XP 3  none (before 29,490)  -            deck, change of scene
  25100-25199   t11  K-N2 + S                    - - - - +  ec1ff9ff   NGE 2  bound 0  XP 3  none (before 29,490)  -            deck (first play)
  25200-25299   t12  K-N2 ship+people native     - - - - -  e01ff9ff   NGE 2  bound 0  XP 3  none (before 29,490)  -            deck (first play)
  25300-25399   t13  K-N2 + ALL                  - - + + +  ef9ff9ff   NGE 2  bound 0  XP 3  none (before 29,490)  -            deck (first play)
  25400-25499   t14  K-N2 ship+people native     - - - - -  e01ff9ff   NGE 2  bound 0  XP 3  none (before 29,490)  -            deck (first play)
  25500-25599   t15  K-N2 + F                    - - + - -  e09ff9ff   NGE 2  bound 0  XP 3  none (before 29,490)  -            deck (first play)
  25600-25699   t16  K-N2 ship+people native     - - - - -  e01ff9ff   NGE 2  bound 0  XP 3  none (before 29,490)  -            deck (first play)
  25700-25799   t17  K-N2 + P                    - - - + -  e31ff9ff   NGE 2  bound 0  XP 3  none (before 29,490)  -            deck (first play)
  25800-25899   t18  K-N2 ship+people native     - - - - -  e01ff9ff   NGE 2  bound 0  XP 3  none (before 29,490)  -            deck (first play)
  25900-25999   t19  K7 nothing drawn            - - - - -  e01ff9ff   NGE 0  bound 7  XP 3  none (before 29,490)  -            deck (first play)
  26000-26099   t20  K-N2 ship+people native     - - - - -  e01ff9ff   NGE 2  bound 0  XP 3  none (before 29,490)  -            deck, change of scene
  26100-26199   t21  K-N2 + F                    - - + - -  e09ff9ff   NGE 2  bound 0  XP 3  none (before 29,490)  -            deck, change of scene
  26200-26299   t22  K-N2 ship+people native     - - - - -  e01ff9ff   NGE 2  bound 0  XP 3  none (before 29,490)  -            steady deck
  26300-26399   t23  K-N2 + ALL                  - - + + +  ef9ff9ff   NGE 2  bound 0  XP 3  none (before 29,490)  -            steady deck
  26400-26499   t24  K-N2 ship+people native     - - - - -  e01ff9ff   NGE 2  bound 0  XP 3  none (before 29,490)  -            steady deck
  26500-26599   t25  K-N2 + S                    - - - - +  ec1ff9ff   NGE 2  bound 0  XP 3  none (before 29,490)  -            steady deck
  26600-26699   t26  K-N2 ship+people native     - - - - -  e01ff9ff   NGE 2  bound 0  XP 3  none (before 29,490)  -            steady deck
  26700-26799   t27  K-N2 + P                    - - - + -  e31ff9ff   NGE 2  bound 0  XP 3  none (before 29,490)  -            steady deck
  26800-26899   t28  K-N2 ship+people native     - - - - -  e01ff9ff   NGE 2  bound 0  XP 3  none (before 29,490)  -            steady deck
  26900-26999   t29  K-N2 + ALL                  - - + + +  ef9ff9ff   NGE 2  bound 0  XP 3  none (before 29,490)  -            steady deck
  27000-27099   t30  K-N2 ship+people native     - - - - -  e01ff9ff   NGE 2  bound 0  XP 3  none (before 29,490)  -            steady deck
  27100-27199   t31  K-N2 + F                    - - + - -  e09ff9ff   NGE 2  bound 0  XP 3  none (before 29,490)  -            steady deck
  27200-27299   t32  K-N2 ship+people native     - - - - -  e01ff9ff   NGE 2  bound 0  XP 3  none (before 29,490)  -            steady deck
  27300-27399   t33  K-N2 + S                    - - - - +  ec1ff9ff   NGE 2  bound 0  XP 3  none (before 29,490)  -            steady deck
  27400-27499   t34  K-N2 ship+people native     - - - - -  e01ff9ff   NGE 2  bound 0  XP 3  none (before 29,490)  -            steady deck
  27500-27599   t35  K-N2 + ALL                  - - + + +  ef9ff9ff   NGE 2  bound 0  XP 3  none (before 29,490)  -            steady deck
  27600-27699   t36  K-N2 ship+people native     - - - - -  e01ff9ff   NGE 2  bound 0  XP 3  none (before 29,490)  -            steady deck
  27700-27799   t37  K-N2 + P                    - - - + -  e31ff9ff   NGE 2  bound 0  XP 3  none (before 29,490)  -            steady deck
  27800-27899   t38  K-N2 ship+people native     - - - - -  e01ff9ff   NGE 2  bound 0  XP 3  none (before 29,490)  -            steady deck
  27900-27999   t39  K7 nothing drawn            - - - - -  e01ff9ff   NGE 0  bound 7  XP 3  none (before 29,490)  -            steady deck
  28000-28099   t40  K-N2 ship+people native     - - - - -  e01ff9ff   NGE 2  bound 0  XP 3  none (before 29,490)  -            steady deck
  28100-28199   t41  K-N2 + ALL                  - - + + +  ef9ff9ff   NGE 2  bound 0  XP 3  none (before 29,490)  -            steady deck
  28200-28299   t42  K-N2 ship+people native     - - - - -  e01ff9ff   NGE 2  bound 0  XP 3  none (before 29,490)  -            steady deck
  28300-28399   t43  K-N2 + F                    - - + - -  e09ff9ff   NGE 2  bound 0  XP 3  none (before 29,490)  -            steady deck
  28400-28499   t44  K-N2 ship+people native     - - - - -  e01ff9ff   NGE 2  bound 0  XP 3  none (before 29,490)  -            steady deck
  28500-28599   t45  K-N2 + S                    - - - - +  ec1ff9ff   NGE 2  bound 0  XP 3  none (before 29,490)  -            steady deck
  28600-28699   t46  K-N2 ship+people native     - - - - -  e01ff9ff   NGE 2  bound 0  XP 3  none (before 29,490)  -            steady deck
  28700-28799   t47  K-N2 + P                    - - - + -  e31ff9ff   NGE 2  bound 0  XP 3  none (before 29,490)  -            change of scene
  28800-28899   t48  K-N2 ship+people native     - - - - -  e01ff9ff   NGE 2  bound 0  XP 3  none (before 29,490)  -            change of scene
  28900-28999   t49  K7 nothing drawn            - - - - -  e01ff9ff   NGE 0  bound 7  XP 3  none (before 29,490)  -            change of scene
  29000-29099   t50  K-N2BV K-N2B + V44          + + - - -  e07ff9ff   NGE 2  bound 4  XP 3  none (before 29,490)  -            rain begins
  29100-29199   t51  K-N2BV + F                  + + + - -  e0fff9ff   NGE 2  bound 4  XP 3  none (before 29,490)  -            rain wait, first turns
  29200-29299   t52  K-N2BV K-N2B + V44          + + - - -  e07ff9ff   NGE 2  bound 4  XP 3  none (before 29,490)  -            rain wait, first turns
  29300-29399   t53  K-N2BV + ALL                + + + + +  effff9ff   NGE 2  bound 4  XP 3  none (before 29,490)  -            rain wait, first turns
  29400-29499   t54  K-N2BV K-N2B + V44          + + - - -  e07ff9ff   NGE 2  bound 4  XP 3  off                   -            rain wait, first turns
  29500-29599   t55  K-N2BV + P                  + + - + -  e37ff9ff   NGE 2  bound 4  XP 3  off                   29502        rain wait
  29600-29699   t56  K-N2BV K-N2B + V44          + + - - -  e07ff9ff   NGE 2  bound 4  XP 3  off                   -            rain wait
  29700-29799   t57  K-N2B native + B, bound 4   + - - - -  e03ff9ff   NGE 2  bound 4  XP 3  off                   -            rain wait
  29800-29899   t58  K-N2BV K-N2B + V44          + + - - -  e07ff9ff   NGE 2  bound 4  XP 3  off                   -            rain wait
  29900-29999   t59  K-N2BV + ALL                + + + + +  effff9ff   NGE 2  bound 4  XP 3  off                   -            rain wait
  30000-30099   t60  K-N2BV K-N2B + V44          + + - - -  e07ff9ff   NGE 2  bound 4  XP 3  off                   -            rain wait
  30100-30199   t61  K-N2BV + S                  + + - - +  ec7ff9ff   NGE 2  bound 4  XP 3  off                   -            rain wait
  30200-30299   t62  K-N2BV K-N2B + V44          + + - - -  e07ff9ff   NGE 2  bound 4  XP 3  off                   -            rain wait
  30300-30399   t63  K-N2BV + F                  + + + - -  e0fff9ff   NGE 2  bound 4  XP 3  off                   -            rain wait
  30400-30499   t64  K-N2BV K-N2B + V44          + + - - -  e07ff9ff   NGE 2  bound 4  XP 3  off                   -            rain wait
  30500-30599   t65  K-N2BV + ALL                + + + + +  effff9ff   NGE 2  bound 4  XP 3  off                   30502 30548  rain wait
  30600-30699   t66  K-N2BV K-N2B + V44          + + - - -  e07ff9ff   NGE 2  bound 4  XP 3  off                   30646        rain wait (heavier)
  30700-30799   t67  K-N2BV K-N2B + V44          + + - - -  e07ff9ff   NGE 2  bound 4  XP 7  on                    30724        rain wait (heavier)
  30800-30899   t68  K-N2BV K-N2B + V44          + + - - -  e07ff9ff   NGE 2  bound 4  XP 3  off                   30826        rain walk
  30900-30999   t69  K-N2BV + ALL                + + + + +  effff9ff   NGE 2  bound 4  XP 3  off                   30926        rain walk
  31000-31099   t70  K-N2BV K-N2B + V44          + + - - -  e07ff9ff   NGE 2  bound 4  XP 3  off                   31048        rain walk
  31100-31199   t71  K-N2BV + ALL                + + + + +  effff9ff   NGE 2  bound 4  XP 3  off                   31114        rain walk
  31200-31299   t72  K-N2BV K-N2B + V44          + + - - -  e07ff9ff   NGE 2  bound 4  XP 3  off                   31264        rain walk
  31300-31399   t73  K-N2BV + ALL                + + + + +  effff9ff   NGE 2  bound 4  XP 7  on                    -            the walk ends
Kinds: deck t0-t49: K-A 2 (t0, t2) and K7 3 (t19, t39, t49), gl44's anchors in gl44's places; K-N2 25; K-N2 + ALL 6 (t4, t13,
t23, t29, t35, t41), + F 5 (t6, t15, t21, t31, t43), + P 5 (t8, t17, t27, t37, t47), + S 4 (t11, t25, t33, t45); every lever turn
sits between two K-N2 turns (t21 and t47 are change-of-scene turns: weaker pairs). Rain wait t50-t67: K-N2BV 10 (t67 with
digests), K-N2B 1 (t57, the tie to gl44's K-N2B turns), + ALL 3 (t53, t59, t65), + F 2 (t51, t63), + P 1 (t55), + S 1 (t61). The
rain BEGINS during t50, so t50 is not read as a base turn and t51 (F) has one neighbour, t52. Walk t68-t73: K-N2BV 3, + ALL 3
(t69, t71, and t73 with digests). (Asked for: 21 lever turns on the deck and 9 in the rain wait; 20 and 7 fit between base turns;
ALL and the rain were favoured.)

What you will see. Before the turns the picture is gl44's. From vblank 24,000:
  - deck: t0 and t2 everything drawn today's way; every other deck turn the ship and the people drawn natively (as gl44's K-N2
    turns); in t19, t39 and t49 (K7) the picture STANDS STILL, as in gl40-gl44.
  - rain, every turn: the far rain, splashes, ripples and foot splash are MISSING ON PURPOSE (option B); the streaks and the
    nearest drop sheet stay. The picture never stands still in the rain.
  - F, P and S change nothing you can see, in any turn.
  THIS IS THE MEASUREMENT, not a fault. The 16 shots and the walk's captures are as gl44's.

What it saves next to the EBOOT (about 25 MB, as gl44): shot_<vblank>.bmp (16), live_<vblank>.bmp, log.txt, steps.csv,
battery.txt, crash.txt, bbox.txt (461 KB), and the *_prev1 / *_prev2 files of the runs before.
What it touches: as gl44. No new import (134 sce* names, gl44's list). No new hardware writes, nothing kernel-mode; nothing
written to flash, 333 MHz as always, no power or clock setting; file writes stay in the run folder; at the end it waits on its end
screen as before (it never exits by itself).
Memory: the image ends at 0b253900, gl44's end (text +208 B, data +16 B; the link's pads keep .rodata, the .bss head
and every ME-shared group at gl44's cache offsets, as before). On the emulator [C emu]:
  - the route's worst moment is the texture table's event at vb 536: 87 KB above the break + 34 KB free top = 122 KB (gl44:
    87 + 34 = 122; THE GATE: at least 32 KB);
  - the ME heap events' lowest room + top: 110 KB (vb 23,676; gl44 110);
  - textures refused for want of memory: 0;
  - at the end, malloc can give 80 KB in 1 block (gl44: 80 KB in 1).

What the run should show (counts that depend on the game's state, not on speed, so the PSP's should be the emulator's run of
this package [C emu]; rd45pc.py checks the first three and the schedule, and prints the rest):
  - All 62 hashes equal to hashref.txt (gl45's own, 298f4eab): rd45pc.py says 'HASHES ... EQUAL'.
  - 61 frame digests and 61 content lines (t67, K-N2BV, 50 frames; t73, K-N2BV + ALL, 11 frames), equal to the emulator's:
    'DIGESTS ... EQUAL' and 'CONTENT ... EQUAL'. The content is the PC twin's in all 61 frames (t73: the three cuts' picture).
  - 29 'g45 turn' lines (the lever turns to t71; t73's would come after the run's end), each naming exactly its turn's cuts as on.
    F turns: deck t6 30,556 transfers, t15 13,234, t21 679, t31 and t43 4,000; rain t51 42,450, t63 40,878. P turns: builder
    calls returned t8 31, t17 0, t27 and t37 50, t47 3; rain t55 2,200. S turns: StoreMatrixObjs returns t11 0, t25, t33 and
    t45 50; rain t61 1,065 and sea 100. ALL turns in the rain (t53, t59, t65, t69, t71): transfers 33,486 to 34,268, builder
    calls returned 2,200 to 2,978, StoreMatrixObjs returns 1,000 to 1,261, sea 100 each. Totals to t72: F stores 2,476,798,
    transfers 359,581, given to the general path 3 (all in t4); P builder calls returned 14,759, run on a reduced call 0; S
    StoreMatrixObjs 7,410, sea 700.
  - 23 'v44 turn' lines (t50-t72): 'V44 on' in every rain turn but t57: line_sph stubbed 8,200, rain.c entries skipped 1,500
    (t50: 2,706 and 495, the rain beginning); t57 'V44 off': by G0 8,200, in place and run 1,500. Short tails 0 and placed
    first 0 everywhere. Totals to t72: stubbed 174,906, by G0 8,200, skipped 31,995, in place and run 1,500.
  - 23 'b43 turn' lines: 'B on' in every rain turn, every call shadowed. Rain wait: floor spawn 2,784, floor update 31,876,
    fall update 21,674, fall dead 95,552; walk: fall update 688, fall dead 33,292; 0 run as translated for a due interrupt or
    a guard (on the PSP a few 'a poll due' are possible and harmless).
  - 'bound totals (gl38)': rain owners' calls 5806 (sheets 4492), left out 4683, near sheet calls kept 1123.
  - 'nge people totals': people calls 63532, meshes reused 63276, cooked 253, NO ROOM 3 (gl44: 0). The three are at vblanks
    31,083 to 31,087 (t70, a base turn of the walk): the cooked meshes' region (384 KB) is full for those steps and three
    people calls take today's path there. They come from THE TABLE (the people are native in every turn from t3 now; gl44's
    table had 38,319 people calls), not from the cuts: the PC twin has the same 3 with the cuts never on. 3 is the expected
    figure, not a fault; more than 3 would be worth a look. 'nge totals': calls 213099, calls native 154126, no room 0.
  - 'gl40 XP totals': plans 120645; XP check: plans compared 720, DIFFERING 0 (MUST be 0).
  - 'F1 totals (gl38)': runs planned 9748, with a problem 0.
  - 'natcull: totals (v3)': effect calls tested 231911, left out 179170.
  - The carve after the opening at vb 24007, as gl43 and gl44. The SCHEDULE CHECK must say 'none' (each turn's OPT2 word, its
    V44 line and its g45 line: F, P and S on exactly in their turns); PROBLEM COUNTERS none.
  - The black box: rdbbox.py says 'REACHED ITS END'.

Known (two points from the checks; neither is a fault of this build, neither changes what the run should show):
  - The rain's first frame, vb 29,086 (t50): the PC check of the native picture against today's path (the heap gate's pair of
    emulator runs) differs in that one frame's content. Cause: option B's own logic (t50's word now carries B; gl44's t50 was
    K-A, B off); with t50's B bit cleared it equals today's. Not F, P or S, not V44, not the native path. Every other frame of
    both runs is equal, and t50 is no digest turn: nothing in rd45pc.py's checks depends on it.
  - The PC's cost-model emulator (a profiling copy of PPSSPP, used only for the [C model] figures below) gave a wrong state
    hash once, at vb 25,000, in its run of the turns t3-t10 (and another wrong value when run again): it is that tool's fault,
    not the build's. The ordinary emulator, run with the very same mgs2.cfg and the same 8 profile windows, gives the reference
    hash there, as do the PC twin and every other emulator run of this package. The difference is 35 words of one buffer of
    numbers the game rebuilds every 18 vblanks, each a few units in the last digit (rounding), rebuilt at vb 24,990, the last
    vblank of one profile window. On the PSP there is no profiler: the PSP's hashes must equal hashref.txt at all 62 points.

The run's measurements (rd45pc.py prints them; ms a PSP step; main = the main CPU's step less its waits for the GE; ME = the Media
Engine's busy time; P = max(main, ME)). Read main first: the rain is main-CPU-bound (gl43's PSP log: K-N2B main 69.32, ME 55.25).
  (a) ALL THREE IN THE RAIN (the figure that counts): K-N2BV + ALL minus its K-N2BV neighbours: t53, t59, t65 in the rain wait,
      t69, t71 in the walk.
  (b) EACH CUT ALONE IN THE RAIN: F t63 (and t51 against t52 alone), P t55, S t61, each minus its K-N2BV neighbours.
  (c) THE DECK: K-N2 + ALL / F / P / S minus the K-N2 neighbours (6 / 5 / 5 / 4 pairs). Expect little from P and S there (above).
  (d) The ties to gl44: t57 K-N2B and the K-N2BV turns against gl44's same kinds; t0, t2 (K-A) and t19, t39, t49 (K7) against
      gl44's same turns.
  rd45pc.py's "GL45 LEVERS" section gives each lever's pairs, range and mean for the deck, the rain wait and the walk.

What to expect of the speed. [C model] = the PC cost model of this build, ms a PSP step (main = game, runtime, the copy plan, the
hash, the rest; ME = the Media Engine; tools/score45.py, attic/gl45/score45_final.txt). [I] = inferred. The model's main has been
above the PSP's (gl43: K-N2B - K-N2 model -5.35, PSP -4.67), so read the PSP's deltas as about 0.87 x the model's. Single
estimates of this kind have been wrong by a factor of two before.
  [C model] the cuts, ms a PSP step, main (the figure that counts in the rain; the base K-N2BV is 76.4 main, 48.7 ME here):
  - (a) ALL in the rain: rain wait 3 pairs -6.19, -6.72, -7.85, mean -6.92 (game -1.39, runtime and plan -5.26, hash -0.27; ME
    -0.39); walk 2 pairs -12.34 and -9.71, mean -11.02 (ME -5.45; the walk's own spread between two base turns is +3.44 /
    -5.77, so read the walk as 'more than the rain wait, by an unknown amount'). On the PSP expect about -6.0 in the rain wait
    (0.87 x the model) [I], about 9 % of the step.
  - (b) each alone in the rain wait (ONE pair each, so no range): F t63 -1.00 (t51 against t52 alone -1.15); P t55 -1.63; S
    t61 -3.62 (game -1.36). Their sum -6.25 against ALL's -6.92.
  - (c) the deck: on the steady deck (7 pairs modelled, t23-t35) every lever is within -0.34 .. +0.20: nothing to measure
    there, as said above. In the first deck scenes (F t6 -5.58, t15 -1.91; P t8 -5.68, t17 -8.09; S t11 -0.46; ALL t4 -1.55,
    t13 +2.40) two base turns differ by up to 15 ms between themselves (the scene moves): no readings.
  - (d) gl45 - gl44 in the same turns with no lever: t57 +0.32, t58 +0.12, t60 +0.30, t62 +0.20 main (the switches' own cost
    in a base turn, about +0.2; ME -0.1 to -1.0); so the PSP's K-N2B and K-N2BV turns should be close to gl44's [I]. The guard
    windows' I-misses are 3-12 % under gl36's.

Files (md5 in MANIFEST.md5): EBOOT.PBP, ovl_d00t.bin, ovl_d01t.bin, ovl_init.bin, ovl_n_title.bin, ovl_r_title.bin,
ovl_r_tnk0.bin, ovl_w00a.bin, ovl_w01a.bin, mgs2.cfg, hashref.txt, pad.txt, rd45pc.py, rdbbox.py, this README. The disc pack
(mgs2disc.pak) and SLES_503.83 already on the stick stay as they are.

Reading the logs: on the PC   python -I rd45pc.py <LOGS\gl45>     (one file, standard library only)
It prints rd44pc.py's sections with gl45's kinds:
  - the end of the run, the crash record;
  - HASHES, DIGESTS and CONTENT against the emulator run of this package (must say EQUAL);
  - the HEAP lines, the carve after the opening, the main-drawing steps before 24,000;
  - the turn table and the SCHEDULE CHECK (each turn's OPT2 word; B, V44, F, P and S on exactly in their turns);
  - each stretch's kinds with the differences, the PAIRS (each lever turn against its neighbours of the base kind) and the
    GL45 LEVERS summary (pairs, range, mean per lever and stretch);
  - GL45 CUTS by turn (the "g45 turn" counters), OPTION B and V44 by turn, with the totals;
  - the people, native step 1, the problem counters, the battery.
And   python -I rdbbox.py <LOGS\gl45>   for the black box (bbox.txt; -p1 for bbox_prev1.txt).
