# gl45 on the PSP: read 2026-11-28 (run 15:43 UTC, battery alone)

Source: LOGS\gl45\rd45_out.txt (sent by the PC in 2 parts; part 1 is gl45_turns.txt here). Every figure below is [C] from that file
unless marked.

## Exact
HASHES 62 EQUAL (a628149c02ac), DIGESTS 61 EQUAL (b49027a4f0da), CONTENT 61 EQUAL (115731d80ddd); SCHEDULE CHECK none.
Problem counters: nat none, np6 none, people growth late none, F1 0/0, XP DIFFERING 0 (720 plans; 120,645 over the run), native
step 1 declined 0. ME picture loop: posted 165,336, dropped 0, 314 turns. Black box: 1,789 records, EXITED IN ORDER, write 19.20 ms
mean. No freeze. Battery 93% -> 87% in 1808 s, external power 0 the whole run (adapter not feeding: ask Ffm to check the plug).

## The cuts (GL45 LEVERS: pairs with two base neighbours; ms a PSP step, main CPU)
| stretch | lever | n | main | range | model x 0.87 [I] |
|---|---|---|---|---|---|
| rain wait | F | 1 (t63) | -1.00 | | -0.87 |
| rain wait | P | 1 (t55) | -1.15 | | -1.42 |
| rain wait | S | 1 (t61) | -3.43 | | -3.15 |
| rain wait | ALL | 3 (t53 t59 t65) | -5.89 | -6.64 .. -5.49 | -6.02 |
| walk | ALL | 2 (t69 t71) | -8.81 | -9.52 .. -8.10 | -9.6 |
| steady deck (t23-t45) | each | 1 each | within -0.56 .. +0.03 | | -0.34 .. +0.20 |
Single levers add to -5.58 against ALL -5.89: they add up. The gain is in the pipeline column (rain ALL pipe -5.44, logic +0.64,
ME -1.19): picture preparation, as designed. The model's 0.87 factor holds again (gl44's V44 also landed on it).
Deck stretch t1-t21 and t47 swing by up to 17 ms either way (scene loading and camera changes), base turns included: not the cuts.

## Means (digests off)
Rain wait: base K-N2BV 69.96 (n 7) = 7.15 fps; ALL 64.18 (n 2) = 7.79 fps; logic 38.7, pipeline 20.0, ME 53.6 (ME has 10 ms room).
Walk: base 72.82 = 6.87 fps; ALL 64.28 = 7.78 fps.
Steady deck K-N2 48.05 (n 25, all deck turns incl. the loading ones); ALL 47.53.
V44 again: K-N2BV minus K-N2B -0.50 (one K-N2B turn only; gl44's 3 pairs -1.29 stand).

## Counters (GL45 CUTS)
F: rain 1,282,342 stores / 184,996 transfers, to the general path 0 (deck 3, t4 = the first ones, by design).
P: builder returned 9,611 in the rain, run there 0. S: StoreMatrixObjs 4,480 + sea 400 returns in the rain.
Option B: rain turns shadowed every call, a poll due 0, a guard 0. V44: 8,200 stubbed / 1,500 skipped a turn, as gl44.

## Where this leaves the rain
After gl43 + gl44 + gl45 the rain wait is about 64 ms a step = 7.8 fps with every cut on [C], from about 79 before gl43.
Main CPU: logic 38.7 + pipeline 20.0 + the rest. 25 ms a step (20 fps) is out of reach of picture-preparation cuts: the logic alone
is 38.7. The route for the rain is the half-rate game (mgs2-halfrate-study), with the cuts kept.
