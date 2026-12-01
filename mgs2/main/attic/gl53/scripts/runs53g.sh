#!/bin/bash
# runs53g.sh <arm> ... (gl53 S53, attic/gl53/state.md): gl52's runs53.sh on the twin TW (default tw, tree t54) with the arm's word:
#   z: nothing (must equal lw50: hashref_lw50.txt; "picture:" + "natz:" md5 2debf225)
#   p: MGS2_S53P=1 (the probe of the ship records' form; lists as z)
#   m<hex>: MGS2_M51=<hex> (S53 bits 0x10 thin, 0x40 ship left out: model only)
#   n<hex>: MGS2_N52=1 and MGS2_M51=<hex>
# EXTRA (env) is passed on.  Outputs g_<arm>.* here and TW/x86/out_<arm>.log.gz, hashref_<arm>.txt
G=/home/claude/main/build_gl50; cd /home/claude/main/build_gl53; TW=${TW:-tw}; R45=/home/claude/main/build_gl47/cfg/hashref_gl47.txt; PD=$G/pad/pad_s1300.txt
N="MGS2_NAT_CYCLE=3,3,3,3 MGS2_NAT_INPL=1 MGS2_NAT_FAST=1 MGS2_NAT_KEEP=1"
D="MGS2_GL_DZ=0:29489:X,29490:31400:X,31401:999999999:X"; X="$N MGS2_NAT_CULL=1"
keys() { python3 -I $G/tools/sched50.py keys | sed 's/^MGS2_DIG_CYCLE=.*/MGS2_DIG_CYCLE=00000000000000000000000000000000000000000000000000000000000000000000000000000000/'
  echo MGS2_OPT2=a01ff9ff; echo MGS2_GL_STEPHOOK=29500; echo MGS2_GL_DIG=24000:32000; echo MGS2_NAT_LW=2
  case $1 in z) ;; p) echo MGS2_S53P=1 ;; m*) echo MGS2_M51=${1#m} ;; n*) echo MGS2_N52=1; echo MGS2_M51=${1#n} ;;
  *) echo "runs53g.sh: no arm $1" >&2; return 1 ;; esac; }
run() { t=$1; K=$(keys $1 | tr '\n' ' ') || exit 1; [ -n "$K" ] || exit 1
  echo "keys $t: $K" | cut -c1-3000 > g_$t.keys
  PADF=$PD REF=$R45 sh tw_run53.sh $TW $t $X "$D" $K MGS2_GL_RAIN_NEAR=1 $EXTRA MGS2_HALF=10 > g_$t.out 2>&1; gzip -f $TW/x86/out_$t.log; }
for a in "$@"; do run $a & done; wait
for t in "$@"; do x=$TW/x86
  h=$(cmp -s $x/hashref_$t.txt $G/tw/x86/hashref_lw50.txt && echo "hashref = lw50" || echo "hashref DIFFERS from lw50")
  d=$(zcat $x/out_$t.log.gz | grep -a '^picture:\|^natz:' | md5sum | cut -c1-8); n=$(zcat $x/out_$t.log.gz | grep -ac '^picture: vb .* list ')
  echo "$t: $h; picture+natz md5 $d (lw50 2debf225), $n list lines; $(zcat $x/out_$t.log.gz | grep -a 'missing function\|^stop' | head -2 | tr '\n' '|')"; done
echo "runs53g.sh: done $(date -u +%H:%M:%S)"
