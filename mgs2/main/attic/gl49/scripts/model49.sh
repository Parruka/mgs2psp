#!/bin/sh
# model49.sh [batch ...] (gl49: build_gl48/model48.sh's method [C model] on gl49's cfg, hashref and PAD (PADF=pad/pad_s1300.txt: the
# shifted pad; pgo.sh's default pad is gl48's), B=build_gl49, gl49's own psp dir; PspProf on PPSSPPHeadless_fcr with PSPPROF_DHIST=64; a
# window is vblanks 10-90 of a turn):
#   d1  t64-t70  F DF F DF F DF F   (the full-rate dry turns and their plain neighbours; 7 windows)
#   d2  t71-t77  H DH H DH H DH H   (the half-rate dry turns and their plain neighbours; 7 windows)
R=/home/claude/main/build_gl49; P=$R/psp; B_=${*:-d1 d2}; cd $R/m || exit 1
H=$R/cfg/hashref_gl49.txt; C=$R/cfg/mgs2_gl49.cfg; export PADF=$R/pad/pad_s1300.txt
win() { for t in "$@"; do printf "%d:%d " $((24010 + 100 * t)) $((24090 + 100 * t)); done; }
mr() { t=$1; shift; [ -e $R/ms/$t ] && { echo "model49.sh: $R/ms/$t exists"; return 1; }
  B=$R PSPPROF_DHIST=64 nice -n 19 sh scripts/pgo.sh model $P $t $C $H "$@" > $R/pgo_$t.out 2>&1; echo "model49.sh: $t rc $? $(date -u +%H:%M:%S)"
  [ -d $R/ms/$t/.ppsspp ] && case $t in d1) rm -rf "/home/claude/main/build_gl49/ms/d1" ;; d2) rm -rf "/home/claude/main/build_gl49/ms/d2" ;; esac; }
for b in $B_; do case $b in
  d1) mr d1 $(win 64 65 66 67 68 69 70) & ;;
  d2) mr d2 $(win 71 72 73 74 75 76 77) & ;;
  *) echo "model49.sh: no batch $b" ;;
esac; done; wait; echo "model49.sh: done $(date -u +%H:%M:%S)"
