# gl50 on the PSP: the read (2026-11-30 20:3x UTC)

Run 1 of gl50, started from the PC (PSPLink), 2026-11-30 19:40-20:10 UTC, USB charging (external power 0 the whole run, 74 -> 88 %).
Reader output: rd50_out_part1-4.txt here (rd50pc.py + rdbbox.py, run on the PC; the 6 per-turn tables left out). Logs: PC
Desktop\mg2 port\LOGS\gl50 (26 files, md5 = the stick). Marks: [C] measured on this run, [C model], [I] inferred, UNKNOWN.

## Exact [C]

- Hashes 66/66 EQUAL (61 to vb 30,500 = gl49's reference; 5 after = gl50's twin). Digests 100 EQUAL, content 100 EQUAL.
- Crash records 0, END reached, black box: the program exited in order (seq 1798, t 1820 s, vb 32,000). No freeze.
- Schedule check none. Heap headroom 11,472 KB at start, lowest ~2,828 KB (vb 536). Lever R's counters = the emulator's run
  (500 runs, 103,750 items, 102,000 passed, EQUAL). Dry counters equal. Problem counters none (np6 'left' 141 at vb 29,600,
  as before). Freeze guards on: 9 threads FCR31 0x00000e00 -> 0, zero divisors 0, end test off.

## Lever R, the radar lines (chain 10) [C, ms a PICTURE, each R turn against its two neighbours]

| kind | wall | main | ME | chain 10's walk |
|---|---|---|---|---|
| half rate, rain (t66 t68) | 105.9 vs 108.8 (-2.95) | 77.2 = | 104.4 vs 107.1 (-2.7) | 4.15 vs 7.35 |
| half rate, dry (t71 t73) | 112.3 vs 113.9 (-1.6) | 68.2 vs 67.8 | 111.2 vs 113.1 (-1.9) | 4.17 vs 7.27 |
| full rate, rain (t76) | 130.3 vs 129.5 (+0.8, main-bound) | 127.7 | 114.2 vs 119.1 (-5.0) | 4.18 vs 7.45 |

Model said -3.3..-3.9 ME: measured -1.9..-2.7 at half rate (~0.7x). Rain at half rate with R: 9.44 fps (9.19 without).

## The code refresh (fresh PGO + order) [C, two runs: gl50 r1 vs gl49 r1, t55-t64, same schedule]

Half rate rain 109.0 a picture (9.17 fps) vs gl49's 106.1; ME 106.2 vs 103.3 (+2.9). Model said +2.7. So gl50's net at half rate
is ~0: with R 105.9 = gl49's 106.1. Full rate 127.8 = gl49 (main-bound). Next build: go back to gl49's order for the ME side
or train the order with the ME's code apart [I].

## The Media Engine by chain [C, rdme49.py, ms a PICTURE]

| group | busy | walks | people | ship | sorted (6) | radar (10) | sea | ends | records | lists |
|---|---|---|---|---|---|---|---|---|---|---|
| plain half (7 turns) | 107.8 | 93.0 | 36.6 | 30.0 | 12.9 | 7.4 | 2.5 | 1.9 | 5.2 | 9.5 |
| R plain half (2) | 104.4 | 89.6 | 36.7 | 29.7 | 12.9 | 4.15 | 2.5 | 1.9 | 5.2 | 9.4 |
| dry half (3) | 112.6 | 96.7 | 40.3 | 31.2 | 12.2 | 7.3 | 0.2 | 3.8 | 5.6 | 10.1 |
| plain full (8) | 111.4 | 96.3 | 38.8 | 30.4 | 13.0 | 7.5 | 2.5 | 2.5 | 5.1 | 9.8 |

From t70 on more people are in view (np6 groups 18,000 a turn vs 14,100): people 41.2 there, so the dry turns read worse than
the plain ones for the scene, not for the cut.

## Where the people's 37 ms go [C, NS_B6W/B6F, us a group, plain half, 5,896 groups timed at the walk]

~282 groups a picture (360 from t70), ~144 us each:
- At the ME's walk, 93.7: passes' look-ups 24.0, to the hold (test, GS state, texture) 21.2, register 12.7, A+D packet 11.1,
  the call kept 8.8, walk and pointers 7.3, call's rest 3.2, drawn areas 2.6, walk's end 1.6, way back 1.2.
- At the flush, N-ref (62 %) 44.0: header, bones and lights 13.5, strips + GE data 12.2, depth range 7.1, cook's check 3.7,
  passes into the frame 3.5. N-copy (38 %) 60.8: vertices copied and redone 13.4, strips 11.9, header 11.5, depth range 10.8,
  cook's check 7.5.
- So ~3/4 of a people group is the PS2 drawing's state machinery (looking up passes, texture and screen state, decoding the
  PS2 register packets); vertex work is ~5 us a group. GE skinning would save ~2 ms a picture [I]: NOT the lever.

## Memory at start (pclink start) [C]

User partition free 764 KB (largest block 512 KB); MGS2T 43,390 KB of segments from 08804000 (bss 39.8 MB); newlib break 0b264000.
The 4 MB XMB-start gap needs the same lines from an XMB start: UNKNOWN until then.

## STOP LINE (set 2026-11-30 13:3x): CROSSED

15 fps on the dry deck at half rate needs <= 66.7 ms a picture on BOTH processors. Measured now: ME 111 (dry, R), main 68.
The ME levers left on this route [I, ~0.5-0.7x history]: people's look-ups and GS-state memo -5..-7, chain 6 native -2..-4,
records and lists -2, the refresh back -2.5: ME ~95 -> ~10.5 fps in the rain at half rate; the main CPU caps the route at
~13 fps (76.6 a picture) whatever the ME does. Rain at half rate today = 38 % game speed.

## DECISION (lead, 2026-11-30 20:3x)

The deck is not stopped; the ROUTE changes. Both processors pay for copying the PS2's way of drawing: the game builds PS2
packets (pipe 25 ms a step on the main CPU) and the ME takes them apart again (~106 ms a picture). New route: draw from the
game's own scene data at the Vita version's seam (vita_port_study.md idea 3): the main CPU runs the logic, the bone matrices
and a snapshot of the draw queues; the ME builds GE lists from the snapshot and cooked models, with no PS2 packets.
Ceiling [I]: main ~41 logic + snapshot + rest -> ~16-20 fps in the rain at half rate, limited by the logic.
Order: (1) design, costed on our PAL binary, with a search of the reference for the seam; (2) prototype on the people (their
37 ms) in turns against today's path, logic exact, pictures compared; NEW STOP LINE: the people from the snapshot must cost
<= 1/2 of today's people (ME) and take their packet build off the main CPU, else stop and offer the slow playable deck;
(3) then class by class (ship, sorted effects, stage, sea). Shared with any route and kept: half rate as a real game (M4-M10),
the XMB 4 MB gap, the five exact logic cuts.
