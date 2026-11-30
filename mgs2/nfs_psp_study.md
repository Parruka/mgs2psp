# What the NFS PSP projects did, and what MGS2 can take from them

Study of 2026-11-30, thread "Study the NFS PSP recompile ports". Reading only: no build, no PSP run, nothing delivered to the PC.
Sources read (shallow clones, scratch only): jussimir-labs/OpenUG2-PSP at e6471ab (2026-11-23, open beta 0.4.1),
47PADO47/nfs-mw at 12c0a2c (2026-11-29), AndrewAltimit/rust-psp at e4cc06f (2026-10-29), pspdev/pspsdk log since 2026-09-01.
Everything below is in our own words; no code was copied. Their figures are marked **[theirs]** (a claim in their notes or code
comments, not measured by us). Our figures keep our marks ([C], [C model], [I], UNKNOWN). Units for MGS2: ms a game step.

## 0. Short answer

1. **Neither project is a recompile.** OpenUG2-PSP (NFS Underground 2) is a **hand-written native C game** for the PSP (about 61,000
   lines in psp-viewer/, physics taken from the OpenUG2 reimplementation), fed by a PC-side **generator** that converts the player's
   own US disc into PSP-ready data. nfs-mw (Most Wanted) is a **Rust rewrite for PC** (Vulkan/D3D12/GL): it has **no PSP target at all**
   at today's head (no psp, mipsel or rust-psp reference anywhere). So "Most Wanted at 30 fps on PSP" is not shown by these repos.
2. **Their 30 fps is not stable yet, by their own account [theirs]:** "stable 30 fps throughout the game" is still an open roadmap
   item; the 0.4.1 notes say 18 free-roam benchmark stretches met 30 fps on at least 95.8% of frames (PSP-3000 with the PSP-1000's
   memory budget); before 0.4.1 parts of the city dropped below 20 and to about 5 fps.
