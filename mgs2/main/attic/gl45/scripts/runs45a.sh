#!/bin/bash
# runs45a.sh <arm> ... (gl45, THE TWIN'S SCREENING ARMS on build_gl45/tw, nice 19, all given arms at once: give at most four): gl44's
# schedule keys (build_gl44/tools/sched44.py: gl44's delivered table) with gl45's bits 23-28 cleared in every word, then the arm's bits
# set in EVERY word and in MGS2_OPT2 (so a cut is on from the boot, in every stage).  Each with gl42's native keys, the digests' cfg, the
# seed log and the act log from vb 23,000 and MGS2_HALF=10, as build_gl44/runs44a.sh.  Arms (name = the bits):
#   off 0 (must be gl44's twin s44: hashref_gl44 byte for byte) | f 00800000 | pa 01000000 | pb 02000000 | sm 04000000 | sea 08000000 |
#   pp 10000000 | p 03000000 | s 1c000000 | all 1f800000 | any <name>=<hex mask>
cd /home/claude/main/build_gl45; TW=${TW:-tw}; G2=${G2:-g1}; R44=/home/claude/main/build_gl44/cfg/hashref_gl44.txt
N="MGS2_NAT_CYCLE=3,3,3,3 MGS2_NAT_INPL=1 MGS2_NAT_FAST=1 MGS2_NAT_KEEP=1"
D="MGS2_GL_DZ=0:29489:X,29490:31400:X,31401:999999999:X"; X="$N MGS2_NAT_CULL=1"
mask() { case $1 in off) echo 0 ;; f) echo 00800000 ;; pa) echo 01000000 ;; pb) echo 02000000 ;; sm) echo 04000000 ;; sea) echo 08000000 ;; pp) echo 10000000 ;;
  p) echo 03000000 ;; s) echo 1c000000 ;; all) echo 1f800000 ;; *=*) echo ${1#*=} ;; *) echo "runs45a.sh: no arm $1" >&2; exit 1 ;; esac; }
run() { t=${1%%=*}; m=$(mask $1) || exit 1
  K=$( (python3 -I ../build_gl44/tools/sched44.py keys; echo MGS2_OPT2=ff9ff9ff) | python3 -I tools/words45.py $m | tr '\n' ' ')
  REF=$R44 sh tw_run45.sh $TW $t $X "$D" $K MGS2_GL_RAIN_NEAR=1 $EXTRA MGS2_HALF=10 MGS2_B43_SEEDLOG=23000:37800:$PWD/$TW/x86/seed_$t.txt \
    MGS2_ACTLOG=$PWD/$TW/x86/act_$t.txt:23000:37800 > ${G2}_$t.out 2>&1; gzip -f $TW/x86/out_$t.log $TW/x86/seed_$t.txt $TW/x86/act_$t.txt; }
for a in "$@"; do run $a & done; wait
for a in "$@"; do t=${a%%=*}; echo "$t: $(grep -a 'reference lines\|equals\|differ' ${G2}_$t.out | tr '\n' ' ' | cut -c1-200)"
  echo "  digest lines $(zcat $TW/x86/out_$t.log.gz | grep -a 'frame [0-9a-f]\{16\}' | md5sum | cut -c1-12) $(zcat $TW/x86/out_$t.log.gz | grep -a -c 'frame [0-9a-f]\{16\}')"
  echo "  content $(zcat $TW/x86/out_$t.log.gz | grep -a 'picture: vb [0-9]* content ' | md5sum | cut -c1-12) $(zcat $TW/x86/out_$t.log.gz | grep -a -c 'picture: vb [0-9]* content ')"
  echo "  seed log: sv $(zcat $TW/x86/seed_$t.txt.gz | grep -c '^sv ') lines md5 $(zcat $TW/x86/seed_$t.txt.gz | grep '^sv ' | md5sum | cut -c1-12); sd $(zcat $TW/x86/seed_$t.txt.gz | grep -c '^sd ') md5 $(zcat $TW/x86/seed_$t.txt.gz | grep '^sd ' | md5sum | cut -c1-12); st md5 $(zcat $TW/x86/seed_$t.txt.gz | grep '^st ' | md5sum | cut -c1-12)"
  echo "  act log: P $(zcat $TW/x86/act_$t.txt.gz | grep -c '^P ') lines md5 $(zcat $TW/x86/act_$t.txt.gz | grep '^P ' | md5sum | cut -c1-12)"
  echo "  $(zcat $TW/x86/out_$t.log.gz | grep -a '^g45 turn' | tail -n 2 | cut -c1-330 | tr '\n' '|')"; done
echo "runs45a.sh: done $(date -u +%H:%M:%S)"
