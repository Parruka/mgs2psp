#!/bin/sh
# fin49d.sh <a | b | ab> (gl49: build_gl48/fin48d.sh with build_gl49 and pk49): emulator runs, each its own game folder (deleted after its
# run, literal paths); a: f2 (the package as delivered) and fh1 (digests in every frame from 24,000); b: f3 (+ the XP check) and fh0
# (nothing native, B / V44 / the cuts off; REF = the twin's h049 arm); ab: all four at once.
R=/home/claude/main/build_gl49; cd $R || exit 1; K=$R/pk49
del() { [ -d "/home/claude/main/build_gl49/ms/em_$1/.ppsspp" ] && case $1 in
  f2) rm -rf "/home/claude/main/build_gl49/ms/em_f2" ;; f3) rm -rf "/home/claude/main/build_gl49/ms/em_f3" ;;
  fh1) rm -rf "/home/claude/main/build_gl49/ms/em_fh1" ;; fh0) rm -rf "/home/claude/main/build_gl49/ms/em_fh0" ;; esac; }
ra() { ( PKG=$K sh em49.sh f2 > $R/em_f2.out 2>&1; del f2 ) & ( PKG=$K sh em49.sh fh1 $R/cfg_emu/mgs2_gl49_h1.cfg > $R/em_fh1.out 2>&1; del fh1 ) & }
rb() { ( PKG=$K sh em49.sh f3 $R/cfg_emu/mgs2_gl49_xpchk.cfg > $R/em_f3.out 2>&1; del f3 ) &
       ( REF=$R/tw/x86/hashref_h049.txt PKG=$K sh em49.sh fh0 $R/cfg_emu/mgs2_gl49_h0.cfg > $R/em_fh0.out 2>&1; del fh0 ) & }
case $1 in a) ra ;; b) rb ;; ab) ra; rb ;; *) echo "fin49d.sh a|b|ab"; exit 1 ;; esac
wait; ls $R/ms; echo "fin49d.sh $1: done $(date -u +%H:%M:%S)"
