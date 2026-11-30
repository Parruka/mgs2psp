#!/bin/bash
# runs49x.sh <arm> ... (gl49 experiments on gl48's twin tw0 = build_gl48/tw2's binary): gl48's sch48s keys (build_gl48/g3_sch48s.keys)
# with a change: x1300 the pad with every event after vb 30,500 moved 1,300 vblanks later (pad/pad_s1300.txt: Snake stands on in the
# rain wait).  Outputs x_<arm>.out, tw0/x86/out_<arm>.log.gz.
cd /home/claude/main/build_gl49; TW=tw0; R45=/home/claude/main/build_gl47/cfg/hashref_gl47.txt
N="MGS2_NAT_CYCLE=3,3,3,3 MGS2_NAT_INPL=1 MGS2_NAT_FAST=1 MGS2_NAT_KEEP=1"
D="MGS2_GL_DZ=0:29489:X,29490:31400:X,31401:999999999:X"; X="$N MGS2_NAT_CULL=1"
K48=$(cut -d' ' -f3- /home/claude/main/build_gl48/g3_sch48s.keys)
run() { t=$1; P=; case $t in x1300) P=$PWD/pad/pad_s1300.txt ;; *) echo "no arm $t"; return 1 ;; esac
  PADF=$P REF=$R45 sh tw_run49.sh $TW $t $X "$D" $K48 MGS2_GL_RAIN_NEAR=1 MGS2_HALF=10 MGS2_B43_SEEDLOG=23000:37800:$PWD/$TW/x86/seed_$t.txt \
    MGS2_ACTLOG=$PWD/$TW/x86/act_$t.txt:23000:37800 > x_$t.out 2>&1; gzip -f $TW/x86/out_$t.log $TW/x86/seed_$t.txt $TW/x86/act_$t.txt; }
for a in "$@"; do run $a & done; wait
for t in "$@"; do echo "$t: $(grep -a 'reference lines\|differ' x_$t.out | tr '\n' ' ' | cut -c1-200)"; echo "  $(zcat $TW/x86/out_$t.log.gz | grep -a 'missing function\|^stop' | head -3 | tr '\n' '|')"; done
echo "runs49x.sh: done $(date -u +%H:%M:%S)"
