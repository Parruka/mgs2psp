# gl51 design: the ME's state machinery for the people and the ship (cooked per record and pass)

2026-11-30, agent design task for the lead. NO PSP build, NO delivery. Marks: [C twin] measured on the x86 twin (build_gl51 tw / tw2 /
tw3 / tw4, the deck route of runs51.sh = gl50's sch50d keys through the ME walk, MGS2_NAT_LW=2); [C model] gl50's cost model windows
(build_gl50/model e1 / e2, gl50's own EBOOT; ms a PICTURE); [C PSP gl50] prof/hw_gl50/gl50_psp_read.md; [I] inferred, basis named;
UNKNOWN with how to find out. "The reference reading" is hd_study/search_ans_2026-11-30_seam.md (facts only, nothing copied).
Turns: t = (vb - 24000) / 100; half rate rain t65-t69, dry half t70-t74, full rate t75-t77, the walk t78-t79.

Every probe below is x86-only and reads only (ge/xlme.c MGS2_P51, ge/gelive.c gl_tex_cb, ge/xconv.c xc_gs hook): the probe runs'
hashref equals gl50's lw50 byte for byte, and their 29,890 "picture:" + "natz:" lines have the same md5 as gl50's lw50 log [C twin].

## 1. Where each item goes: function, what it computes, what its output depends on

People group, gl50 PSP plain half, us a group [C PSP gl50]; functions from ge/natsplit.h stage marks and the model's call edges [C model e1].

| item (us) | functions | computes | output depends on |
|---|---|---|---|
| passes' look-ups 24.0 | gl_pass -> xc_hold_pass -> xc_pass_look (xc_gs + gl_tex_cb -> gl_tex -> tk_get_um, touch, tk_pal, gu_clut_id, add_tex) | each extra pass's (2, 3) GS state and GE texture | the GS registers after the pass's A+D list (TEX0/CLAMP/TEXA/ALPHA/TEST/PRMODE), FRAME (fbp for a render-target test), the GS memory identity of the texture's and CLUT's blocks (upload records), the CLUT buffer |
| to the hold 21.2 | gl_call -> xc_hold_test, xc_hold (xc_gs, gl_tex_cb as above) | can the call be held; its GE state (XcGs); its main texture | as above for the main pass; entry and hy word (VU T+0x14) |
| register 12.7 | xl_lane_p06 (ud_new / ud_eager / ud_ok, vif_cmd, xl_vif1_span, own_fill) | the group's UNPACKs registered: VU block, material, header copied; stream descriptors | the stub record's pointers and the packet's VIF codes (game memory) |
| A+D 11.1 | call -> gif_qw -> gf_reg (-> gu_clut_load on TEX0/TEX2 with a load) | the GS registers the call's A+D list writes; the CLUT buffer | the A+D list bytes at the record (material pointer) and the incoming registers / CLUT buffer |
| call kept 8.8 | xc_hold (the held image copy and slot) | the VU image the flush will read | VU T+0..0x15 (matrices, lights, header) |
| walk and pointers 7.3 | lw_nat6 (lw_nptr) | the record, the five pointers, entry to the translator | the stub record (NatP6 72 B) |
| call's rest 3.2 | call (PRIM from the tag template, T+0..0x14 decoded) | PRIM, the call record | tag template, VU T |
| drawn areas 2.6 | gf_drew -> drew_ctx -> gu_drawn | marks the GS blocks the draw writes (FRAME/ZBUF area) | FRAME, ZBUF, the draw's rectangle; whether a transfer wrote there since |
| walk's end 1.6, way back 1.2 | lw_nat6 end, translator return | | |
| flush N-ref 44 / N-copy 61 | gl_flush -> xc_held_run -> xc_lit -> xc_lit_c2 (vc_p06_c2 header/bones/lights, vc_p06_c2z depth range, vc_p06_c2bl N-copy vertices, strips, cook's check) | GerLit/GerC2 batches, depth range | the held VU image (per-picture matrices), the cooked mesh, the held state/texture |

Ship group (~615 a picture, ~46.5 us [C PSP gl50]); model e1 (t65/67/69), ms a picture, calls a picture [C model]:
- tk_get_um 3.92 (772 calls; ship ~25 % of look-ups [I, gl_tex edges 270 of 1,074]) + touch 1.28 + tk_pal 1.04 + gu_clut_id 0.91 + gl_tex 2.04
  + add_tex 0.61: the GE texture for TEX0/CLAMP/TEXA: front memo (valid while xfers+local+drawn+dt_fail unchanged), else the memo by the
  upload records' signature (gu_pages_sig), then the palette identity (gu_clut_id) each look-up, LRU touch, palette entry. Depends on
  TEX0/CLAMP/TEXA, the upload identities of the texture's blocks (psm, bp, bw, rect, EE source, size, 64 sampled words or a full hash
  when the source is volatile), the CLUT buffer's identity, drawn marks (render target).
- gu_clut_load 3.04 (1,125 calls, all from xl_p04_fast: ~1.9 a group): the CLUT buffer after a TEX0/TEX2 write with a load. Depends on
  CBP/CPSM/CSM/CSA/CLD and the CLUT blocks' upload identity.
- gf_reg 1.31 (1,903; ship 562): register writes and their triggers. Depends on the A+D list bytes.
- gu_drawn 1.51 (2,072; ship 560) + gu_drawn_again 0.29 + drew_ctx 0.38: drawn-area marks. Depends on FRAME/ZBUF/rect and transfers since.
- xl_p04_fast 5.46 (602): the group's decode (VU data, A+D inline, the call); state part UNKNOWN (no stage split of P04 in gl50's read;
  NS_* ship split on the PSP would give it).

## 2. The memo: how often a group's inputs equal the previous picture's [C twin, tw3, MGS2_P51 levels, per turn]

| level (hash of) | people t65-t74 (half) | people t75-t79 | ship t65-t74 | ship t75-t79 |
|---|---|---|---|---|
| full (record, VU block, streams, state, textures) | 0.000 | 0.000 | 0.000 | 0.000 |
| geometry (record, VU T, streams) | 0.000 | 0.000 | 0.000-0.001 | 0.000 |
| state incl. incoming GS registers | 0.000-0.020 | 0.980-1.000 | 0.000-0.020 | 0.980-0.999 |
| state, incoming registers but FRAME (0x4c/0x4d) | 0.996-1.000 | 0.999-1.000 | 0.999-1.000 | 0.995-1.000 |
| state without incoming registers (A+D bytes, hy, texture keys) | 0.997-1.000 | 0.999-1.000 | 0.999-1.000 | 0.995-1.000 |
| texture keys | 0.997-1.000 | 1.000 | 1.000 | 0.999-1.000 |

- Geometry never repeats (the camera's bob moves every matrix every picture): no per-group result memo; the memo is the STATE.
- At half rate the only incoming register that changes picture to picture is FRAME (the double buffer) [C twin]; FRAME is read only by
  gl_tex's render-target test and the drawn areas, so the cooked state leaves it out.
- Distinct a picture: people 282 groups -> 49 states, 23 textures (t64-t69); 360 -> 83 / 39 (t71-t77); 377-404 -> 92-104 / 41-42 (the
  walk). Ship 590-649 groups -> 342-371 states, 56-65 textures.
- Invalidators a picture (t64-t79): page uploads (0x124d48) 43-50, local copies 0, new drawn areas 0 (0.1 at the t50 cut), CLUT loads
  1,095-1,170, texture-cache evictions 0 (5 a picture in the cut's first 100 vb), misses 0 (9), palette misses 0 (one each at vb 29,398
  and 31,8xx), render-target textures 0, cache uses 756-812, page CLUT overrides (+0x344) 0 of 32 pages.

## 3. Texture identity from libdg data [C twin, tw2 / tw3, vb 24,000-32,000]

The reference reading says a mesh packet's material pointer (desc+0x14/0x18/0x1C) is the GS block of a 0xA0-byte texture record
(name code +0x10, archive code +0x14, GS block from +0x20: CLAMP / TEX2 / TEX0 / ALPHA data). Checked on OUR PAL binary:
- TEX0 at every people / ship look-up = the TEX0 data word of the A+D list at the group's material pointer (the half's last record
  for that VU address): ship 388,861 of 388,861, people 1,007,913 of 1,007,913; CLAMP equal too in all [C twin].
- The word at material pointer - 0x0C matches a page's archive code (+0x328 of the 32-entry page list at 0x1e6820, count 0x18e8f0)
  except ship 60 / people 47,190 look-ups (records outside the list: keyed by record alone) [C twin]; so material pointer = record+0x20.
- Key (record pointer, the page's texel / CLUT / override pointers, the look-up's lowest alpha) -> the cache's texture key: 362 keys
  (ship 276, people 86) over 1,396,774 look-ups; 3 changes, all ship record 00cfac40 (page 26) at vb 29,398 / 31,012 / 31,879, TEX0
  equal, texels + palette CONTENT EQUAL, the key alternating between 2-3 values: the page's re-upload came with another identity (EE
  source / CLUT identity) for the same bytes [C twin, tw3].
