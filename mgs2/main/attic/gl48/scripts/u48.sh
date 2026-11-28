#!/bin/sh
# gl48: gl47's script with build_gl48 (m: links to /home/claude/t48: gl47 + psp/xl_psp.c and boot/xlive_chk.c MGS2_GL_STEPHOOK) u48: XLD = the --wrap of xl_psp_vblank, xl_psp_frame, xl_psp_gl_end (the u link needs them: psp/xl_psp.c names __real_*).
# u48.sh (gl47): the PGO=use compile of t47 (gl45's gcda) through ns48.sh (gl45's source path strings), into build_gl48/u
R=/home/claude/main/build_gl48; [ -e $R/u ] && { echo "u48.sh: $R/u exists"; exit 1; }
nice -n 19 $R/ns48.sh env PSPD=$R/u XLD="-Wl,--wrap=xl_psp_vblank -Wl,--wrap=xl_psp_frame -Wl,--wrap=xl_psp_gl_end" PGO=use GCDA=/home/claude/main/build_gl45/gcda sh scripts/psp.sh > $R/u.out 2>&1; r=$?; echo "u rc $r $(date -u +%H:%M:%S)"
