#!/bin/sh
# shots52.sh (gl52): the emulator's pictures at people-heavy frames: s52 = the gl52 package (pk52) with cfg_emu/mgs2_gl52_shot.cfg, s51 =
# gl51's package (build_gl51/pk51, read only) with cfg_emu/mgs2_gl51_shot.cfg: each its own cfg with MGS2_GL_SHOT extended by 30852 30878
# (t68 H N52), 31152 (t71 DHR N52), 31352 (t73 DHR N52+M51), 31652 (t76 F N52+M51); the live pictures 31812-31987 and the shots 31850 /
# 31950 as the package's.  Compared by image data only (tools/bmpdiff52.py); the pictures stay in the container.  Game folders deleted.
R=/home/claude/main/build_gl52; cd $R || exit 1
del() { [ -d "/home/claude/main/build_gl52/ms/em_$1/.ppsspp" ] && case $1 in
  s52) rm -rf "/home/claude/main/build_gl52/ms/em_s52" ;; s51) rm -rf "/home/claude/main/build_gl52/ms/em_s51" ;; esac; }
( PKG=$R/pk52 sh em52.sh s52 $R/cfg_emu/mgs2_gl52_shot.cfg > $R/em_s52.out 2>&1; del s52 ) &
( PKG=/home/claude/main/build_gl51/pk51 sh em52.sh s51 $R/cfg_emu/mgs2_gl51_shot.cfg > $R/em_s51.out 2>&1; del s51 ) &
wait; python3 -I tools/bmpdiff52.py $R/emu_s51/pic $R/emu_s52/pic; echo "shots52.sh: done $(date -u +%H:%M:%S)"
