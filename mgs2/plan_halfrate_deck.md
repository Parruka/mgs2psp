# Plan: the Tanker deck at half rate, to a first PSP build behind a switch (2026-11-28)

Study and twin work only so far: no PSP build, no change to the mainline tree. Inputs: halfrate_study.md (2026-11-07),
halfrate_sizing_2026-11-23.md (M1, M2), the private rate-site notes (facts only, our own words), the gl45 / gl46 PSP readings,
and this session's twin work M3 (running log: halfrate_m3/state.md; work folder /home/claude/hr3, container only).

Marks: [C] measured or read in our code; [C twin] measured on the x86 twin; [C model] the PSP cost model; [I] inferred, basis
named; UNKNOWN, with how we find out. No [I] or [C model] figure here is reached.

Units: a step = one game logic update; a picture = one shown frame. Today 50 steps a second and a picture every 2 steps. Half
rate = 25 steps a second, a picture every step, every rate-dependent number converted a second time (ratio 2 on top of
Konami's own PAL conversion, which our disc already runs).

## 0. Short answers

1. **Snake's and the camera's lateness (M3) [C twin].** Two missing constants and one structural limit:
   - the **rotation approach**: GM_ActControl (ELF 0x106d70) turns every actor's rotation toward its target once a step with
     ELF 0x142ca8 (an unnamed smoothing helper next to GV_NearExp8PV, not in M2's wrapped set). Unscaled, Snake turned at half
     the angular speed in real time and ran off-line at every start and turn. Wrapped (run twice a step at half rate): Snake's
     worst error 951 -> 452, mean 259 -> 122; the camera follows (1,115 -> 684, mean 343 -> 208);
   - the **camera's sway**: two float phases (ELF data 0x17d3a8 / 0x17d3b0) advanced once a step in ELF 0x10b720. Advanced
     twice: the camera's error is 0.0 until Snake moves (it was a +-150 sway in slow motion);
   - Raiden's **turn wait** (stand handler 0x27a3f8: (d >> 10) + 1 steps), his **state clock** (+6 ticks a step at 0x2918c0),
     his **state hold** (4 steps at each state entry) and the libmt **sequence clock** (0x3c2d88): converted. They move his
     state entry 3 vb earlier; on their own they barely move the trajectory, but they are real rate sites;
   - **what is left of Snake, about 4-6 vb (300-500 units while running), is step quantization**: the press is seen up to
     1 vb later, and his state machine needs about 3 one-step transitions (turn wait, state entry, motion set) before the first
     root-motion advance. At 25 Hz each costs 2 vb instead of 1 [C twin dense dumps; I for "not a missing constant"]. The only
     cure is to run the player's act twice a step, which costs about 5 ms a step [C model, deck_costs.md: raiden 3.6 + pl_arm
     1.8]; not proposed.
   - Rejected: doubling the game's step clock GV_Time (0x1e6c34): RAM is corrupted within 20 vb [C twin]. It must stay +1.
2. **Error now (M3 set) on the measurable stretch 30,000-30,960 [C twin]**, same-vblank distance to the full-rate game, worst /
   mean: Snake 505 / 173, camera 1,560 / 285 (peak at Snake's turn), guards w1 2,112 / 638 (one exact 20-vb shift from the
   switch, an artefact of switching mid-run), w2 1,023 / 308, w3 1,281 / 215. The run stops at vb 30,976: the half-rate game
   takes a guard path the full-rate route never ran, and the twin holds only covered code.
3. **"Exact" for a half-rate game** = a new half-rate reference on the x86 twin that the emulator and the PSP must equal hash for
   hash (our method unchanged), plus a behaviour gate against the full-rate game (trajectories, events), plus the full-rate
   path still byte-equal to today's reference with the switch off (§2).
4. **Gain [I]: capped by the ME today.** Half rate halves the main CPU's logic per picture: about 68-80 ms of main work a
   picture instead of 126.6 [C gl46: 63.3 a step]. But the ME is busy 53.6 ms a step in the rain [C gl45], about 107 ms a
   picture if its work is per picture [I]. So the first half-rate build is expected near **9.3 fps (ME-bound)** against 7.9
   today; **12.5-14.7 fps (main-bound)** only once the ME's picture is under about 70-80 ms. The first PSP build is therefore a
   speed probe (M6), early, before the weeks of site work.
5. **Effort [I, can be off by 2x]:** about 7-11 working weeks to a deck that plays at half rate with the behaviour gate met; the
   speed probe after about 2-3 weeks.

## 1. Where M3 left the twin

All runs: route i, the wait word 0x18db74 poked to 2 at vb 30,000 (the game's own 25 Hz mechanism), M2's live-timer fix-ups at
30,001, trajectories every 20 vb. Error = 3D distance in world units between the half-rate run and the full-rate run at the SAME
vblank (half-rate step k against full-rate step 2k), worst and mean over the samples after the switch (M1's and M2's metric,
unchanged). Snake runs about 78 units a vblank, so 78 units is about 1 vb of lag.

| run | batches on top of the previous row | Snake | w1 | w2 | w3 | camera |
|---|---|---|---|---|---|---|
| B0 (M1) | wait word 2 only | 9,481 / 2,078 | 4,683 / 1,878 | 4,602 / 1,810 | 2,552 / 1,303 | 11,062 / 2,495 |
| B5 (M2 end) | M1 16 + G 8 + C 2 + B 2 + L 22 wraps + K 2, fix-ups | 995 / 275 | 2,112 / 742 | 1,023 / 333 | 1,025 / 199 | 1,198 / 432 |
| bT | T: turn wait ceil(n/2), 2 sites | 951 / 259 | = | = | = | 1,116 / 416 |
| bTR | R: state clock x2, state hold 4 -> 2 (5 sites), sequence speed x2 | = bT | = | = | = | = |
| bTRW | W: camera sway phases x2 (ELF, 2 sites) | = | = | = | = | 1,115 / 343 |
| **bX (M3)** | X: rotation approach 0x142ca8 run twice (ELF wrap) | **452 / 122** | 2,112 / 742 | 1,023 / 333 | 1,025 / 214 | **684 / 208** |
| bD (tentative) | D: guards' walk-to-point deceleration 9.6 x4 | 452 / 122 | 2,168 / 728 | 1,067 / 313 | 1,079 / 203 | 684 / 208 |
| bXL vs aL, to 30,960 | M3 set, the longer stretch | 505 / 173 | 2,112 / 638 | 1,023 / 308 | 1,281 / 215 | 1,560 / 285 |

[C twin; 40 samples to 30,800, 48 to 30,960.] All runs' hashes equal the reference at vb 30,000 and differ from 30,100 on; bT, bTR
and bTRW are equal before the switch at every line, bX at all but the 40 cutscene lines of §2 (Gate O). bTR's hashes differ
from bT's (R acts), its trajectories do not.

How the causes were found (the method for the rest of the work): full-rate dumps every vblank and half-rate dumps every 2
vblanks around an event; words that follow the full-rate values STEP for step (not vblank for vblank) are the unscaled ones
(tools/rs.py, cs.py). Each cause took about an hour from dump to patch.

## 2. What "exact" means for a half-rate game

The full-rate state hashes cannot match: the half-rate game's state differs from its first step. Three gates replace the one:

**Gate H (hash, exact, as today).** The x86 twin built with the half-rate switch on is the reference (hashref_hrNN.txt, state
hashes every 100 vb on the measurement route, frame digests as today). The emulator (PPSSPP 62/62 lines, content and digests)
and the PSP must equal it hash for hash. One change per measurement, every change behind its switch, as today. Nothing in our
method changes except what the reference is.

**Gate O (off = today, exact).** With the switch off, the build's hashes equal today's full-rate reference byte for byte
(hashref_gl4x). This proves every rate patch is inert when off. The M1-M3 twins pass it up to the switch with one telling
exception: X (the rotation-approach wrap) already acts in the opening's in-engine cutscenes, where the GAME sets the wait word
to 2: 40 of the 600 hash lines before vb 30,000 differ (vb 4,300-15,000 and 23,800); the state re-converges and equals the
reference at 30,000 and before every later comparison [C twin]. That is the proof that the switch cannot be the wait word.

**Gate B (behaviour against the full-rate game, by measurement).** Same pad script (per vblank; the half-rate game reads it on
even vblanks), compared at the same vblank:
- trajectories of Snake, the camera eye and every guard on the deck: worst and mean same-vblank error over fixed windows.
  Proposed thresholds: Snake worst <= 500 (about 6 vb of lag: the step quantization of §0.1), mean <= 200; camera worst <= 700
  outside Snake's turns, mean <= 250; each guard worst <= 400, mean <= 150, after switch artefacts are removed by switching on
  from the boot;
- events: the same sequence of guard state changes (route-node departures and arrivals, waits, alert / caution / evasion,
  shots) within +-2 steps (+-4 vb); the same script (GCL) events and the same stage change, each within +-10 vb;
- coverage: no "missing function" on the route at half rate (§4 M5);
- dice: the effects draw the shared seed half as often per second, so the guards' later random choices may differ from the
  full-rate game. Gate B logs each random-driven guard decision that differs; if they matter, the mainline's keep-the-dice
  machinery (jump the seed by the draws a skipped full-rate step would make) is the lever.
Gate B is a measured behaviour check, never "exact". Its numbers go in the build's README and in DEVIATIONS.md.

**The switch itself.** The twins use HR_ON = (wait word == 2). That cannot ship: the game's own in-engine cutscenes set the wait
word to 2 already [C, halfrate_study §1], and their numbers must NOT be converted again. The build's switch is a runtime flag
(MGS2_HR, a cfg key, and a harness turn bit for the speed probe's A/B): the frame-start actor waits max(game's wait word, 2)
vblanks, and the rate patches apply only when the flag is on AND the game's own wait word is below 2. Switching on from the boot
(not mid-run) removes the live-timer artefacts (w1's 20 vb, the fix-up pokes).

## 3. The site list and how it is applied

**Today (twins):** text patches on the generated C headers (hr/tw/patch_hr*.py, hr3/tools/patch_m3.py, patch_elf_m3.py), each
"HR ? new : old": 41 sites (M1 16, M2 14, M3 11) and 23 wrapped functions (M2 22, M3 1) so far, plus D (1, tentative). Fragile: a regenerated header loses them.

**For the build: one rate table read by the generator.** Each entry:
`(unit, function bytes hash, guest address, kind, old, new, class, note, evidence)`, where
- kind `imm`: an integer immediate (counts, thresholds, the runtime (5t+1)/6 divisors 6 -> 12);
- kind `flt`: a float built by lui/ori (speeds x2, accelerations x4, gravity as speed x4 per step change as M1 did);
- kind `rd`: a value read from data and scaled where it is read (motion and sequence speeds, M1's playback reads);
- kind `wrap`: a per-step helper run twice a step (the libgv smoothing family, the rotation approach, the camera phases);
- kind `fix`: a live-value fix for a switch made mid-run (twins only; the build switches from the boot);
- class: DT/CV count, TB tick, SV speed, AT4 acceleration, PG gravity, FPS, hand-picked, smoothing, phase; evidence: the run
  and figure that justified it ([C twin] row).
The generator emits `(g_hr_on ? new : old)` at the instruction, so the twin, the emulator and the PSP build from the same code,
and Gate O holds by construction. Functions are matched by their bytes, not their addresses, because each of the 123 stage
images carries its own copy of the shared player, guard and effect code [I, sizing §1]: one table row covers every stage that
holds that function. A table check (tools/hr_table.py, to write) lists for every row: found in which units, reached on the route
or not, and whether its old text matched.

**Seed of the table:** M1-M3's 41 sites + 23 wraps (state.md files), the 43 runtime divisors (19 of the (5t+1)/6 shape), the
private site map's ~270 deck sites with values (sizing §1), then the hunts of §4.

## 4. Milestones, each with its test

| # | Milestone | Test that closes it | Effort [I] |
|---|---|---|---|
| M3 | (done) Snake's and the camera's lateness: T, R, W, X; S rejected; D tentative | §1's table [C twin] | done |
| M4 | The switch and the rate table: MGS2_HR flag (with the cutscene rule of §2), the generator reads the table, the M1-M3 sites move into it; the twin switches on from the boot | Gate O on the twin (hashref byte-equal with the flag off); the from-boot half-rate twin reproduces bX's errors or better; table check: every row matched once | 4-6 days |
| M5 | Coverage of the half-rate route: a coverage run of the half-rate game on the deck (and the stages it reaches), a new reduced translation that holds the extra paths (the first one: guard code 0x242600 at vb 30,976) | the half-rate twin runs route i to vb 31,400 and the alert stretch 36,4xx-37,8xx without "missing function" | 3-5 days |
| M6 | **First PSP build: the speed probe.** The M4/M5 build, half rate on in the rain turns of the schedule (alternating with full-rate turns in one run, deterministic, so the twin reproduces it); behaviour as far as M3 got, not for play | Gate H: emulator 62/62 = the half-rate twin's hashref, content and digests; PSP run exact; the log gives ms a picture main and ME, half vs full turns. It settles §5's gain [C] | 3-4 days + one PSP run |
| M7 | The player: Raiden's other step counters (the state step count actor+0xa60 and its readers; the 17 other writers of actor+0xa80; GV_NearTimePV2's turn count CONTROL+48), weapons and hold-ups that the deck reaches | Gate B Snake thresholds on route i and two extra pad scripts (run-stop-run, crouch / crawl, a door); event log same | 4-7 days |
| M8 | The guards: watcher / command / attacker think, turn, look-around and departure counters (the dense-dump hunt per departure lag), D settled by reading its counter, alert and shot paths (SIG_BasicShoot's vblank-parity gate rewritten on the step count), per-step chances doubled where they are gameplay | Gate B guard thresholds and the event sequence (alerts, shots) within +-2 steps on route i and the alert stretch | 1.5-3 weeks |
| M9 | Effects, scripts and the rest: the rain family and the other deck effects (about 110 sites, or left at half speed where cosmetic, logged), GCL waits (the 43 runtime divisors), the game clock's readers that are periods (the step clock itself stays +1), sound requests | Gate B events (script triggers, stage change) within +-10 vb; shots of the rain and splashes against the full-rate game, judged by eye; each cosmetic half-speed effect in DEVIATIONS | 4-8 days |
| M10 | **The half-rate deck build** (for play): the full table on, half rate in every deck turn, the cutscene rule live, README, DEVIATIONS entries, shots | Gates H, O and B all met; the PSP run exact against the half-rate reference; ms a picture [C] | 3-5 days + one PSP run |

Order: M4 and M5 first because every later milestone needs them; M6 next because the gain is the plan's largest uncertainty and
one PSP run settles it; M7-M9 can overlap (one twin run at a time per core). One build out at a time, shared with the mainline.

## 5. Expected PSP gain per picture

Inputs [C]: gl46 rain wait, every cut on: 63.32 ms a step = 126.6 ms a picture = 7.9 fps. gl45's split of the same: logic 38.7,
the game's draw pipeline 20.0, the rest about 5.5 (64.2 - 38.7 - 20.0), ME busy 53.6 a step (10 ms of room). Steady deck: 40 ms
a step, ME-bound (ME 39.7-40.3, main 24.5) [C gl46].

| Per picture, rain wait | Today (2 steps) | Half rate (1 step) | Basis |
|---|---|---|---|
| Logic | 77.4 | 38.7-40.6 | [C] 38.7 a step; +0-5% for the wraps and patched code [I: about 100 wrapped call sites reached, the rotation approach for each controlled actor twice] |
| Game draw pipeline | 40.0 (shown + unshown) | 23.5-28.6 (one shown step) | [I]: the 20.0 average split between a full shown step and the reduced unshown one at 1 : 0.4-0.7; the split is UNKNOWN (steps.csv per step kind gives it) |
| The rest (IOP, sound, harness) | 11.0 | 5.5-11.0 | [I]: per-step or per-vblank work, UNKNOWN which |
| **Main CPU** | **126.6 [C]** | **67.7-80.2 [I] = 12.5-14.8 fps if main-bound** | |
| ME (the picture) | 107.2 a picture (53.6 a step) [C] | about 107 [I: the ME's work is per picture] | |
| **Picture** | **126.6 = 7.9 fps [C]** | **about 107 = 9.3 fps, ME-bound [I]** | |
| GE | | 28-31 a picture [C model, sizing §5] | not the limit |

- So the first half-rate build is expected to gain about **+1.4 fps (7.9 -> 9.3) [I]**, limited by the ME, not +5 to +7.
- The main-bound 12.5-14.8 fps needs the ME's picture under about 70-80 ms: the renderer's remaining steps on the ME side.
  The sizing's earlier 46-67 ms a picture (15-22 fps) assumed the renderer's full set and the logic levers (39-54 a step):
  not reached, and not reachable from half rate alone.
- On the steady deck the ME already caps a picture at about 80 ms (12.5 fps) [C gl46 40 ms a step x 2]; half rate gains
  nothing there until the ME side drops [I].
- Single estimates in this project have been off by 2x. M6 measures the real figures (ms a picture, main and ME, half and full
  turns in one run); nothing in M7-M10 should be committed on these [I] numbers before M6's log is read.

## 6. Visible risks (what a player would notice), for DEVIATIONS.md

| Risk | What the player sees or feels | Size and basis | What we do |
|---|---|---|---|
| Input latency | Snake starts running and turns a little later after a press | about 4-6 vb = 80-120 ms more than the full-rate game at each start and turn [C twin] | accept and log; a player sub-step would cost about 5 ms a step [C model] |
| Pictures | none new: the port shows 25 pictures a second today and still will | [C] | none |
| Wall contact | where Snake stops sliding along a wall | up to about one body width (410 units) at 2x [C twin, M2 collision runs]; no pass-through at 2x-8x | log; rails, ladders and level checks still to test (M7) |
| Guards' timing | patrol departures, arrivals and turns a step early or late; arrival points a little off | today up to 1,000-2,100 units, target <= 400 (Gate B) [C twin] | M8 hunts; log the residual |
| Guards' random choices | after a while guards may choose other voices, looks or routes than in the original | the effects draw the shared seed half as often per second [I]; the reference's 30 fps mode accepted the same [C notes] | log; keep-the-dice lever if a choice matters |
| One-step reactions | hit flinches, invincibility windows and hit-stop rounded to whole 40 ms steps | +-20 ms [I] | halve with a floor of 1 step; log |
| Effects | rain, splashes, ripples and smoke move at half speed where left unconverted | visible on the deck [I] | convert (M9) or log each |
| Scripts and fades | script waits, fades and codec timings rounded to 2 vb | +-20 ms [I] | the 43 runtime divisors to /12; log |
| Sound | sound requests leave at step boundaries | up to 40 ms after the event instead of 20 [I] | log |
| Camera | the camera follows Snake's lag in his turns | up to about 700 units during turns [C twin], 0 at rest | log |
| Cutscenes and menus | none if the cutscene rule of §2 holds; a wrong rule would run cutscenes at half speed or their timers double | [I] | M4 test on the d01t and deck cutscenes |

## 7. Effort [I, can be off by 2x]

| Work | Days |
|---|---|
| M4 switch, cutscene rule, rate table in the generator, table check | 4-6 |
| M5 coverage run and new reduced translation | 3-5 |
| M6 speed probe: build, gates, PSP run, reading | 3-4 |
| M7 player | 4-7 |
| M8 guards (largest: about 500-800 inline counters in the deck's guard code, of which only those reached and mattering are touched) | 8-15 |
| M9 effects, scripts, clock readers, sound | 4-8 |
| M10 deck build, README, DEVIATIONS, shots | 3-5 |
| Twin iteration slack (each remaining error needs its own hunt, M2's lesson) | 5-10 |
| **Total** | **34-60 working days, about 7-11 weeks** (the speed probe after about 10-15 days) |

M3's evidence on speed of work: the dense-dump method found each of the 4 causes in about an hour, so the per-site hunt is
quicker than sized; but each fix moved less than its look suggested (T and R barely moved Snake's path), coverage stops the
twin early, and the structural lag cannot be closed by constants. The sizing's 6-10 weeks moves to 7-11. The whole game stays
at 4-9 months [I, sizing §5].

## 8. Open questions

1. The ME's work per picture at half rate (the cap of §5): measured only by M6.
2. The split of the game's draw pipeline between a shown and an unshown step today (steps.csv per step kind): sets the main
   CPU's half-rate figure.
3. Gate B's thresholds (§2) are proposals: the lead to confirm or change them.
4. The player sub-step (Raiden's act twice a step): only if 80-120 ms of extra input latency is judged too much; costs about 5 ms
   a step [C model].
5. D: whether the walk-to-point counter at 0x2294c0 counts steps (then x4 is right).
6. Which readers of the step clock GV_Time are periods or phases that need their own conversion (the clock itself cannot change).
7. w1's 20-vb artefact and M2's fix-up pokes disappear when the switch is on from the boot (M4): to confirm.
8. Rails, ladders, jumps and falls at 2x (collision cases M2 could not reach in covered code): after M5.
9. Whether the keep-the-dice lever is needed for the guards' random choices (Gate B's dice log).

## 9. Files

- Running log: halfrate_m3/state.md. Container (lost on a reset; scripts worth keeping can be copied to halfrate_m3/ on request):
  /home/claude/hr3/ (run.sh, tools/rs.py, cs.py, patch_m3.py, patch_elf_m3.py, ccelf.sh, link.sh, trun.sh; bin/boot_TRWX
  6401eb9e = the M3 twin; runs/*/traj.tsv). M2's folder /home/claude/hr/tw is read only.
- Game-derived files (dumps, binaries, translations) stay in the container. Nothing from this work goes to GitHub.
