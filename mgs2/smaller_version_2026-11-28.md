# The smaller version: a Tanker edition with bigger visual cuts (2026-11-28)

Ffm asked at 21:36 UTC: "what is your vision to smaller version with bigger visual cuts". This is the fallback path that
the stop line names: if the full-look deck cannot reach about 15 fps, this is what I would build instead of stopping.
Marks: [C] measured on the PSP or read in code, [C model] from the cost model, [I] inferred, UNKNOWN where nothing measures it yet.

## What it is

- **Scope:** the Tanker chapter only, playable from start to end with saves. The Plant comes later, and only if the
  Tanker plays well. One chapter means a few stages to profile, convert to half rate and test, instead of the whole game
  (half-rate sites: deck about 900-1,200, whole game about 4,300 [I, halfrate_sizing_2026-11-23.md]).
- **Game:** the half-rate game of plan_halfrate_deck.md (logic once per picture, 25 game steps a second). The player
  feels Snake start and turn about 0.1 s later [C twin, M3].
- **Look, the cuts beyond today's:**
  1. Dry deck: no rain at all (the lines nearest the camera go too), no splashes or puddle rings, a calm sea drawn as a
     simple moving surface instead of the wave mesh, still ropes, lamps without their fades. The guards keep their own
     dice (DEVIATIONS G1), so they behave as now.
  2. Fog closer on the deck, so the far parts of the ship are drawn less often.
  3. No motion trail (consent 2026-10-18), simpler shadows, fewer sparks, smoke and steam.
  4. Sound at lower quality (lower sample rate, fewer voices) if the full mix does not fit.
- **Unchanged:** story, cutscenes, the guards' behaviour, items, controls, the full 480x272 picture.

## Numbers: the deck in the rain, ms a picture (20 fps needs both processors at 50 or less)

| | Today, full rate | Half rate | Half rate + the cuts above |
|---|---|---|---|
| Main CPU: logic | 77.4 [C gl45/gl46] | 38.7-40.6 [I] | about 29-33 [I: the weather, rope and lamp actors left after B and V44, about 6-10 a step, from the gl16 model's 17.7 minus the measured cuts] |
| Main CPU: draw pipeline | 40.0 [C] | 23.5-28.6 [I] | about 19-24 [I: the sea 3.5 [C model], far parts 1-3 [I]] |
| Main CPU: the rest | 11.0 [C] | 5.5-11.0 [I] | 5.5-11.0 [I] |
| **Main CPU** | **126.6 [C]** | **67.7-80.2 [I]** | **about 54-68 [I] = 15-19 fps** |
| **ME (the picture)** | **107 [C]** | **about 107 [I]: gl48 measures it** | **UNKNOWN: a dry-deck turn measures it** |
| Sound, not paid yet | | | +7.5 a step on one processor [C v24s, main CPU]; half of that at a lower sample rate [I] |

- Indoors (w01a) the main CPU is no problem at half rate: about 36 ms a picture [I: logic 17.4 + pipeline about 13 + rest
  about 5, from gl42in]. The ME is the only wall there (about 96-100 ms a picture today [C gl42in, per step x 2]).
- So even the Tanker edition reaches 20 fps on the deck only if the ME's picture work about halves, and the main CPU is
  still a few ms short [I]. Without the ME work, both deck and indoors stay near 10 fps.

## How we find out before building it

1. gl48 (being built): does the ME's time per picture fall at half rate?
2. A dry-deck turn in the next build: every cut above switched on at once (drawing hidden, and the game-side ones with
   the dice kept), both processors timed. That is the ceiling of the Tanker edition.
3. If that ceiling stays under about 15 fps on the deck with the ME work costed, I recommend stopping (see the stop line).

Each cut, if it becomes a default, is logged in DEVIATIONS.md and shown to Ffm with shots first.
