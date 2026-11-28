#!/bin/sh
# model46.sh (gl46: model45.sh with build_gl46, its cfg and hashref (gl45s), batches r1 and d3 for the base-turn check against gl45s model; g not used)
# model45.sh <psp dir> <batch ...> (gl45's scoring [C model], build_gl44/model44.sh's method, nice 19: PspProf runs on PPSSPPHeadless_fcr
# with PSPPROF_DHIST=64; a window is vblanks 10-90 of a turn; each game folder deleted after its run (literal paths)).  X= a prefix for
# another build's runs (n: the no-PGO build).  Turns: tools/sched45.py.  Batches (each one run of the delivery cfg cfg/mgs2_gl45.cfg
# against hashref_gl45, 8 windows at most):
#  r1  t50-t57  c L c F c P c C          r2  t58-t65  c L c S c F c L          r3  t66 t68-t72  c | c L c L c  (t67: digests, left out)
#  d1  t3-t10   2 a 2 f 2 p 2 2          d2  t11-t18  s 2 a 2 f 2 p 2
#  d3  t22-t29  2 a 2 s 2 p 2 a          d4  t30-t37  2 f 2 s 2 a 2 p
#  g   gl38's guard cfg with B, V44 and gl45's cuts out of its OPT2 words (cfg_emu/mgs2_m37_rc0_g45off.cfg; hashref_gl38): 16,110 21,110
#      23,110 27,510
R=/home/claude/main/build_gl46; P=${1:-$R/psp}; [ $# -gt 0 ] && shift; B=${*:-r1 r2 r3 g}; cd $R/m || exit 1; H=$R/cfg/hashref_gl46.txt; H38=/home/claude/main/build_gl41/cfg/hashref_gl38.txt
G=$R/cfg_emu/mgs2_m37_rc0_g45off.cfg; C=$R/cfg/mgs2_gl46.cfg
win() { for t in "$@"; do printf "%d:%d " $((24010 + 100 * t)) $((24090 + 100 * t)); done; }
mr() { t=$X$1; pd=$2; c=$3; h=$4; shift 4; [ -e $R/ms/$t ] && { echo "model45.sh: $R/ms/$t exists"; return 1; }
  PSPPROF_DHIST=64 nice -n 19 sh scripts/pgo.sh model $pd $t $c $h "$@" > $R/pgo_$t.out 2>&1; echo "model45.sh: $t rc $? $(date -u +%H:%M:%S)"
  [ -d $R/ms/$t/.ppsspp ] || return 0
  case $t in
    r1|r2|r3|d1|d2|d3|d4|gd|nr1|nr2|nr3|nd1|nd2|nd3|nd4|ngd|ur1|ur2|ur3|ugd) rm -rf "/home/claude/main/build_gl46/ms/$t" ;;
  esac; }
for b in $B; do case $b in
  r1) mr r1 $P $C $H $(win 50 51 52 53 54 55 56 57) ;;
  r2) mr r2 $P $C $H $(win 58 59 60 61 62 63 64 65) ;;
  r3) mr r3 $P $C $H $(win 66 68 69 70 71 72) ;;
  d1) mr d1 $P $C $H $(win 3 4 5 6 7 8 9 10) ;;
  d2) mr d2 $P $C $H $(win 11 12 13 14 15 16 17 18) ;;
  d3) mr d3 $P $C $H $(win 22 23 24 25 26 27 28 29) ;;
  d4) mr d4 $P $C $H $(win 30 31 32 33 34 35 36 37) ;;
  g) mr gd $P $G $H38 16110:16190 21110:21190 23110:23190 27510:27590 ;;
  *) echo "model45.sh: no batch $b" ;;
esac; echo "model45.sh: batch $b done $(date -u +%H:%M:%S)"; done