3. **How they got there:** native logic written for the PSP (so the logic is cheap from the start), all data rebuilt offline into GE
   formats (strips, 8-bit swizzled textures with mip levels, prebuilt GE call lists, visibility sets), streaming with distance detail,
   and a long series of measured small wins: PGO + LTO, a cache-set-aware code order, fewer kernel calls on the GE path, work done every
   other frame where nobody sees it, AI that decides at half rate when no car is close, a detail range that adapts to the GE's room.
   **The Media Engine does only MP3 music** (the firmware's sceMp3); no game work runs on it.
4. **For MGS2 the biggest find is not speed: it is a lead on our random freeze-then-off.** Their notes describe exactly our signature
   (picture stops, PSP switches itself off a little later, no panel) and name two causes on a real PSP that the emulator never shows:
   an **FPU exception** (0/0, sqrt of a negative, inf - inf, x/0) in a thread whose FPU exception enables are on, and **GCC's
   division-by-zero trap** (`break 7`). Both fixed in their port by a few lines. Section 2.
5. **For speed, nothing here changes our rain verdict** (the rain is main-CPU logic, 38 ms a step [C], and their logic is native). The
   useful levers are second-order: LTO on top of our PGO (their -6.9%), a prebuilt-list cache for repeated draws (their 14 ms -> one
   call per segment; matches our H1 / BullyPSP lead), effects every other picture, distance-based half-rate decisions (matches our
   half-rate route), and a kernel-call audit. Ranked in section 4.

## 1. What each repository is

| Repo | What it is | Relevance |
|---|---|---|
| OpenUG2-PSP | Native PSP game in C (psp-viewer/, MIT) + PC generator (Python tools/, Rust native/ packaging) that converts a US Xbox ISO or the US PS2 SLUS_210.65 to PSP data; prebuilt EBOOT in eboot/. PAL refused. Built with PSPDEV v20261001, GCC 15.2 | High: same console, same toolchain as ours, a lot of measured PSP-3000 facts |
| nfs-mw | Rust rewrite of NFS Most Wanted 2005 (PC v1.3) on Vulkan/D3D12/GL; reads the PC install; spec-first process with provenance records for anything taken from decompiled or Ghidra-read code | Low: no PSP. Only its "spec first, provenance per module" discipline is worth noting |
| rust-psp | Rust PSP SDK fork (edition 2024, std overlay, kernel mode). Has an ME task executor in kernel mode (boot the ME, run a function, shared memory through uncached addresses) | Low: our own ME layer already does more (handoff, queues, bit-exact floats) |
| pspsdk | Our SDK. Since our tarball: libc/pthread exit fixes, kernel stubs, and 2026-11-26 "pixel format not set in sceGuStart GU_DIRECT mode" | Low: our gelist builds its own list and relies on sceGuInit defaults; worth a one-line check that we never depend on that path's pixel format |

## 2. The freeze lead (stability)

What their code comments say, in our words [theirs]:

- **FPU exceptions.** The PSP starts threads with the FPU's exception enables **on**. An invalid operation or a float division by zero
  is then an exception; with no PSPLink to catch it, "it stops the whole console, which switches itself off a little later, no panel
  shown". The PS2 and PPSSPP carry on with a NaN, so no emulator test ever sees it. Their fix: every thread runs with the enables off
  (the main thread at start, every other thread through a wrap of sceKernelCreateThread, which also covers library threads), and a
  poll of the sticky flags counts the cases so they can still be fixed. Their beta issues 103 and 108 were such stops.
- **Integer division by zero.** The Allegrex's div/divu never trap (defined results). The trap is GCC's: on MIPS it adds a check and a
  `break 7` after every division by a non-constant. On a player's PSP that break is an exception nobody catches and the console stops
  and switches off (their beta issue 148, a modulo by an empty list's count). Fix: `-mno-check-zero-division` (two instructions fewer
  per division, control flow unchanged so the PGO profile still matches), plus wrappers on libgcc's 64-bit divisions that count a
  zero divisor.

How this meets our facts:

- Our **game thread** runs FCR31 0x01000001 (enables off) [C: main_psp.c, psp_harness A9], and the generator guards every integer
  div/divu with an explicit zero test (recomp.py) [C]. So the game's own code is covered.
- But our **other threads run the kernel's default FCR31 0x00000e00** (idle, battery, diag, callback threads) [C: main/attic/gl39/state.md,
  found while fixing the profiling emulator]. 0xe00 = the enables for overflow, division by zero and invalid operation **on**. Any float
  maths in the battery logger, the black box, H1, the writer, the sound side or a library thread can stop the chip. Whether any of them
  can hit 0/0 or x/0: UNKNOWN (needs a read of each thread's code).
- Our C (boot, runtime, harness, ME glue) is built **without** `-mno-check-zero-division` (BASEF in main/psp/Makefile) [C], so every
  runtime division by a variable carries a `break 7`.
- Our crash catcher 3b records any exception cause, but its self-test is a misaligned load (cause 4) only [C: exc3b.c]. Whether the
  PSP's kernel routes an FPU exception (cause 15) or a break (cause 9) through the same default handler, so that 3b would see it, is
  UNKNOWN. If it does not, such a stop leaves exactly our signature: no crash record, picture frozen, off a few seconds later.
- Against it: our stops cluster in heavy scenes and fit "whole chip stopped" [I, freeze_study.md]; a float fault in a quiet thread
  would more likely be random in time. So this is a **lead, not a finding** [I].

What to do (cheap, exact, no rule touched): set FCR31 enables off (keep RZ/FS only where the game needs them) in every thread we
create and wrap sceKernelCreateThread the same way; add `-mno-check-zero-division` to the runtime/harness C; extend catcher 3b's
self-test with a forced float 0/0 in a thread with enables on and a `break 7`, to learn whether 3b would have caught one. None of
this changes game state, so hashes stay equal.

## 3. Their speed techniques, with their numbers

All [theirs], PSP-3000 unless said, from Makefile and source comments.

| # | Technique | Their number | Do we have it? |
|---|---|---|---|
| a | PGO + LTO together (`-flto=auto` with the profile; `-fprofile-partial-training`, `-fprofile-correction` because threads bump counters without locks) | LTO alone +1.5% CPU a street frame; with PGO -6.9% | PGO yes, LTO no |
| b | Every function in its own section; the frame's hot functions first in .text in a fixed order, each placed on the I-cache sets a replay of the race's traces chose (16 KB, 2-way, 64 B lines); the libraries the frame calls (gu, gum VFPU, libm, libgcc, memcpy/memset) at the head | (no single figure) | Yes: layout_sim and per-stage overlay orders (speed_notes section 21 on) |
| c | GE stall-address update (sceGeListUpdateStallAddr) only once every 32 draws instead of every draw; call lists' stall once in 16 | ~8 us a call; 8 ms of the city's frame | Probably not an issue (gelist builds a whole list and enqueues it), not counted: check |
| d | Static world batches turned into GE call lists once at load (texture, CLUT, UV, draw, return); one call per segment each frame | building ~1000 batches cost ~14 ms CPU a frame, mostly cache stalls on scattered headers | No (our H1 / BullyPSP replay lead, not built) |
| e | Display list written through the cached view, then written back, instead of pspgu's uncached writes | (A/B switch, no figure given) | Our list writes: not checked |
| f | gum on the VFPU: matrix rotations no longer call libm sinf/cosf | ~0.7 us a sinf/cosf | Our runtime/renderer libm use: not checked |
| g | Effects every other frame where it does not show: the headlight ground grid recomputed every other frame and rows that barely moved keep their vertices; paint, highlights and HUD redrawn only when changed; reflections reused | part of 0.4.1's "biggest jump" | Partly: OPT_LITE reduced pipeline on unshown steps, Vita lead "effects on shown steps only" |
| h | AI decides every other 60 Hz step unless within a distance of another car (inputs held between) | every step at 30 fps cost 0.5-1.3 points of frames at 30; behaviour checked over 4 seeds | No (our half-rate study is the same idea at game scale) |
| i | Detail range adapts to the GE's room: the CPU's wait for the last list, over ~10 frames, widens or narrows the near-model range (70 to 130 m) | fixed 130 m: 98.0% -> 78.6% of frames at 30 fps | No |
| j | Offline data: city strips "with turns" (fewer, longer strips) | ~20% fewer vertices, city file 530 -> 442 MB; heaviest stretches 94.6-97.3% -> 97.2-98.6% at 30 | N/A at run time (our geometry comes from the game each step) |
| k | Mip levels made offline for 8-bit swizzled city textures | a far texture that misses the GE's 8 KB texture cache costs ~4x a pixel | No (native ship/people stubs draw level 0 only, as far as I know [I]) |
| l | Fixed 60 Hz physics, frames locked to 2 vblanks with triple buffering; ticks counted from the vblank counter, not from timers | timer rounding had made races run 14-19% fast | Ours: 50 Hz steps by vblank, exact by design |
| m | Integer FPU/division guards (section 2) | -2 instructions per division | No |
| n | I/O: one pack file, a table of the card's names (no folder walks), 32 KB fopen buffer, Memory Stick speed emulated in PPSSPP, every sceIo call counted | (loading only) | Partly |
| o | Memory: heap measured at boot to pick a compact or extended profile; with extended memory the top 4 MB kept free, because a PSP-3000 does not wake from sleep when that memory is all used; on the PSP-1000 the volatile 4 MB lent to the city | — | We see 4 MB less heap from an XMB start than from pclink (7,456 vs 11,552 KB [C]); same order of gap |
| p | CPU clock checked by timing a fixed chain of adds (an ARK clock plugin can override the set clock while the getters say 333) | — | Same "clock proof line", still owed to the gl harness |
| q | A PPSSPP "calibrated" to the PSP-3000 (cache model) for A/B; real PSP checks for each release | — | Yes (our cost model, profiling emulator) |

## 4. Levers for MGS2, ranked

Ranked by value for the deck at 25 fps (and the full game), then by cost. Gains are [I] unless marked.

1. **Freeze guards (section 2).** Not speed, but the stops are the top open stability problem and the full game must play on battery.
   FCR31 enables off in every thread + `-mno-check-zero-division` on our C + a catcher self-test for causes 9 and 15. A few lines,
   exact, no visible change. Do in the next build; if the stops then vanish over a few long runs, it was this.
2. **LTO with the PGO profile, on our C only (boot, runtime, harness, renderer), not on the generated units.** Their -6.9% is on a
   native game; our runtime (scratchpad DMA, io_flush, VIF, VU0 helpers) is where cross-file inlining matters. It was never tried
   with us [C: Makefile]. Guess: -0.5 to -1.5 ms a rain step [I]; LTO has a cost when the profile is stale (their +1.5% alone), so
   always with a fresh profile, and watch the heap low point (PGO text already +66 KB).
3. **Repeated-draw cache (prebuilt GE lists).** Their 14 ms -> one call per segment confirms the BullyPSP lead [[mgs2-survey-leads]]:
   cache our converted GE list for a draw block whose input words are identical to last picture's, and call it. It only cuts our
   converter's share (the MOVE 9.8 ms rain / 4.75 indoors and part of the ME's chain walks), not the game's packet building. Step one
   is still the measurement: how many blocks repeat word for word on w00a. Helps the ME-bound indoor scenes most.
