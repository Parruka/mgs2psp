# How can the Media Engine reach VRAM? (gl47 research, 2026-11-28)

Why we asked: in gl46's PSP run (2026-11-28 18:05 UTC) the witness self-test read `00000010 00000010` at `0xA4000000 + 0x780`. The main CPU had just written `3d1b8e82 c2e4717d` at that VRAM offset through its own `0x44000000`. So the ME's kseg1 view of physical `0x04000000` is not VRAM. It answered, though, with no fault. Marks: [C] measured or read in our code and logs; [S] a public source; [I] inferred, with its basis.

## The short answer

- **Every public source we found either gives the ME no VRAM in its address map, or reaches VRAM from the ME by other means than the ME's own loads and stores.** Nothing public shows ME code storing into VRAM directly. [S, below]
- The likely reason is the bus layout. The ME sits on its own bus with its eDRAM and its media units, and that bus meets the rest of the machine at the DDR (main RAM) controller. VRAM is the GE's embedded memory on the system bus. So the ME's loads and stores reach main RAM and the ME's own memory, but probably not the GE's [I, from the sources' bus and memory maps].
- **Expected result of gl47's probe list: no view reads the pattern.** It is still worth one run. The probes are cheap, and they settle the question on this PSP with [C] instead of [I]. The lead asked for exactly these views.
- **The working route in public homebrew is a frame buffer in main RAM.** The display can scan main RAM: mcidclan's "me-sharing-drawing" sample has both CPUs draw into `0x48400000` and points the display there with `sceDisplaySetFrameBuf`. That route needs a display change at the moment of a stop. When the main CPU has stopped, only a display register write could make that change (see the fallbacks below). **Not done; it needs the owner's OK.**

## What the sources say

1. **The ME's physical memory map** (PSPTEK, uOFW's hardware document) lists `0x00000000` as the ME's own 2 MB memory (ME only), `0x08000000` as main RAM (shared with the main CPU), `0x1C000000` / `0x1FE00000` as I/O, and `0x1FC00000` as 2 MB of shared RAM holding the exception vectors. VRAM at `0x04000000` appears only in the main CPU's map, not in the ME's. The segments are the usual Allegrex ones: `0x0` user cached, `0x4` user uncached, `0x8` kernel cached, `0xA` kernel uncached. [S: https://uofw.github.io/upspd/docs/hardware/PSPTEK.htm]
2. **The ME's `0x04000000` window** (mcidclan, "psp-media-engine-reload", memory map) has these parts:
   - `0x04000000-0x0401FFFF`: the VME's 24-bit ping-pong buffers and their mirrors.
   - `0x04020000-0x04031FFF`: the top buffers.
   - `0x040F8000`: the VME's reconfigurable datapath.
   - `0x040FF000` (registers listed as `0x440FF000+`): the primary DMAC.
   - `0x04100000-0x04200000` (registers `0x44100000+`): the VLD unit.

   The ping-pong window is "activated by bit 5 of `0xBC100050`" on the ME side. On our PSP the ME's `0xBC100050` reads 7 (bits 0-2) with today's writes [C: gl16ep2 run, me_edram_probe_notes.md], so bit 5 is off. What answered `0x10` at `0x04000780` is that window in its off state, or a mirror of a register there. It is not VRAM. [S + C] [S: https://github.com/mcidclan/psp-media-engine-reload README, read through raw.githubusercontent.com]
3. **The buses** (Copetti, "PlayStation Portable architecture"):
   - The system bus (128 bits) joins the main CPU, its scratchpad and the GE.
   - The Media Engine bus (128 bits) joins the ME group.
   - The peripheral bus is 32 bits.
   - All three meet at the DDR controller (main RAM).
   - The GE's eDRAM (VRAM) hangs off the GE, which joins the system bus through its own bus matrix.

   The article describes no path from the ME bus to the GE's eDRAM. [S: https://classic.copetti.org/writings/consoles/playstation-portable/]
4. **How homebrew gets ME output on screen** (mcidclan's samples, 2025-26, all read in full or in their main files). None of them has the ME core store into VRAM:
   - "me-sharing-drawing": the frame buffer sits in main RAM (`0x48400000`, main RAM through the uncached alias). Both CPUs draw into it, and the main CPU points the display at it with `sceDisplaySetFrameBuf`. A commented-out variant would set it up with the display / LCDC registers directly (`0xBC800100` address, `0xBC800104` pixel format, `0xBC800108` width, `0xBC80010C` stride). [S: https://raw.githubusercontent.com/mcidclan/me-sharing-drawing/main/main.cpp]
   - "me-dmacplus-transfer": the ME draws into its own eDRAM (`0xA0000000`), and DMACplus moves the result to `GE_EDRAM_BASE` = physical `0x04000000` (VRAM). DMACplus is the main system's DMA engine, programmed through its registers. [S: https://raw.githubusercontent.com/mcidclan/me-dmacplus-transfer/main/main.cpp]
   - "me-vme-hardware-csc": the ME fills its eDRAM. The colour-space-conversion unit, started from the main CPU through `0xBC800120`-`0xBC800160`, writes RGB into VRAM. [S: https://raw.githubusercontent.com/mcidclan/me-vme-hardware-csc/main/main.cpp]
   - "me-feed-graphics-engine": the ME writes a GE list in uncached main RAM, and the main CPU calls it (`sceGuCallList`). [S: https://raw.githubusercontent.com/mcidclan/me-feed-graphics-engine/main/main.cpp]

   The reload README also lists "DMACplusLCDC: rendering between Media Engine to a direct framebuffer attached to the LCD". [S]
5. **The 0xBCC00000 block** (reload README) is "hardware that is able to process over the local eDRAM and main VRAM". It is a media unit's DMA, not a CPU path. [S]
6. PPSSPP's Media Engine page and the PSP Developer Wiki's Tachyon page say nothing about the ME's address map. [S: https://www.ppsspp.org/docs/development/ppsspp-internals/media-engine, https://playstationdev.wiki/pspdevwiki/index.php/Tachyon] A wololo article (2026-06-16) covers the new ME libraries, with no addresses. [S]

No code was taken from any of these projects. They are sources of facts only; their licences (MIT, per the custom-core README) were not needed.

## What our own ME code already does [C, psp/xme_me.c, psp/xl_psp.c, psp/me/hle_me_mgs2.c, me_edram_probe_notes.md]

- **Code** runs at the kseg0 alias of the EBOOT's addresses (`0x80000000 | 0x08xxxxxx`). `$gp`'s top bit routes calls through pointers there (ME_CALLP).
- **Main RAM** is reached through the user segments at the link addresses:
  - cached data at `0x08xxxxxx`: the picture code, the font, `.rodata`;
  - every shared word at `0x48xxxxxx` (`| 0x40000000`, uncached): the control block, the loop's shared words, the witness block. It saw all 7,066 ticks in gl46's run.
- **The eDRAM** (physical 0 on the ME, 4 MB on this PSP-3000) is reached through the kernel segments only:
  - `0x80000000` cached: the picture arena (`MQ_EDRAM`);
  - `0xA0000000` uncached: gl16ep2's tests.

  A cached read of the eDRAM through the user segment (`0x00000100`) stopped the ME with a **bus error** (Cause 0x801c, ExcCode 7). That was a clean exception: our handler recorded it, the ME was started again cold, and the run went on [C: gl16ep2 run].
- **The boot memory** (shared RAM, physical `0x1FC00000`) is reached at `0xBFC00000` (kseg1).
- **Physical `0x04000000` through kseg1** (`0xA4000780`) read `00000010 00000010` with no fault [C: gl46 run].

So on the ME, the segment decides more than caching. The kernel segments reach the ME-only memory, and the user segments refuse at least part of it. Main RAM answers through both kinds. The address formation is always segment base | physical address.

## gl47's probe list and its order (psp/wit_core.h `wit_views_me`)

| # | view | segment | why in this place |
|---|---|---|---|
| 0 | `0xA4000000` | kseg1, uncached | gl46's. It answered on this PSP with no fault [C]. It is re-read so the log has all 4 words. |
| 1 | `0x84000000` | kseg0, cached | The same physical address as 0, the segment our eDRAM and code use. It goes to the same device that answered, as a 64-byte line fill [I]. The line is dropped before and after each read. |
| 2 | `0x44000000` | user, uncached | The main CPU's VRAM address. The ME's uncached main RAM works this way. It could raise the same bus error as the eDRAM's user segment [C gl16ep2], so it comes after the kernel views. |
| 3 | `0x04000000` | user, cached | As 2, through the cache (line dropped before and after). |

At every view the ME first reads only probe 0: 4 words at VRAM offset `0x780`. That offset lies inside the ME's documented ping-pong range `0x04000000-0x0401FFFF`, so the first read of a view never touches an undocumented address. Probes 1-3 (offsets `0x3F780`, `0x88780`, `0xC7780`, outside that range on the ME) are read only through a view whose probe 0 read the main CPU's pattern. At that point it is VRAM, so those offsets are VRAM too. The ME writes nothing anywhere in VRAM unless all 4 probes read the pattern. A view is used only if its answers and the "OK" glyph then read back right on the main CPU. After any write through a cached view, the ME's whole D-cache is written back and invalidated (hle_me_dwbinv_all), as its loop already does.

**Left out, and why:**

- **The VRAM mirrors above `0x04200000`** (`0x04200000`, `0x04400000`, `0x04600000` on the main CPU). They lie beyond the ME's documented window, which ends with the VLD unit at `0x04200000`. No source says anything about them on the ME. The mirrors are the GE's own address decode, so the ME's bus would not route them to the GE either [I]. A read there is the one probe that could meet an address nothing decodes. We cannot rule out a bus that never answers, so it stays out.
- **`0x40000000 + offset`** (KU1 of physical 0). That is the ME's eDRAM, not VRAM, and its user segment gave a bus error on this PSP [C gl16ep2]. We read the lead's "`0x40000000+`" as the uncached user alias family. That family is view 2, `0x44000000` (= `0x40000000 | 0x04000000`).
- **kseg2 / kseg3** (`0xC4000000`, `0xE4000000`). The ME has no TLB and none of our code or sources uses them. They would be a guess with no basis.

## Guards (a read that faults or hangs)

- **The whole self-test runs before the ME reports itself started** (state 1), inside hle_me_start's 100-ms heartbeat wait. That guard is gl46's.
- **If a read faults:**
  - The ME's handler (hle_me_fault) records Cause / EPC / BadVAddr and halts.
  - The main CPU sees "heartbeat DEAD" and holds the ME in reset.
  - **New in gl47:** the main CPU reads the exception record and the view the ME was reading (`WitSh.st_at`). It logs both, leaves that view out, and starts the ME again (`MGS2_WIT_RETRY=1`, at most 4 starts). The start is hle_me_start's own, the same steps as the run's first start. Starting the ME again after this kind of bus error worked on this PSP in gl16ep2 [C].
- **If the ME gives no answer with no exception recorded** (a hang on a read), it is **not** started again. The picture loop falls back to the main CPU, as in gl46, and the log names the view.
- **A bus hang of the whole machine:** we do not expect one from these four views [I].
  - Views 0 and 1 are the address that already answered.
  - Views 2 and 3 are the same physical address through the user segment. There the ME's own bus interface either passes the read or refuses it with a bus error, as it did for the eDRAM.

## If no view works: fallbacks

The gl47 build itself: with no view, the ME keeps watching and records a stop in the shared block and the black box's W field (`F`, or `S` once it finds a stop). It never paints. Everything else is gl46's.

1. **A frame buffer in main RAM, shown at a stop. Possible, not done: needs a register write and the owner's OK.**
   - The display can scan main RAM [S: me-sharing-drawing].
   - At a stop the ME could paint a full "MAIN CPU STOPPED" screen into a main-RAM buffer. Room for it: 512 x 272 x 2 bytes = 272 KB at 16 bits; the game's memory is dead by then, so the ME's picture region or arena in main RAM could hold it.
   - But the display must then be switched to that buffer, and the main CPU has stopped. The ME would have to write the display controller's frame-buffer registers itself: `0xBC800100` address, plus `0xBC800104` / `108` / `10C` format, width and stride, as named in mcidclan's commented code [S].
   - Nobody has shown the ME writing those registers, and it is a new display register write. Under the hard lines it is **documented only**.
   - To be safe it would need the same kind of self-test (write the current values back unchanged) and the owner's card.
2. **Show every frame from main RAM. Not possible here.**
   - The GE draws into VRAM, so each shown frame would need a GE copy to main RAM (480 x 272 x 4 = 510 KB a frame, about 13 MB/s of GE bandwidth at 25 fps).
   - It would also need one or two 272-557 KB buffers. The heap's worst headroom is 106 KB (gl46, gate 32 KB).
   - Ruled out on memory alone.
3. **DMACplus from the ME's eDRAM into VRAM** [S: me-dmacplus-transfer]. The ME would paint into its eDRAM, and DMACplus would copy it into VRAM.
   - That means writes to DMACplus registers (main-system DMA, also used by the display), from the ME or from a stopped main CPU.
   - New register writes: **documented only.**
4. **The GE draws the ME's band.** The ME can write a GE list in main RAM [S: me-feed-graphics-engine], but only the main CPU starts lists. At a stop nothing would start it, so it does not help.
5. **The colour-space unit** (`0xBC800140`+) writes VRAM, but it is started by register writes [S]. **Documented only.**
6. **Cheap and safe, already there.** The ME's finding lives in main RAM (the witness block) and in the black box's last record (W field `S` and the seconds). The black box file reaches the stick only if the main CPU writes it, so after a full stop the screen stays the only witness. Today there is no safe way to paint it if no view works.

**Recommendation if gl47's run shows no view:** stop the VRAM search. Ask the owner whether to try option 1, with its own self-test (the ME reads `0xBC800100` and writes back the same value first, then a real switch only at a stop). The card must say plainly that it is an untried ME write to the display controller.
