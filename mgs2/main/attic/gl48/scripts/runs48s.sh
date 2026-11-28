#!/bin/bash
# runs48s.sh <arm> ... (gl48: runs48.sh with the twin tw2 (tw2/x86/boot: + MGS2_GL_STEPHOOK, tw2/x86/tw2_link.txt), outputs g3_<arm>.*; arms
#   sch48s / h048s = sch48 / h048 + MGS2_GL_STEPHOOK=29500 (the delivery cfg's), sch48 / h048 on tw2 = the key off (the control: must equal
#   tw's runs); sch48d = sch48s with fh1's digests (MGS2_DIG_CYCLE all 0, MGS2_GL_DIG=24000:31400: every frame).  runs48.sh's notes:) runs48.sh <arm> ... (gl48: build_gl45/runs45b.sh's arms with gl48's table, tools/sched48.py, in build_gl48/tw; at most four at once):
#   sch48   the delivery cfg's keys (gl45's table to t54, the probe from t55: ALL in every turn, the wait word poked by MGS2_POKE):
#           ITS hashref is gl48's (cfg/hashref_gl48.txt); to vb 29,500 it must be hashref_gl45's line for line
#   h048    the heap gate's fh0 keys (nothing native, B / V44 / the cuts off in every word) + the same MGS2_POKE: fh0's reference
#   sch45   gl45's own sch arm again (the control: must give hashref_gl45 byte for byte)
# Each with gl45's native keys, the digests' cfg, the seed log and the act log from vb 23,000 and MGS2_HALF=10, as runs45b.sh.
cd /home/claude/main/build_gl48; TW=tw2; G2=g3; R45=/home/claude/main/build_gl47/cfg/hashref_gl47.txt
N="MGS2_NAT_CYCLE=3,3,3,3 MGS2_NAT_INPL=1 MGS2_NAT_FAST=1 MGS2_NAT_KEEP=1"
D="MGS2_GL_DZ=0:29489:X,29490:31400:X,31401:999999999:X"; X="$N MGS2_NAT_CULL=1"
keys() { case $1 in
  sch48s) keys sch48; echo MGS2_GL_STEPHOOK=29500 ;;
  h048s) keys h048; echo MGS2_GL_STEPHOOK=29500 ;;
  sch48d) keys sch48s | sed 's/^MGS2_DIG_CYCLE=.*/MGS2_DIG_CYCLE=00000000000000000000000000000000000000000000000000000000000000000000000000/'; echo MGS2_GL_DIG=24000:31400 ;;   # fh1's digests (every frame)
  sch48) python3 -I tools/sched48.py keys; echo MGS2_OPT2=e01ff9ff ;;
  h048) python3 -I tools/sched48.py keys | python3 -I -c "import sys
for l in sys.stdin.read().split():
    k, v = l.split('=', 1)
    if k == 'MGS2_NGE_CYCLE': v = '0' * len(v)
    if k == 'MGS2_OPT2_CYCLE': v = ','.join(['e01ff9ff'] * len(v.split(',')))
    print(k + '=' + v)"; echo MGS2_OPT2=e01ff9ff ;;
  sch45) python3 -I /home/claude/main/build_gl45/tools/sched45.py keys; echo MGS2_OPT2=e01ff9ff ;;
  *) echo "runs48.sh: no arm $1" >&2; return 1 ;; esac; }
run() { t=$1; K=$(keys $1 | tr '\n' ' ') || exit 1; [ -n "$K" ] || exit 1
  echo "keys $t: $K" | cut -c1-3000 > ${G2}_$t.keys
  REF=${REF:-$R45} sh tw_run48.sh $TW $t $X "$D" $K MGS2_GL_RAIN_NEAR=1 $EXTRA MGS2_HALF=10 MGS2_B43_SEEDLOG=23000:37800:$PWD/$TW/x86/seed_$t.txt \
    MGS2_ACTLOG=$PWD/$TW/x86/act_$t.txt:23000:37800 > ${G2}_$t.out 2>&1; gzip -f $TW/x86/out_$t.log $TW/x86/seed_$t.txt $TW/x86/act_$t.txt; }
for a in "$@"; do run $a & done; wait
for t in "$@"; do echo "$t: $(grep -a 'reference lines\|equals\|differ' ${G2}_$t.out | tr '\n' ' ' | cut -c1-200)"
  echo "  digest lines $(zcat $TW/x86/out_$t.log.gz | grep -a 'frame [0-9a-f]\{16\}' | md5sum | cut -c1-12) $(zcat $TW/x86/out_$t.log.gz | grep -a -c 'frame [0-9a-f]\{16\}')"
  echo "  content $(zcat $TW/x86/out_$t.log.gz | grep -a 'picture: vb [0-9]* content ' | md5sum | cut -c1-12) $(zcat $TW/x86/out_$t.log.gz | grep -a -c 'picture: vb [0-9]* content ')"
  echo "  pokes: $(zcat $TW/x86/out_$t.log.gz | grep -a '^poke: ' | tr '\n' '|')"
  echo "  last lines: $(zcat $TW/x86/out_$t.log.gz | tail -n 3 | cut -c1-200 | tr '\n' '|')"; done
echo "runs48s.sh: done $(date -u +%H:%M:%S)"
