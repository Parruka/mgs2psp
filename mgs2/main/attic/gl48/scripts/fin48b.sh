#!/bin/sh
# fin48b.sh (gl48: fin47.sh's heap-gate pair on pk48): fh1 digests in every frame from 24,000 (the package's turns and pokes);
# fh0 = fh1 with nothing native and B / V44 / the cuts off, the same pokes: REF = the twin's h048 arm.
R=/home/claude/main/build_gl48; cd $R || exit 1; K=$R/pk48
del() { [ -d "/home/claude/main/build_gl48/ms/em_$1/.ppsspp" ] && case $1 in
  fh1) rm -rf "/home/claude/main/build_gl48/ms/em_fh1" ;; fh0) rm -rf "/home/claude/main/build_gl48/ms/em_fh0" ;; esac; }
PKG=$K sh em48.sh fh1 $R/cfg_emu/mgs2_gl48_h1.cfg > $R/em_fh1.out 2>&1; del fh1
REF=$R/tw/x86/hashref_h048.txt PKG=$K sh em48.sh fh0 $R/cfg_emu/mgs2_gl48_h0.cfg > $R/em_fh0.out 2>&1; del fh0
ls $R/ms; echo "fin48b.sh: done $(date -u +%H:%M:%S)"
