#!/bin/sh
# fin48a.sh (gl48: fin47.sh's first two emulator runs on pk48): f2 the package as delivered; f3 + the XP check in every plan.
# One emulator run at a time; each game folder deleted after its run (literal paths); logs stay in emu_<tag>.
R=/home/claude/main/build_gl48; cd $R || exit 1; K=$R/pk48
del() { [ -d "/home/claude/main/build_gl48/ms/em_$1/.ppsspp" ] && case $1 in
  f2) rm -rf "/home/claude/main/build_gl48/ms/em_f2" ;; f3) rm -rf "/home/claude/main/build_gl48/ms/em_f3" ;; esac; }
PKG=$K sh em48.sh f2 > $R/em_f2.out 2>&1; del f2
PKG=$K sh em48.sh f3 $R/cfg_emu/mgs2_gl48_xpchk.cfg > $R/em_f3.out 2>&1; del f3
ls $R/ms; echo "fin48a.sh: done $(date -u +%H:%M:%S)"