- So identity = record pointer + a version, exact, when the version bumps on: (a) an upload whose identity differs from the last one on
  the record's texel or CLUT blocks (the uploads compute that identity already: 43-50 a picture); (b) a page's +0x33c / +0x340 / +0x344
  change (0 on the route); (c) a CLUT override (load-replace / move-replace lists, whole-archive CLUT: none on the deck, per the
  reference reading); (d) any drawn mark on the blocks (render-to-texture: 0 here). Animated CLUTs and streamed pages are (a); the radar
  is chain 10 (sprites / other paths, not these records): not keyed this way. The cache key stays today's (so frame tables and
  digests stay equal); only the SAMPLING per look-up goes.
- Palette: TEX0's CLD is 0 on the ship record seen (00040405dd40a000): the CLUT comes from the same record's TEX2 write [I]; no look-up
  depended on another record's CLUT (0 conflicts) [C twin].

Cooked state per (records, pass ordinal): tw4 check (key: the group's three material pointers + the ordinal of xc_gs in the group ->
XcGs without offset / scissor; offset, scissor and FOGCOL counted apart), vb 29,500-32,000: ship 708,174 GS states on 129 keys, people
782,085 on 58 keys, STATE CHANGED 0, offset / scissor / FOGCOL changed 0 [C twin, tw4]. So the GE state of every pass (blend, alpha and
depth test, fog, texture function, PRIM bits) is a function of (records, pass ordinal) on this route; FRAME is the only per-picture input.
This matches the reference reading C (blend from the record's ALPHA, wrap from its CLAMP, tests from the pass kind) [C twin].

## 4. The design (people first, then the ship), exact

What the stub records (main CPU, 0x12e8b8 / 0x1214a0): as today (NatP6 72 B / NatGrp 48 B: material pointers, streams, header, mscal)
plus nothing new; the main side's PS2 packet build for these groups is the separate route item (the lead's new route).