4. **Distance/visibility-based half-rate decisions** (their item h) inside the half-rate route: actors far from Snake and off screen
   step at half rate, near ones at full. Fits plan_halfrate_deck.md and the "rain may go except the lines nearest the camera" choice;
   guards' dice unchanged stays a rule, so guard AI is excluded unless Ffm says otherwise. Value: the only kind of lever that touches
   the 38 ms of logic; size UNKNOWN until the gl48 probe is read.
5. **Effects on shown pictures only, every other picture where it does not show** (their item g): extends OPT_LITE and the Vita lead.
   Candidates: the sea, rain far lines, shadows' update. Each is a deviation to log in DEVIATIONS.md.
6. **Adaptive detail from the GE/ME wait** (their item i): a controller that widens or narrows a cost knob (rain density beyond the
   kept lines, people detail, draw distance) from our existing wait timers. Keeps 25 where the scene allows and degrades only when
   needed. Medium build cost; needs the cuts in 4-5 to exist as knobs first.
7. **Kernel-call and libm audit** (items c, e, f): count sceGe*, sceDisplay*, sceIo* calls a step with link wraps as they do, check
   whether the gelist is written cached or uncached, and whether any hot path calls libm sinf/cosf/sqrtf instead of the VFPU. Cheap
   (one emulator run); gains likely small (<0.5 ms) [I], but at 8 us a kernel call a surprise is possible.
