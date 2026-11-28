#!/bin/sh
# gl48: gl47's script with build_gl48 and the --wrap of xl_psp_vblank, xl_psp_frame, xl_psp_gl_end (psp/xl_psp.c: MGS2_GL_STEPHOOK); (m: links to /home/claude/t48: gl47 + psp/xl_psp.c and boot/xlive_chk.c MGS2_GL_STEPHOOK)
# rl48.sh [folder, default psp] (gl46: build_gl45/rl45.sh with build_gl48, run through ns48.sh (gl45's source path strings), the use build
# build_gl48/u (U= another), gl45's final code order build_gl45/ord/s2p (ORD= another), padld copied from gl45, the title "MGS2 harness gl48").
# No compile: psp.sh's RELINK branch (its gates run).  Pads as rl45.sh (ME_PAD, XL_PAD, RO_PAD, END_PAD, ME_PRE).
R=/home/claude/main/build_gl48; D=${1:-psp}
[ -e $R/$D ] && { echo "rl48.sh: $R/$D exists: look at it first"; exit 1; }
P=$R/padld; X="-Wl,--wrap=xl_psp_vblank -Wl,--wrap=xl_psp_frame -Wl,--wrap=xl_psp_gl_end -Wl,--defsym,ME_PAD=${ME_PAD:-0x15c0} -Wl,--defsym,XL_PAD=${XL_PAD:-0x210} -Wl,-T,$P/ro_pad2.ld -Wl,--defsym,RO_PAD=${RO_PAD:-0x1c40}"
[ -n "$END_PAD" ] && X="$X -Wl,-T,$P/end_pad.ld -Wl,--defsym,END_PAD=$END_PAD"
MS=$P/me_sec_pad2.ld; [ -n "$ME_PRE" ] && { MS=$P/me_sec_pad3.ld; X="$X -Wl,--defsym,ME_PRE=$ME_PRE"; }
echo "rl48.sh: $D MESEC=$MS XLD=$X"
nice -n 19 $R/ns48.sh env MESEC=$MS XLD="$X" RELINK=${U:-$R/u} PGO=use GCDA=/home/claude/main/build_gl45/gcda ORDER=${ORD:-/home/claude/main/build_gl45/ord/s2p} PSPD=$R/$D TITLE="MGS2 harness gl48" sh scripts/psp.sh > $R/$D.out 2>&1
r=$?; echo "psp.sh rc $r"; cp ${U:-$R/u}/gen_compiled.md5 $R/$D/; tail -14 $R/$D.out | cut -c1-240
grep -i 'mesec\|FAIL\|warn\|xme_rest_chk\|gate\|names more\|me_call' $R/$D.out | head; exit $r