Cooked once per (record pointer, pass ordinal), on its first use by running today's path once and keeping the result ("PassCook", ~64 B):
the XcGs fields without FRAME / offset / scissor; the batch flags (xc_state); hold or not (xc_hold_test); the GS registers the record's
A+D list leaves (final values, for the end state); the CLUT load it makes (TEX2/TEX0 with CLD); the texture key and GerTex description.
Invalidated by the record's version (section 3) and by a different incoming value of a register the list does not write (checked per
run: one compare of the run's incoming register image).

Per picture: a table record -> (cache entry, frame texture index, XcTex), filled on first use in the picture through today's tk_get_um.

The ME per group per picture (people):
1. read the stub record; per pass one compare (material pointer, flag) against the mesh's cook slot -> PassCook;
2. texture: the picture table (one compare of the picture stamp); on its first use in the picture: today's look-up; else replay what
   today's hit does to the cache (touch of the entry and its palette, use counters) and add_tex in today's order (same frame table);
3. write the held call (XcHeld) straight from PassCook + the VU block (the image copy stays: the flush reads it);
4. no A+D decode, no per-group CLUT load, no per-group drawn mark.
Per native RUN (the walk's merge of consecutive native records): write the GS end state once (the last group's register values from its
PassCook, the last CLUT load made for real through gu_clut_load so the CLUT buffer and its identity are today's, the loads counter
advanced by the skipped ones), and the drawn mark once (idempotent inside a run: no transfer lands inside a run [I, check: gu stats]).
What stays live: the cache's LRU / palette entries (replayed), misses (today's path), the frame texture table order, FRAME, the depth
range, everything at the flush.

