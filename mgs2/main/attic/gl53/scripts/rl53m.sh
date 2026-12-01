#!/bin/sh
# rl53m.sh [folder, default p53] (gl53; attic/gl53/state.md: gl52 rl52m.sh with build_gl53, m54 -> t54, u53, ord53, title gl53). rl52m.sh [folder, default p51] (gl51 M51 build; attic/gl51/state.md 8): build_gl50/rl50.sh in build_gl51 with gl51's objects U (default
# build_gl51/u51, mku51.sh: u50n with gelive, gsup2, texcache, xlate, xme, xl_psp and main_psp from t52 under gl50's profile), gl50's
# order (build_gl50/ord_c/s2, as gl50's delivery), padld build_gl50/padld, title gl51.  No compile: psp.sh's RELINK branch (its gates run)
# from build_gl51/m52 (links to t52).  Pads as rl50.sh (ME_PAD, XL_PAD, RO_PAD, END_PAD, ME_PRE).
R=/home/claude/main/build_gl53; G=/home/claude/main/build_gl50; D=${1:-p53}
[ -e $R/$D ] && { echo "rl53m.sh: $R/$D exists: look at it first"; exit 1; }
P=$G/padld; X="-Wl,--wrap=xl_psp_vblank -Wl,--wrap=xl_psp_frame -Wl,--wrap=xl_psp_gl_end -Wl,--defsym,ME_PAD=${ME_PAD:-0x15c0} -Wl,--defsym,XL_PAD=${XL_PAD:-0x210} -Wl,-T,$P/ro_pad2.ld -Wl,--defsym,RO_PAD=${RO_PAD:-0x1c40}"
W="-Wl,--wrap=sceKernelCreateThread,--wrap=sceKernelDelayThread,--wrap=sceKernelWaitSema,--wrap=sceKernelSleepThread,--wrap=sceKernelSleepThreadCB"
W="$W -Wl,--wrap=__udivdi3,--wrap=__umoddi3,--wrap=host_vb_end,--wrap=rt_half_skip,--wrap=fx_thin_scan,--wrap=wit_report,--wrap=wit_end"
W="$W -Wl,--wrap=bb_start,--wrap=sceCtrlReadBufferPositive,--wrap=mgs2_exc_screen"
X="$X $W"
[ -n "$END_PAD" ] && X="$X -Wl,-T,$P/end_pad.ld -Wl,--defsym,END_PAD=$END_PAD"
MS=$P/me_sec_pad2.ld; [ -n "$ME_PRE" ] && { MS=$P/me_sec_pad3.ld; X="$X -Wl,--defsym,ME_PRE=$ME_PRE"; }
echo "rl53m.sh: $D MESEC=$MS XLD=$X"
cd $R/m54 && nice -n 19 env MESEC=$MS XLD="$X" RELINK=${U:-$R/u53} PGO=use GCDA=$G/gcda ORDER=${ORD:-$R/ord53} PSPD=$R/$D TITLE="${TITLE:-MGS2 harness gl53}" sh scripts/psp.sh > $R/$D.out 2>&1
r=$?; echo "psp.sh rc $r"; cp ${U:-$R/u53}/gen_compiled.md5 $R/$D/ 2>/dev/null; tail -14 $R/$D.out | cut -c1-240
grep -i 'mesec\|FAIL\|warn\|xme_rest_chk\|gate\|names more\|me_call' $R/$D.out | head; exit $r
