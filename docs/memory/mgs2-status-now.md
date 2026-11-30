---
name: mgs2-status-now
description: MGS2 port live status (plans, build out, what is being built next, open items); read before any MGS2 build or report; older status lines in mgs2/memory_status_archive_2026-11-22.md
metadata:
  type: project
  modified: 2026-11-30T13:35:00.000Z
---
- RENDERER (lead 2026-11-23): GE-native steps 1+2 (ship, people; carve 384 KB after vb 24,000; C2 on, DEVIATIONS B7) exact on the PSP (gl41, gl42); design mgs2/native_ge_renderer_design.md, attic/ge_native/. HEAP: watch newlib room at the texture table (vb 536). [[mgs2-outlook]] [[mgs2-halfrate-study]].
- PLANS: mgs2/plan_deck_25fps.md, mgs2/plan_20fps_2026-11-22.md, mgs2/plan_halfrate_deck.md (M4-M10 ON HOLD until the ME is costed, 2026-11-30).
- MANDATE (Ffm 2026-11-27 19:04 "just make it happen, game at almost full speed, 25 fps(i think)"; "you are the boss lead it").
- BUILD READS (prof/hw_glNN/): gl42in (indoor K-A 9.6 fps ME-limited; XMB start = 4 MB less heap), gl43 (B), gl44 (V44; r1 froze 17,843), gl45 (F/P/S: rain 7.8 fps), gl46 (black box), gl47 (ME can't see VRAM: witness parked), gl48 r1 froze 18,735 before the probe.
- gl49 READ 2026-11-30 (prof/hw_gl49/gl49_psp_read.md; harness 'Build gl49'): r1 (pclink, AC) EXACT, r2 (XMB, battery) both to vb 32,000, PSP off in the PLANNED END TEST (FPE in a helper thread = the freeze signature: [[mgs2-switch-offs]]). PROBE [C r1, rain, ms a picture]: full 127.9 = 7.8 fps; HALF 106.1 = 9.4 fps ME-BOUND (main 77.1); dry half 8.9 (main 68). r2 EXPLAINED [C]: XMB start = user partition top 4 MB lower -> second frame memory and native people refused -> packets differ (EE state equal), GE waits +20-40. FIX before a play build (find the 4 MB or trim ~1.5 MB).
- ME BY CHAIN [C r1, half, ms a picture; rdme49.py in build_gl49/deliver]: busy 109.6 = people 37.1 (no split yet), ship 30.2 (615 groups x 46.5 us), chain 6 13.0, chain 10 radar lines 6.6, ends 3.2, sea 2.4, records 5.5, lists 9.9.
- DECISION 2026-11-30 13:3x (told Ffm): GO for gl50 = ME build (ship group state cooked at the stub so the ME stops re-reading A+D/GS/texture data; chain 10 cooked per stage; people timers), each in turns, exact; half-rate rain outlook ~12-14 fps [I], 15 with dry deck. STOP LINE re-checked on gl50's log: measured ME cuts must project dry half-rate >= 15 fps, else recommend stopping the deck at its best version. Freeze guards stay on; end test dropped. gl49 still on the stick: remove it when gl50 goes in.
- MAINLINE: [[mgs2-mainline]]. OWED: rain option shots; old LOGS to prof/; cutscene empty frames at half rate; missing function 242600 past 32,027.
