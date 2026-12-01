---
name: mgs2-status-now
description: MGS2 port live status (plans, build out, what is being built next, open items); read before any MGS2 build or report; older status lines in mgs2/memory_status_archive_2026-11-22.md
metadata:
  type: project
  modified: 2026-12-01T04:00:00.000Z
---
- PAUSED 2026-12-01 ~04:00 UTC (Ffm 01:44 'pause the project, going to focus on ff8 remastered port'): nothing running, nothing out. RESUME FROM mgs2/PAUSED_2026-12-01.md (where the deck stands, routes in order, archive md5s). gl53 (S53 ship from lists built once) exact on the twin but MODEL GATE MISSED: ship 32.6->19.4, ME 121->108, ME with no ship 88 vs gate 85 [C model]; not built, not delivered (attic/gl53 state.md s7). Next on resume: the scene-data route (no PS2 packets, E5 bar), then the logic float/address cut sized on the twin. gl50 still on the PSP stick (MGS2T_gl50; logs fetched): remove on next use, PSP shared with FF8.
- RENDERER (lead 2026-11-23): GE-native steps 1+2 (ship, people; carve 384 KB after vb 24,000; C2 on, DEVIATIONS B7) exact on the PSP (gl41, gl42); design mgs2/native_ge_renderer_design.md, attic/ge_native/. HEAP: watch newlib room at the texture table (vb 536). [[mgs2-outlook]] [[mgs2-halfrate-study]].
- PLANS: mgs2/plan_deck_25fps.md, mgs2/plan_20fps_2026-11-22.md, mgs2/plan_halfrate_deck.md (M4-M10 ON HOLD until the ME is costed, 2026-11-30).
- MANDATE (Ffm 2026-11-27 19:04 "just make it happen, game at almost full speed, 25 fps(i think)"; "you are the boss lead it").
- BUILD READS: prof/hw_glNN/glNN_psp_read.md (gl41-gl50); XMB start = 4 MB less heap (gl42in, gl49 r2).
- gl49 (2026-11-30): an FPE in a helper thread = the freeze signature ([[mgs2-switch-offs]]); XMB-start memory gap to FIX before a play build.
- gl50 READ 2026-11-30 20:3x (prof/hw_gl50/gl50_psp_read.md; harness 'Build gl50'): r1 (pclink, USB charge) EXACT 66/66, no freeze. Lever R (radar lines) ME -2.7 a picture at half rate (~0.7x model); the code refresh cost ME +2.9 -> net 0: rain half rate 9.4 fps (with R). People split [C]: ~282 groups x ~144 us, 3/4 = PS2 state machinery (passes' look-ups 24, GS state+texture 21, register 12.7, A+D 11 us), vertices ~5 us: GE skinning NOT the lever.
- STOP LINE CROSSED (gl50): exact ME route tops out ~10.5 fps rain half rate [I]; main (76.6 a picture) caps at 13. DECISION 2026-11-30 20:3x (told Ffm): change route, draw from the game's scene data (Vita seam); ceiling ~16-20 [I]. Kept on any route: half rate as a real game (M4-M10), XMB 4 MB gap, five logic cuts. gl50 stays on the stick until the next build.
- gl51 + gl52 BUILT, NOT delivered (attic/gl51, attic/gl52; psp_harness): gl51 M51 bits 1+2 exact, model ME -3.2; gl52 N52 people native (pictures 0 px), model ME -5.7, people ~33-35 [I] vs stop line 18.3: NOT MET. LESSON: a path that keeps the PS2 emulation's shared state in step per group (tex-cache LRU, CLUT buffer, GS regs, VU images, drawn areas) adds back what it removes. Refresh fix failed (order fits only its own code). gl53 tried after them (see top).
- MAINLINE: [[mgs2-mainline]]. OWED: rain option shots; old LOGS to prof/; cutscene empty frames at half rate; missing function 242600 past 32,027.
