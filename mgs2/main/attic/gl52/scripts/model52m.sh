#!/bin/sh
# model52m.sh [batch ...] (gl52 N52 build, attic/gl52/state.md): model51m.sh's method [C model] (PspProf on PPSSPPHeadless_fcr,
# PSPPROF_DHIST=64, a window = vblanks 10-90 of a turn) on gl52's link (build_gl52/p52: u52 in gl50's order, padord51) with gl52's cfg,
# hashref (= gl50's) and pad: m1 = gl50's e1 windows (t65-t69: H m0, H m3, H m0, H N, H m0), m2 = e2's (t70-t77: DHR m0 N m0 N3 m0,
# F m0 N3 m0).  Outputs in build_gl52/model and pgo_<batch>.out; scored by tools/score52m.py against build_gl50/model e1 e2.
R=/home/claude/main/build_gl52; G=/home/claude/main/build_gl50; B_=${*:-m1 m2}; cd $R/m53 || exit 1
H=$R/cfg/hashref_gl52.txt; C=$R/cfg/mgs2_gl52.cfg; export PADF=$G/pad/pad_s1300.txt
win() { for t in "$@"; do printf "%d:%d " $((24010 + 100 * t)) $((24090 + 100 * t)); done; }
mr() { t=$1; P=$2; shift 2; [ -e $R/ms/$t ] && { echo "model52m.sh: $R/ms/$t exists"; return 1; }
  B=$R PSPPROF_DHIST=64 nice -n 19 sh scripts/pgo.sh model $P $t $C $H "$@" > $R/pgo_$t.out 2>&1; echo "model52m.sh: $t rc $? $(date -u +%H:%M:%S)"
  [ -d $R/ms/$t/.ppsspp ] && case $t in m1) rm -rf "/home/claude/main/build_gl52/ms/m1" ;; m2) rm -rf "/home/claude/main/build_gl52/ms/m2" ;; esac; }
for b in $B_; do case $b in
  m1) mr m1 $R/p52 $(win 65 66 67 68 69) & ;;
  m2) mr m2 $R/p52 $(win 70 71 72 73 74 75 76 77) & ;;
  *) echo "model52m.sh: no batch $b" ;;
esac; done; wait; echo "model52m.sh: done $(date -u +%H:%M:%S)"
