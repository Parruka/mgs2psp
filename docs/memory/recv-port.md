---
name: recv-port
description: RE Code Veronica PSP port: PC folder, repo, disc found (Dreamcast, not PS2), open disc question
metadata:
  type: project
---
- Started 2026-12-01 (thread "Port Resident Evil Code Veronica to PSP", cmsg_01Tzc8YgQrnPXLpp31PGjWVPY51V7erXQQHCQ23dgP8Bw5). Same method as MGS2 ([[mgs2-rules]], skill psp-recomp-port-method).
- PC folder: C:\Users\Airo\Desktop\mg2 port\RECVPSP (game in RECVPSP\ORIGINALGAME). Repo: Parruka/RECVPSP (private, our work only, README map).
- DISC FOUND 2026-12-01 01:55 UTC: ORIGINALGAME holds the DREAMCAST GD-ROM (USA, T1204N, V1.000 2000-02-23, 2 discs, redump .cue/.bin, 3 tracks each), NOT PS2 SLUS-20184. Asked Ffm on a card which to use (recommended PS2: recvx-decomp + MIPS reuse). Supersedes the 2026-11-28 note in [[port-candidates]] that the owned disc is SLUS-20184 until Ffm answers.
- DECIDED (Ffm card 2026-12-01 01:55 UTC): PS2 CVX SLUS-20184 is the port's disc. Waiting for Ffm to put the PS2 ISO in ORIGINALGAME. DC disc kept as reference only; its 1ST_READ.BIN md5 5cfe3316... = recv-dc-decomp target [C].
- [C] PS2 CVX code keeps Dreamcast library interfaces (Ninja nj*, Shinobi sg_*, Na* wrappers) reimplemented in ps2_Na*.c / ps2_sg_*.c / ps2_Vu1*.c in recvx-decomp (4,529 functions, 95.4% matched): the renderer seam = replace that layer with GE code, never emulate GS/VU state per draw (MGS2 gl52 lesson).
- Work: project folder /mnt/project-files/recv/ (NOTES.md, roadmap.md, carryover_from_mgs2.md, tools/); PC RECVPSP\{ORIGINALGAME,Builds,LOGS,SHOTS,Sources,notes,tools}. psprun.py accepts only MGS2T_ names: add RECVT_ only after MGS2's last run.
- 2026-12-01 02:0x: setup PR Parruka/RECVPSP#1 (branch claude/project-thread-vhchis) open; auto mode blocked the merge (no standing merge OK for RECVPSP yet, asked Ffm). Ffm emptied ORIGINALGAME 01:56 and is ripping the PS2 disc. Empty leftovers PC Sources\DC_disc1/2 (no delete permission).
- PS2 ISO VERIFIED 2026-12-01 02:0x: ORIGINALGAME\Resident Evil - Code - Veronica X (USA).iso (md5 0f78c6d2...), NTSC, ELF slus_201.84 sha1 f6c26ed6... = recvx-decomp target exactly. Extracted files moved to PC Sources\PS2_SLUS-20184\. Next: stage 0 reference (recv/roadmap.md).
- GITHUB STANDING (Ffm 2026-12-01 02:06 'you can merge and manage the github as you like'): push, open and merge PRs on Parruka/RECVPSP freely, no per-PR OK; still our work only, never game data or decompile code.
- RECOMP CHECK 2026-12-01 02:1x (recv/recomp_check_2026-12-01.md, PR #2 merged): SLUS_201.84 keeps .symtab + debug info; all 5,450 functions (2.08 MB code) translate with the MGS2 recompiler, 0 failures, C type-checks. Fixed: MWCC 128-bit move paddub rd,rs,$0 (17,355x) -> plain copy (recv/recomp/, marked RECV). Left: CVX build script (no overlays, symbols), crt0 seed 0x100008, VU0 micro (26 vcallms: bhObj005, njCnkCvVnPs2), MMI/FPU op proof, 128-bit width proof (18,477 lq/sq). RISK: static image ends 0x1e2cd00 (~30 MB) -> PSP memory tight. Game ELF copy only in the thread scratchpad.
