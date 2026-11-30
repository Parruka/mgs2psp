#!/bin/bash
# runs49.sh <arm> ... (gl49; attic/gl49/state.md): twin arms on build_gl49/tw (gl49's twin, tw49.sh), the pad pad/pad_s1300.txt (every
# event after vb 30,500 moved 1,300 vblanks later), outputs g_<arm>.*; at most four at once.  Arms:
#   c48     gl48's sch48s keys (build_gl48/g3_sch48s.keys) on gl49's twin: must equal tw0's x1300 (gl48's twin, the same pad) line for line
#   sch49   the delivery cfg's keys (tools/sched49.py + MGS2_OPT2 + MGS2_GL_STEPHOOK): ITS hashref is gl49's (cfg/hashref_gl49.txt)
#   h049    the heap gate's fh0 keys (nothing native, every word e01ff9ff) with gl49's pokes and dry words: fh0's reference
#   sch49d  sch49 with fh1's digests (MGS2_DIG_CYCLE all 0, MGS2_GL_DIG=24000:32000: every frame)
#   sea1, nsea  sch49d with the dry word 8b (the sea's cut only) / 36b (every cut but the sea's): a study of the picture (not a gate)
# Each with gl45's native keys, the digests' cfg, the seed log and the act log from vb 23,000 and MGS2_HALF=10, as gl48's runs48s.sh.
cd /home/claude/main/build_gl49; TW=tw; G2=g; R45=/home/claude/main/build_gl47/cfg/hashref_gl47.txt; PD=$PWD/pad/pad_s1300.txt
N="MGS2_NAT_CYCLE=3,3,3,3 MGS2_NAT_INPL=1 MGS2_NAT_FAST=1 MGS2_NAT_KEEP=1"
D="MGS2_GL_DZ=0:29489:X,29490:31400:X,31401:999999999:X"; X="$N MGS2_NAT_CULL=1"
keys() { case $1 in
  c48) cut -d' ' -f3- /home/claude/main/build_gl48/g3_sch48s.keys | tr ' ' '\n' ;;
  sch49) python3 -I tools/sched49.py keys; echo MGS2_OPT2=e01ff9ff; echo MGS2_GL_STEPHOOK=29500 ;;
  h049) keys sch49 | python3 -I -c "import sys
for l in sys.stdin.read().split():
    k, v = l.split('=', 1)
    if k == 'MGS2_NGE_CYCLE': v = '0' * len(v)
    if k == 'MGS2_OPT2_CYCLE': v = ','.join(['e01ff9ff'] * len(v.split(',')))
    print(k + '=' + v)" ;;
  sch49d) keys sch49 | sed 's/^MGS2_DIG_CYCLE=.*/MGS2_DIG_CYCLE=00000000000000000000000000000000000000000000000000000000000000000000000000000000/'; echo MGS2_GL_DIG=24000:32000 ;;
  sea1) keys sch49d | sed '/^MGS2_HALF_CYCLE=/s/3eb/8b/g' ;;     # the dry turns with the sea's cut only (0x80 + 'b'): the sea's share of the picture
  nsea) keys sch49d | sed '/^MGS2_HALF_CYCLE=/s/3eb/36b/g' ;;    # the dry turns with every cut but the sea's
  *) echo "runs49.sh: no arm $1" >&2; return 1 ;; esac; }
run() { t=$1; K=$(keys $1 | tr '\n' ' ') || exit 1; [ -n "$K" ] || exit 1
  echo "keys $t: $K" | cut -c1-3000 > ${G2}_$t.keys
  PADF=$PD REF=${REF:-$R45} sh tw_run49.sh $TW $t $X "$D" $K MGS2_GL_RAIN_NEAR=1 $EXTRA MGS2_HALF=10 MGS2_B43_SEEDLOG=23000:37800:$PWD/$TW/x86/seed_$t.txt \
    MGS2_ACTLOG=$PWD/$TW/x86/act_$t.txt:23000:37800 > ${G2}_$t.out 2>&1; gzip -f $TW/x86/out_$t.log $TW/x86/seed_$t.txt $TW/x86/act_$t.txt; }
for a in "$@"; do run $a & done; wait
for t in "$@"; do echo "$t: $(grep -a 'reference lines\|differ' ${G2}_$t.out | tr '\n' ' ' | cut -c1-200)"; echo "  $(zcat $TW/x86/out_$t.log.gz | grep -a 'missing function\|^stop' | head -3 | tr '\n' '|')"; done
echo "runs49.sh: done $(date -u +%H:%M:%S)"
