#!/bin/sh
# rl49.sh [folder, default psp] (gl49: build_gl48/rl48.sh with build_gl49, the objects of U (default build_gl49/u49: gl48's u objects with
# gl49's changes, mku49.sh), gl48's three xl_psp wraps and, with W49=1 (the default), gl49's wraps of psp/fpg49.c (attic/gl49/state.md);
# W49=0 is gl48's link line (the control).  Order ORD (default build_gl46/ord/s2q, gl47's and gl48's), padld gl45's, the title gl49.)
# No compile: psp.sh's RELINK branch (its gates run).  Pads as rl48.sh (ME_PAD, XL_PAD, RO_PAD, END_PAD, ME_PRE).
R=/home/claude/main/build_gl49; D=${1:-psp}
[ -e $R/$D ] && { echo "rl49.sh: $R/$D exists: look at it first"; exit 1; }
P=$R/padld; X="-Wl,--wrap=xl_psp_vblank -Wl,--wrap=xl_psp_frame -Wl,--wrap=xl_psp_gl_end -Wl,--defsym,ME_PAD=${ME_PAD:-0x15c0} -Wl,--defsym,XL_PAD=${XL_PAD:-0x210} -Wl,-T,$P/ro_pad2.ld -Wl,--defsym,RO_PAD=${RO_PAD:-0x1c40}"
W="-Wl,--wrap=sceKernelCreateThread,--wrap=sceKernelDelayThread,--wrap=sceKernelWaitSema,--wrap=sceKernelSleepThread,--wrap=sceKernelSleepThreadCB"
W="$W -Wl,--wrap=__udivdi3,--wrap=__umoddi3,--wrap=host_vb_end,--wrap=rt_half_skip,--wrap=fx_thin_scan,--wrap=wit_report,--wrap=wit_end"
W="$W -Wl,--wrap=bb_start,--wrap=sceCtrlReadBufferPositive,--wrap=mgs2_exc_screen"
[ "${W49:-1}" = 1 ] && X="$X $W"
[ -n "$END_PAD" ] && X="$X -Wl,-T,$P/end_pad.ld -Wl,--defsym,END_PAD=$END_PAD"
MS=$P/me_sec_pad2.ld; [ -n "$ME_PRE" ] && { MS=$P/me_sec_pad3.ld; X="$X -Wl,--defsym,ME_PRE=$ME_PRE"; }
echo "rl49.sh: $D MESEC=$MS XLD=$X"
nice -n 19 $R/ns49.sh env MESEC=$MS XLD="$X" RELINK=${U:-$R/u49} PGO=use GCDA=/home/claude/main/build_gl45/gcda ORDER=${ORD:-/home/claude/main/build_gl46/ord/s2q} PSPD=$R/$D TITLE="${TITLE:-MGS2 harness gl49}" sh scripts/psp.sh > $R/$D.out 2>&1
r=$?; echo "psp.sh rc $r"; cp ${U:-$R/u49}/gen_compiled.md5 $R/$D/ 2>/dev/null; tail -14 $R/$D.out | cut -c1-240
grep -i 'mesec\|FAIL\|warn\|xme_rest_chk\|gate\|names more\|me_call' $R/$D.out | head; exit $r
