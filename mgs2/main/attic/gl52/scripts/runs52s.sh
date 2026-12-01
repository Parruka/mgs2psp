#!/bin/bash
# runs52s.sh <arm> ... (gl51, attic/gl51/state.md 8): the delivery schedule's twin arms as build_gl50/runs50.sh's sch50 / sch50d / h050,
# with tools/sched52.py (gl50's turns, lever R moved, MGS2_M51_CYCLE) on the twin TW (default tw53, tree t52):
#   sch52   the delivery cfg's keys: ITS hashref must be gl50's (build_gl50/cfg/hashref_gl50.txt: the same pokes, dry words and pad)
#   sch52d  sch52 with every frame's digests (MGS2_DIG_CYCLE all 0, MGS2_GL_DIG=24000:32000): the emulator's fh1 reference; its
#           "picture:" + "natz:" lines must equal gl50's sch50d (build_gl50/tw/x86/out_sch50d.log.gz)
#   h052    the heap gate's fh0 keys (nothing native, every word a01ff9ff), gl51's M51 cycle: fh0's reference
cd /home/claude/main/build_gl52; G=/home/claude/main/build_gl50; TW=${TW:-tw}; R45=/home/claude/main/build_gl47/cfg/hashref_gl47.txt; PD=$G/pad/pad_s1300.txt
N="MGS2_NAT_CYCLE=3,3,3,3 MGS2_NAT_INPL=1 MGS2_NAT_FAST=1 MGS2_NAT_KEEP=1"
D="MGS2_GL_DZ=0:29489:X,29490:31400:X,31401:999999999:X"; X="$N MGS2_NAT_CULL=1"
keys() { case $1 in
  sch52) python3 -I tools/sched52.py keys; echo MGS2_OPT2=a01ff9ff; echo MGS2_GL_STEPHOOK=29500 ;;
  sch52d) keys sch52 | sed 's/^MGS2_DIG_CYCLE=.*/MGS2_DIG_CYCLE=00000000000000000000000000000000000000000000000000000000000000000000000000000000/'; echo MGS2_GL_DIG=24000:32000 ;;
  h052) keys sch52 | python3 -I -c "import sys
for l in sys.stdin.read().split():
    k, v = l.split('=', 1)
    if k == 'MGS2_NGE_CYCLE': v = '0' * len(v)
    if k == 'MGS2_OPT2_CYCLE': v = ','.join(['a01ff9ff'] * len(v.split(',')))
    print(k + '=' + v)" ;;
  lw52) keys sch52d; echo MGS2_NAT_LW=2 ;;   # gl52: sch52d through the ME's walk (lw_nat6: where N52 acts; the twin walk never reaches it)
  *) echo "runs52s.sh: no arm $1" >&2; return 1 ;; esac; }
run() { t=$1; K=$(keys $1 | tr '\n' ' ') || exit 1; [ -n "$K" ] || exit 1
  echo "keys $t: $K" | cut -c1-3000 > g_$t.keys
  PADF=$PD REF=$R45 sh tw_run52.sh $TW $t $X "$D" $K MGS2_GL_RAIN_NEAR=1 $EXTRA MGS2_HALF=10 > g_$t.out 2>&1; gzip -f $TW/x86/out_$t.log; }
for a in "$@"; do run $a & done; wait
for t in "$@"; do x=$TW/x86; case $t in sch52|sch52d|lw52) r=$G/cfg/hashref_gl50.txt ;; h052) r=$G/tw/x86/hashref_h050.txt ;; esac
  echo "$t: hashref $(cmp -s $x/hashref_$t.txt $r && echo "= $(basename $r)" || echo "DIFFERS from $(basename $r)"); $(zcat $x/out_$t.log.gz | grep -a 'missing function\|^stop' | head -2 | tr '\n' '|')"
  case $t in lw52) echo "  lw52 picture+natz md5 $(zcat $x/out_$t.log.gz | grep -a '^picture:\|^natz:' | md5sum | cut -c1-8) (gl50 sch50d 2debf225), list lines $(zcat $x/out_$t.log.gz | grep -ac '^picture: vb .* list ')"
    zcat $x/out_$t.log.gz | grep -a '^n52 turn' | awk '{ if ($6 != "0:" || $9 != "0") print "  " $3, $4, $5, $6, $7, $8, $9, $10, $11 }' | tr -d ':' | tail -16 ;; esac
  case $t in sch52d) a=$(zcat $x/out_$t.log.gz | grep -a '^picture:\|^natz:' | md5sum | cut -c1-8); b=$(zcat $G/tw/x86/out_sch50d.log.gz | grep -a '^picture:\|^natz:' | md5sum | cut -c1-8)
    echo "  sch52d picture+natz md5 $a, gl50 sch50d $b, list lines $(zcat $x/out_$t.log.gz | grep -ac '^picture: vb .* list ')" ;; esac; done
echo "runs52s.sh: done $(date -u +%H:%M:%S)"
