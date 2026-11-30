---
name: mgs2-outlook
description: What frame rates the MGS2 PSP port can reach (25 fps outlook, the corrected estimates, step budgets, memory budget) and what Ffm was told and when
metadata:
  type: project
  modified: 2026-11-30T13:10:00.000Z
---

- STOP LINE (Ffm 2026-11-28 21:34 'wen is your line to call it?'): not mine to cancel; I give a straight go/no-go. Speed: after gl48 (half-rate probe) + the ME drawing work, rain still MEASURED under ~15 fps with no costed lever -> recommend stop or the smaller version. Freeze: a no-game stress EBOOT also freezes -> no full playthrough. Told: 25 in the rain out of reach, 20 under even odds.
- SMALLER VERSION (Ffm 21:36 asked; answered 21:4x, mgs2/smaller_version_2026-11-28.md): TANKER EDITION = Tanker chapter only, half-rate game, dry deck (no rain incl. near lines, flat sea, still ropes, fixed lamps; guards' dice kept), closer fog, no trail, simpler shadows/effects, lower-quality sound if needed. Main ~54-68 ms a picture [I] = 15-19 fps; ME 107 must ~halve (UNKNOWN); sound +7.5 a step not paid yet. Promised: gl48, then a DRY-DECK TURN (all cuts on, both processors timed) before building it; under ~15 -> recommend stop.
- FULL NATIVE? (Ffm 2026-11-19 15:34 "would we gain fps? possible? idc how long"; answered 15:5x, mgs2/native_port_answer.md): yes, but the gain is mostly the native renderer (Phase 2): light deck ~20-25 fps after it, ~25 plausible with native C for the hot ~200 functions; rain 11-20 fps under ANY approach unless lighter content [I]. Full rewrite not recommended even with unlimited time (13,500 functions, no source). Promised: A/B of 5-10 hot functions native vs recompiled, after the renderer.
- MEASURED 2026-11-30 (gl49 r1, exact) [C]: rain wait full 7.8 fps, HALF 9.4 (ME-bound, ME ~104 ms a picture, main 77), dry half 8.9; smaller version with today's ME ~9 fps; main alone dry half 68 ms = 14.7 fps. Per the STOP LINE the ME work comes next: cost a ~40% ME cut (15 fps) before M4-M10 or a stop call.
- AT ANY COST (Ffm 16:00): game code ~1.5x, ME runs effect actors, no exact maths/address checks, lighter content; half-rate game (one step a picture, timers/animation/physics rescaled, proof gone, months) = the only route to 20 in the rain. mgs2/halfrate_study.md (wait word 0x18db74).
- 25 FPS OUTLOOK (2026-10-24, mgs2/outlook_25fps.md): frame rate = game speed (no time step); 25 everywhere not realistic [I]; recommended keep going. Deck free-play logic (model): effects 23.2 of 48 ms, gameplay 22.1.
- Budgets: ~12 ms of logic per step at 25 fps (2 steps a frame, ~20 ms per step in all); the GE frame must fit 40 ms with the CPU busy. x86 profile (2026-10-19): ~80% of the time in the PS2 draw pipeline (DG_ActLast, mostly VU0 micro code).
- Memory (2026-10-21): 51 MB user = 32 MB PS2 RAM, ~4.5 MB stage code, main code a few MB, 1 MB gfx buffer, ~2.2 MB stacks; the volatile 4 MB holds the SPU2 RAM (2 MB) and the picture's frame memory (2 MB). The full -O2 code does not fit (audit H1): hot set per stage + an exact interpreter for the rest [[mgs2-audit]].
