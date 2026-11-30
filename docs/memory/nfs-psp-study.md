---
name: nfs-psp-study
description: 2026-11-30 study of the NFSU2 PSP port (OpenUG2-PSP), nfs-mw, rust-psp, pspsdk: not recompiles; FPU-exception/div0-trap freeze lead for MGS2; ranked levers
metadata:
  type: project
  modified: 2026-11-30T01:35:04.894Z
---
- Report /mnt/project-files/mgs2/nfs_psp_study.md (thread "Study the NFS PSP recompile ports", Ffm 2026-11-30 01:23 UTC). Reading only.
- OpenUG2-PSP (jussimir-labs) = native C NFSU2 rewrite + PC data generator (US discs only), not a recompile; ~96% of frames at 30 in tested stretches, not stable. ME only for MP3. nfs-mw (47PADO47) = PC-only Rust rewrite of Most Wanted, NO PSP code. rust-psp: ME executor in kernel mode, nothing beyond ours.
- FREEZE LEAD for [[mgs2-switch-offs]]: their notes say an FPU exception (threads start with FCR31 enables on) or GCC's `break 7` div0 trap stops a real PSP and it switches off with no panel. Ours: helper threads run FCR31 0xe00 (enables on), runtime C lacks -mno-check-zero-division, catcher 3b self-test covers cause 4 only. Proposed: enables off in every thread (wrap sceKernelCreateThread), the flag, catcher test for causes 9/15. Lead [I], not a finding.
- Speed levers ranked: LTO+PGO on our C (theirs -6.9%), repeated-draw GE list cache (their 14 ms -> 1 call; = H1/BullyPSP lead), distance-based half-rate decisions, effects on shown pictures only, adaptive detail from GE/ME wait, kernel-call/libm audit (their stall-addr call 8 us each).
