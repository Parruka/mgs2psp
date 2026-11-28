#!/bin/sh
# model48.sh [batch ...] (gl48: build_gl47/model47.sh's method [C model] on gl48's cfg and hashref, B=build_gl48; PspProf on
# PPSSPPHeadless_fcr with PSPPROF_DHIST=64; a window is vblanks 10-90 of a turn; gl48's own psp dir (22:25 UTC: the rebuilt EBOOT with MGS2_GL_STEPHOOK; the gl47-EBOOT model run is in model_eb47)).
#   p1  t56-t63  H F H F H F H F  (the probe's half-rate turns and their full-rate neighbours; 8 windows, the most a run takes)
R=/home/claude/main/build_gl48; P=/home/claude/main/build_gl48/psp; B_=${*:-p1}; cd /home/claude/main/build_gl48/m || exit 1
H=$R/cfg/hashref_gl48.txt; C=$R/cfg/mgs2_gl48.cfg
win() { for t in "$@"; do printf "%d:%d " $((24010 + 100 * t)) $((24090 + 100 * t)); done; }
mr() { t=$1; shift; [ -e $R/ms/$t ] && { echo "model48.sh: $R/ms/$t exists"; return 1; }
  B=$R PSPPROF_DHIST=64 nice -n 19 sh scripts/pgo.sh model $P $t $C $H "$@" > $R/pgo_$t.out 2>&1; echo "model48.sh: $t rc $? $(date -u +%H:%M:%S)"
  [ -d $R/ms/$t/.ppsspp ] && case $t in p1) rm -rf "/home/claude/main/build_gl48/ms/p1" ;; esac; }
for b in $B_; do case $b in
  p1) mr p1 $(win 56 57 58 59 60 61 62 63) ;;
  *) echo "model48.sh: no batch $b" ;;
esac; echo "model48.sh: batch $b done $(date -u +%H:%M:%S)"; done
