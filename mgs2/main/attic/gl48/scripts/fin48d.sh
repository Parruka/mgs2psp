#!/bin/sh
# fin48d.sh <pair: a | b> (gl48, the rebuilt EBOOT build_gl48/psp with MGS2_GL_STEPHOOK; pk48 refreshed by pk48.sh first): two emulator runs
# at once, each its own game folder (deleted after its run, literal paths); a: f2 (the package as delivered) and fh1 (digests in every
# frame from 24,000); b: f3 (+ the XP check) and fh0 (nothing native, B / V44 / the cuts off; REF = the twin's h048s arm).
R=/home/claude/main/build_gl48; cd $R || exit 1; K=$R/pk48
del() { [ -d "/home/claude/main/build_gl48/ms/em_$1/.ppsspp" ] && case $1 in
  f2) rm -rf "/home/claude/main/build_gl48/ms/em_f2" ;; f3) rm -rf "/home/claude/main/build_gl48/ms/em_f3" ;;
  fh1) rm -rf "/home/claude/main/build_gl48/ms/em_fh1" ;; fh0) rm -rf "/home/claude/main/build_gl48/ms/em_fh0" ;; esac; }
case $1 in
a) ( PKG=$K sh em48.sh f2 > $R/em_f2.out 2>&1; del f2 ) & ( PKG=$K sh em48.sh fh1 $R/cfg_emu/mgs2_gl48_h1.cfg > $R/em_fh1.out 2>&1; del fh1 ) & wait ;;
b) ( PKG=$K sh em48.sh f3 $R/cfg_emu/mgs2_gl48_xpchk.cfg > $R/em_f3.out 2>&1; del f3 ) &
   ( REF=$R/tw2/x86/hashref_h048s.txt PKG=$K sh em48.sh fh0 $R/cfg_emu/mgs2_gl48_h0.cfg > $R/em_fh0.out 2>&1; del fh0 ) & wait ;;
*) echo "fin48d.sh a|b"; exit 1 ;; esac
ls $R/ms; echo "fin48d.sh $1: done $(date -u +%H:%M:%S)"