8. **Mip levels for the native renderer's textures** (item k): only for GE-bound pictures; the rain is main-bound, so later.
9. **Sleep reserve** (item o): if Ffm ever suspends the PSP mid-game, keep the top 4 MB free on extended memory or it may not wake
   [theirs]. Not needed for test runs; note for a play build.

Not taken: their offline strip and city rebuilds (our geometry is the game's, built each step), native rewrite of game systems at
scale (against our method; hand translations stay outside the repo), Rust tooling.

## 5. What this says about the big picture

Their 30 fps came from **native logic plus offline data**, then ~6 months of measured micro-work, and it is still not stable. A
recompile of a PS2 game carries the PS2 logic's cost; for MGS2's rain that is 38 ms a step on its own [C], above the 25 ms target.
Nothing in these repos removes that; it confirms the current route: cut or halve logic work where it does not show (half-rate,
distance-based decimation), keep moving picture work off the main CPU, and take the 1-2 ms runtime wins (LTO, DMA fast path, kernel
calls) as they come.

## Summary (English, short)

The NFSU2 PSP port is a native C rewrite with an offline data converter, not a recompile; the Most Wanted repo is a PC-only Rust
rewrite with no PSP code. Their 30 fps holds on about 96% of frames in tested stretches and is not stable everywhere. The Media
Engine only plays MP3. Best find for us: their notes say an FPU exception or GCC's division-by-zero trap stops a real PSP and switches
it off with no panel, which is our freeze signature; our helper threads run with FPU exceptions on (FCR31 0xe00) and our C keeps the
division traps, so the next build should turn both off (exact, a few lines). Speed levers for MGS2, in order: freeze guards, LTO with
PGO on our runtime C, a repeated-draw GE list cache, distance-based half-rate decisions, effects on shown pictures only, adaptive
detail, and a kernel-call audit. None of them changes the fact that the rain's logic alone is above 25 ms a step.
