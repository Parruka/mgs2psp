#!/bin/sh
# fin51d.sh <a | b | e | ab | abe> (gl51: build_gl50/fin50d.sh with build_gl51, pk51, em51.sh, the twin arm h051 (tw55)): emulator runs,
# each its own game folder (deleted after its run, literal paths); a: f2 (the package as delivered) and fh1 (digests in every frame from
# 24,000); b: f3 (+ the XP check) and fh0 (nothing native, every word a01ff9ff; REF = the twin's h051 arm); e: fe (MGS2_GE2_EARLY=1).
R=/home/claude/main/build_gl51; cd $R || exit 1; K=$R/pk51
del() { [ -d "/home/claude/main/build_gl51/ms/em_$1/.ppsspp" ] && case $1 in
  f2) rm -rf "/home/claude/main/build_gl51/ms/em_f2" ;; f3) rm -rf "/home/claude/main/build_gl51/ms/em_f3" ;;
  fh1) rm -rf "/home/claude/main/build_gl51/ms/em_fh1" ;; fh0) rm -rf "/home/claude/main/build_gl51/ms/em_fh0" ;;
  fe) rm -rf "/home/claude/main/build_gl51/ms/em_fe" ;; esac; }
ra() { ( PKG=$K sh em51.sh f2 > $R/em_f2.out 2>&1; del f2 ) & ( PKG=$K sh em51.sh fh1 $R/cfg_emu/mgs2_gl51_h1.cfg > $R/em_fh1.out 2>&1; del fh1 ) & }
rb() { ( PKG=$K sh em51.sh f3 $R/cfg_emu/mgs2_gl51_xpchk.cfg > $R/em_f3.out 2>&1; del f3 ) &
       ( REF=$R/tw55/x86/hashref_h051.txt PKG=$K sh em51.sh fh0 $R/cfg_emu/mgs2_gl51_h0.cfg > $R/em_fh0.out 2>&1; del fh0 ) & }
re() { ( PKG=$K sh em51.sh fe $R/cfg_emu/mgs2_gl51_ge2e.cfg > $R/em_fe.out 2>&1; del fe ) & }
case $1 in a) ra ;; b) rb ;; e) re ;; ab) ra; rb ;; abe) ra; rb; re ;; *) echo "fin51d.sh a|b|e|ab|abe"; exit 1 ;; esac
wait; ls $R/ms; echo "fin51d.sh $1: done $(date -u +%H:%M:%S)"
