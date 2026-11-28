#!/bin/sh
# gl48: gl47's script with build_gl48 (m: links to /home/claude/t48: gl47 + psp/xl_psp.c and boot/xlive_chk.c MGS2_GL_STEPHOOK)
# ns46.sh <command...> (gl47: ns46.sh with build_gl48): runs the command in a private mount namespace in which /home/claude/main/build_gl45/m shows
# /home/claude/main/build_gl48/m (a bind mount seen by this command only; nothing outside changes).  Why: GCC's profile matching
# hashes the source paths, so gl45's profiles (build_gl45/gcda) apply to the same code only when it is compiled from the same path
# strings (u0 test: another folder gave 19 objects different from build_gl45/u).  build_gl48/m/build_mg's links name build_gl45/m/*
# (gl45's own strings), which inside the namespace are gl46's tree.
exec unshare -m --propagation private sh -c 'mount --bind /home/claude/main/build_gl48/m /home/claude/main/build_gl45/m && cd /home/claude/main/build_gl45/m && exec "$@"' ns48 "$@"
