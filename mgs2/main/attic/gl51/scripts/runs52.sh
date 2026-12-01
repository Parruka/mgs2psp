#!/bin/bash
# runs52.sh <arm> ... (gl51 M51 levers, attic/gl51/state.md 6-): runs51.sh's sch50d keys through the ME's walk (MGS2_NAT_LW=2, lever R as
# scheduled = gl50's lw50) on the twin TW (default tw52, tree t52) with the M51 word of the arm's name:
#   m51z: MGS2_M51 unset (0)          -> must equal gl50's lw50 (hashref_lw50.txt; "picture:" + "natz:" md5 2debf225)
#   m51c<hex>: MGS2_M51=<hex> MGS2_M51_CHK=1 in the whole run (check mode: today's path runs, the lever's answers compared)
#   m51u<hex>: MGS2_M51=<hex> in the whole run (use mode)
#   m51t<tag>: MGS2_M51_CYCLE from the env M51CYC (turns), MGS2_M51 0
# EXTRA (env) is passed on.  Outputs g_<arm>.* here and TW/x86/out_<arm>.log.gz, hashref_<arm>.txt
G=/home/claude/main/build_gl50; cd /home/claude/main/build_gl51; TW=${TW:-tw52}; R45=/home/claude/main/build_gl47/cfg/hashref_gl47.txt; PD=$G/pad/pad_s1300.txt
N="MGS2_NAT_CYCLE=3,3,3,3 MGS2_NAT_INPL=1 MGS2_NAT_FAST=1 MGS2_NAT_KEEP=1"
D="MGS2_GL_DZ=0:29489:X,29490:31400:X,31401:999999999:X"; X="$N MGS2_NAT_CULL=1"
keys() { python3 -I $G/tools/sched50.py keys | sed 's/^MGS2_DIG_CYCLE=.*/MGS2_DIG_CYCLE=00000000000000000000000000000000000000000000000000000000000000000000000000000000/'
  echo MGS2_OPT2=a01ff9ff; echo MGS2_GL_STEPHOOK=29500; echo MGS2_GL_DIG=24000:32000; echo MGS2_NAT_LW=2
  case $1 in m51z) ;; m51c*) echo MGS2_M51=${1#m51c}; echo MGS2_M51_CHK=1 ;; m51u*) echo MGS2_M51=${1#m51u} ;; m51t*) echo MGS2_M51_CYCLE=$M51CYC ;;
  *) echo "runs52.sh: no arm $1" >&2; return 1 ;; esac; }
run() { t=$1; K=$(keys $1 | tr '\n' ' ') || exit 1; [ -n "$K" ] || exit 1
  echo "keys $t: $K" | cut -c1-3000 > g_$t.keys
  PADF=$PD REF=$R45 sh tw_run51.sh $TW $t $X "$D" $K MGS2_GL_RAIN_NEAR=1 $EXTRA MGS2_HALF=10 > g_$t.out 2>&1; gzip -f $TW/x86/out_$t.log; }
for a in "$@"; do run $a & done; wait
for t in "$@"; do x=$TW/x86
  h=$(cmp -s $x/hashref_$t.txt $G/tw/x86/hashref_lw50.txt && echo "hashref = lw50" || echo "hashref DIFFERS from lw50")
  d=$(zcat $x/out_$t.log.gz | grep -a '^picture:\|^natz:' | md5sum | cut -c1-8); n=$(zcat $x/out_$t.log.gz | grep -ac '^picture: vb .* list ')
  echo "$t: $h; picture+natz md5 $d (lw50 2debf225), $n list lines; $(zcat $x/out_$t.log.gz | grep -a 'missing function\|^stop' | head -2 | tr '\n' '|')"; done
echo "runs52.sh: done $(date -u +%H:%M:%S)"