Ship: the same PassCook and texture table keyed by NatGrp.mat; xl_p04_fast keeps the VU / streams decode and drops the A+D decode,
gf_reg, the per-group gu_clut_load (1,125 a picture -> one a run) and gu_drawn.

Flush (people): the cook's check by record identity (mesh pointer + version) instead of content: 3.7 / 7.5 us a group [C PSP gl50] ->
~1 [I]. Header / bones / lights from the game's per-joint data (the reference reading D: screen, inv_mat correction, light direction and
colour matrices, fog word, final after the screen pass) belongs to the snapshot route, not to this step.

## 5. Model: ME ms a picture before / after [before C model, gl50 windows; split and after I]

People / ship split by call shares from e1's edges [I]. "After" removes the functions' cost listed in section 4 and adds the replay
(~1.2 us model a look-up, ~0.3 us a group) [I].

| windows | ME before | people before | ship before | people after | ship after | ME after (incl. refresh fix -2.7) |
|---|---|---|---|---|---|---|
| e1 t65/67/69 half rain | 111.67 | 31.3 | 16.7 | ~16.9 (-14.4) | ~9.2 (-7.5) | ~87 |
| e1 t66/68 half rain, lever R | 107.53 | 30.4 | 16.5 | ~16.4 | ~9.1 | ~83 |
| e2 t70/72/74 dry half | 117.49 | 34.5 | 18.0 | ~18.6 | ~9.9 | ~91 |
| e2 t71/73 dry half, R | 115.63 | 34.7 | 18.1 | ~18.7 | ~10.0 | ~89 |
| e2 t75/77 full rate | 121.51 | 35.8 | 18.1 | ~19.3 | ~10.0 | ~94 (main-bound at full rate) |

The PSP: people 36.6 ms a picture at plain half [C PSP gl50]; at the model's -46 % [I] -> ~19.8; at history's 0.5-0.7x of an estimate
-> ~24-28 [I]. Single estimates have been off by 2x. Content digests and hashes: equal by construction (today's path fills each cook and
each picture's first look-up; the A/B in turns compares them); the prototype that SUBSTITUTES is NOT built yet (only the shadow checks).

## 6. The code refresh

gl50's fresh PGO + order: ME +2.9 ms a picture on the PSP, +2.73 in the model [C]. The model and the order search simulate ONE I-cache
for both processors; the real ME has its own, so the search traded ME-ME conflicts for main-ME ones that do not exist on the PSP [I].
gl51: link the ME's sections (ge_* .me text) in gl49's order (gl45's order_s2, the gl46-gl49 s2q), new ME functions appended in the ME
pad; keep gl50's main-side order (main -0.06 [C model], nothing to lose). Estimate -2.7 model / about -2.9 PSP [I: the measured
refresh cost, assuming it is all ME placement]. Later: the order search with the ME's code apart (a second I-cache in layout_sim41 and
PspProf for code that runs on the ME): its gain is UNKNOWN until the model has the second cache.

## 7. Proposed gl51 contents (each exact, its own switch, A/B in turns against today's path in one run)

1. Refresh fix (link only, two runs as gl50's): model -2.7 [C model diff], PSP ~-2.9 [I].
2. M51 bit 1, texture by record (people + ship): the per-picture table + version + replay. Model people -4.7, ship -2.0 [I].
3. M51 bit 2 (needs bit 1), cooked state, no A+D decode / per-group CLUT loads / drawn marks for native groups; GS end state a run.
   Model people -4.5, ship -5.5 [I].
4. M51 bit 4 (needs 1 + 2), held call written from the stub (people): register, call's rest, passes' look-ups. Model people -4 [I].
5. M51 bit 8, the flush's cook check by identity: model -1 [I].
Sum model ~-24 ms a picture at half rate rain [I]; on history (ME levers delivered 0.5-0.7x of the model) -12..-17 on the PSP.

## 8. The stop line (people ME at half rate <= ~18.3 ms a picture)

At full delivery the design brings the people to ~17-20 ms [I]; at history's 0.5-0.7x to ~24-28 [I]. So it is reachable only if this
lever delivers far better than the past ME levers, or with the snapshot route's flush work (header / bones / lights from the game's
joint data, N-copy gone) on top. Honest read: NOT likely in gl51 from state machinery alone; the PSP turns of items 2-4 settle it.
