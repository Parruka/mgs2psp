#!/bin/sh
# rl51.sh (gl51, attic/gl51/state.md 3): rl50.sh in build_gl51: gl50's objects (build_gl50/u50n, its profile build_gl50/gcda, read only) relinked
# in gl49's order (build_gl46/ord/s2q = rl49.sh ORD), padld = build_gl50/padld, title gl51 (PARAM.SFO; main_psp.o keeps gl50's string).
# rl50.sh [folder, default psp] (gl50: build_gl49/rl49.sh with build_gl50: the objects of U (default build_gl50/u50n, mku50.sh), gl50's own
# profile (build_gl50/gcda) and order ORD (default build_gl50/ord/s2, rt50b.sh), gl48's three xl_psp wraps and gl49's fpg49.o wraps, padld
# gl45's (build_gl50/padld = build_gl49/padld), the title gl50; no namespace trick: gl50's profile was trained from build_gl50/m's paths.)
# No compile: psp.sh's RELINK branch (its gates run).  Pads as rl49.sh (ME_PAD, XL_PAD, RO_PAD, END_PAD, ME_PRE).
R=/home/claude/main/build_gl51; G=/home/claude/main/build_gl50; D=${1:-psp}
[ -e $R/$D ] && { echo "rl50.sh: $R/$D exists: look at it first"; exit 1; }
P=$G/padld; X="-Wl,--wrap=xl_psp_vblank -Wl,--wrap=xl_psp_frame -Wl,--wrap=xl_psp_gl_end -Wl,--defsym,ME_PAD=${ME_PAD:-0x15c0} -Wl,--defsym,XL_PAD=${XL_PAD:-0x210} -Wl,-T,$P/ro_pad2.ld -Wl,--defsym,RO_PAD=${RO_PAD:-0x1c40}"
W="-Wl,--wrap=sceKernelCreateThread,--wrap=sceKernelDelayThread,--wrap=sceKernelWaitSema,--wrap=sceKernelSleepThread,--wrap=sceKernelSleepThreadCB"
W="$W -Wl,--wrap=__udivdi3,--wrap=__umoddi3,--wrap=host_vb_end,--wrap=rt_half_skip,--wrap=fx_thin_scan,--wrap=wit_report,--wrap=wit_end"
W="$W -Wl,--wrap=bb_start,--wrap=sceCtrlReadBufferPositive,--wrap=mgs2_exc_screen"
X="$X $W"
[ -n "$END_PAD" ] && X="$X -Wl,-T,$P/end_pad.ld -Wl,--defsym,END_PAD=$END_PAD"
MS=$P/me_sec_pad2.ld; [ -n "$ME_PRE" ] && { MS=$P/me_sec_pad3.ld; X="$X -Wl,--defsym,ME_PRE=$ME_PRE"; }
echo "rl50.sh: $D MESEC=$MS XLD=$X"
cd $R/m && nice -n 19 env MESEC=$MS XLD="$X" RELINK=${U:-$G/u50n} PGO=use GCDA=$G/gcda ORDER=${ORD:-/home/claude/main/build_gl46/ord/s2q} PSPD=$R/$D TITLE="${TITLE:-MGS2 harness gl51}" sh scripts/psp.sh > $R/$D.out 2>&1
r=$?; echo "psp.sh rc $r"; cp ${U:-$G/u50n}/gen_compiled.md5 $R/$D/ 2>/dev/null; tail -14 $R/$D.out | cut -c1-240
grep -i 'mesec\|FAIL\|warn\|xme_rest_chk\|gate\|names more\|me_call' $R/$D.out | head; exit $r
