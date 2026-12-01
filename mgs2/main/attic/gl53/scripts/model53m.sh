#!/bin/sh
# model53m.sh [batch ...] (gl53 S53, attic/gl53/state.md): model52m.sh's method [C model] (PspProf on PPSSPPHeadless_fcr, PSPPROF_DHIST=64,
# a window = vblanks 10-90 of a turn) on gl53's link (build_gl53/p53: u53 in gl50's order, padord51 + the S53 block) with the MODEL cfg
# cfg/mgs2_gl53m.cfg (M51 0x40 = the ship left out in t68 t73: model only), hashref = gl52's (= gl50's), gl50's pad:
#   m1 = gl50's e1 windows t65-t69 (H m0, H S, H m0, H X, H m0); m2 = e2's t70-t77 (DHR m0 S m0 X m0, F m0 S m0).
# Outputs in build_gl53/model and pgo_<batch>.out; scored by tools/score53m.py (ship = S - X).
R=/home/claude/main/build_gl53; G=/home/claude/main/build_gl50; B_=${*:-m1 m2}; cd $R/m54 || exit 1
H=$R/cfg/hashref_gl53.txt; C=$R/cfg/mgs2_gl53m.cfg; export PADF=$G/pad/pad_s1300.txt
win() { for t in "$@"; do printf "%d:%d " $((24010 + 100 * t)) $((24090 + 100 * t)); done; }
mr() { t=$1; P=$2; shift 2; [ -e $R/ms/$t ] && { echo "model53m.sh: $R/ms/$t exists"; return 1; }
  B=$R PSPPROF_DHIST=64 nice -n 19 sh scripts/pgo.sh model $P $t $C $H "$@" > $R/pgo_$t.out 2>&1; echo "model53m.sh: $t rc $? $(date -u +%H:%M:%S)"
  [ -d $R/ms/$t/.ppsspp ] && case $t in m1) rm -rf "/home/claude/main/build_gl53/ms/m1" ;; m2) rm -rf "/home/claude/main/build_gl53/ms/m2" ;; esac; }
for b in $B_; do case $b in
  m1) mr m1 $R/p53 $(win 65 66 67 68 69) & ;;
  m2) mr m2 $R/p53 $(win 70 71 72 73 74 75 76 77) & ;;
  *) echo "model53m.sh: no batch $b" ;;
esac; done; wait; echo "model53m.sh: done $(date -u +%H:%M:%S)"
