#!/bin/sh
# model50.sh [batch ...] (gl50: build_gl49/model49.sh's method [C model] on gl50's cfg, hashref and pad (PADF=pad/pad_s1300.txt),
# B=build_gl50; PspProf on PPSSPPHeadless_fcr with PSPPROF_DHIST=64; a window is vblanks 10-90 of a turn):
#   e1  t65-t69  H HR H HR H            (half rate, plain: lever R's pairs t66, t68)            on gl50's final build (build_gl50/psp)
#   e2  t70-t77  DH DHR DH DHR DH F FR F (half rate dry: t71, t73; full rate: t76)              on gl50's final build
#   g1, g2: the same windows on gl49's final build (build_gl49/psp) with gl50's cfg (bit 30 means nothing there: every turn plain):
#       the same work on the two builds' code, so the code refresh's change (PGO + order) is read window by window.
R=/home/claude/main/build_gl50; B_=${*:-e1 e2 g1 g2}; cd $R/m || exit 1
H=$R/cfg/hashref_gl50.txt; C=$R/cfg/mgs2_gl50.cfg; export PADF=$R/pad/pad_s1300.txt
win() { for t in "$@"; do printf "%d:%d " $((24010 + 100 * t)) $((24090 + 100 * t)); done; }
mr() { t=$1; P=$2; shift 2; [ -e $R/ms/$t ] && { echo "model50.sh: $R/ms/$t exists"; return 1; }
  B=$R PSPPROF_DHIST=64 nice -n 19 sh scripts/pgo.sh model $P $t $C $H "$@" > $R/pgo_$t.out 2>&1; echo "model50.sh: $t rc $? $(date -u +%H:%M:%S)"
  [ -d $R/ms/$t/.ppsspp ] && case $t in e1) rm -rf "/home/claude/main/build_gl50/ms/e1" ;; e2) rm -rf "/home/claude/main/build_gl50/ms/e2" ;;
    g1) rm -rf "/home/claude/main/build_gl50/ms/g1" ;; g2) rm -rf "/home/claude/main/build_gl50/ms/g2" ;; esac; }
for b in $B_; do case $b in
  e1) mr e1 $R/psp $(win 65 66 67 68 69) & ;;
  e2) mr e2 $R/psp $(win 70 71 72 73 74 75 76 77) & ;;
  g1) mr g1 /home/claude/main/build_gl49/psp $(win 65 66 67 68 69) & ;;
  g2) mr g2 /home/claude/main/build_gl49/psp $(win 70 71 72 73 74 75 76 77) & ;;
  *) echo "model50.sh: no batch $b" ;;
esac; done; wait; echo "model50.sh: done $(date -u +%H:%M:%S)"
