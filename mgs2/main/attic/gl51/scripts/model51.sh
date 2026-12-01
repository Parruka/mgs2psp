#!/bin/sh
# model51.sh [batch ...] (gl51, attic/gl51/state.md 3): build_gl50/model50.sh's method [C model] (PspProf on PPSSPPHeadless_fcr,
# PSPPROF_DHIST=64, a window = vblanks 10-90 of a turn) on gl51's refresh-fix link (build_gl51/psp: gl50's objects in gl49's order) with
# gl50's cfg, hashref and pad (read from build_gl50): r1 = gl50's e1 windows (t65-t69 H HR H HR H), r2 = e2's (t70-t77 DH DHR DH DHR DH F FR F).
# Outputs in build_gl51/model and pgo_<batch>.out; compared with build_gl50/model e1 e2 (gl50) and g1 g2 (gl49) by score50.py.
R=/home/claude/main/build_gl51; G=/home/claude/main/build_gl50; B_=${*:-r1 r2}; cd $R/m || exit 1
H=$G/cfg/hashref_gl50.txt; C=$G/cfg/mgs2_gl50.cfg; export PADF=$G/pad/pad_s1300.txt
win() { for t in "$@"; do printf "%d:%d " $((24010 + 100 * t)) $((24090 + 100 * t)); done; }
mr() { t=$1; P=$2; shift 2; [ -e $R/ms/$t ] && { echo "model51.sh: $R/ms/$t exists"; return 1; }
  B=$R PSPPROF_DHIST=64 nice -n 19 sh scripts/pgo.sh model $P $t $C $H "$@" > $R/pgo_$t.out 2>&1; echo "model51.sh: $t rc $? $(date -u +%H:%M:%S)"
  [ -d $R/ms/$t/.ppsspp ] && case $t in r1) rm -rf "/home/claude/main/build_gl51/ms/r1" ;; r2) rm -rf "/home/claude/main/build_gl51/ms/r2" ;; esac; }
for b in $B_; do case $b in
  r1) mr r1 $R/psp $(win 65 66 67 68 69) & ;;
  r2) mr r2 $R/psp $(win 70 71 72 73 74 75 76 77) & ;;
  *) echo "model51.sh: no batch $b" ;;
esac; done; wait; echo "model51.sh: done $(date -u +%H:%M:%S)"
