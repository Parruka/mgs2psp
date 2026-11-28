#!/bin/bash
# runs45b.sh <arm> ... (gl45, THE TWIN'S ARMS ON GL45'S OWN TABLE, tools/sched45.py; build_gl45/tw or TW=<folder>, nice 19, the given arms at
# once: at most four).  Each with gl42's native keys, the digests' cfg, the seed log and the act log from vb 23,000 and MGS2_HALF=10, as
# runs45a.sh.  Arms:
#   never  the table's keys with gl45's bits 23-28 CLEARED in every word: the cuts never on (the base of the E5 proof)
#   sch    the table as the delivery cfg has it: ITS hashref is gl45's (cfg/hashref_gl45.txt)
#   every  the table with all the cuts' bits (0f800000) set in EVERY word, the anchors' too (MGS2_OPT2 stays e01ff9ff: on from vb 24,000)
#   boot   every, and MGS2_OPT2 with the bits too: on from the boot, in every stage
#   pgo    the PGO training's keys (sched45.py pgokeys: 128 turns): the trainings' hashref (cfg/hashref_gl45pgo.txt)
#   pgo0   pgo with MGS2_NGE_CYCLE all 0: the reference of the trainings that run with MGS2_ME_PIC=0
#   <name>=<or mask hex>  the table with gl45's bits cleared, then the mask set in every word
cd /home/claude/main/build_gl45; TW=${TW:-tw}; G2=${G2:-g2}; R44=/home/claude/main/build_gl44/cfg/hashref_gl44.txt
N="MGS2_NAT_CYCLE=3,3,3,3 MGS2_NAT_INPL=1 MGS2_NAT_FAST=1 MGS2_NAT_KEEP=1"
D="MGS2_GL_DZ=0:29489:X,29490:31400:X,31401:999999999:X"; X="$N MGS2_NAT_CULL=1"
keys() { case $1 in
  never) python3 -I tools/sched45.py keys | python3 -I tools/words45.py 0; echo MGS2_OPT2=e01ff9ff ;;
  sch) python3 -I tools/sched45.py keys; echo MGS2_OPT2=e01ff9ff ;;
  every) python3 -I tools/sched45.py keys | python3 -I tools/words45.py 0f800000 ffffffff; echo MGS2_OPT2=e01ff9ff ;;
  boot) (python3 -I tools/sched45.py keys; echo MGS2_OPT2=e01ff9ff) | python3 -I tools/words45.py 0f800000 ffffffff ;;
  pgo) python3 -I tools/sched45.py pgokeys; echo MGS2_OPT2=e01ff9ff ;;
  pgo0) python3 -I tools/sched45.py pgokeys | sed '/^MGS2_NGE_CYCLE=/s/[0-9]/0/g'; echo MGS2_OPT2=e01ff9ff ;;
  *=*) python3 -I tools/sched45.py keys | python3 -I tools/words45.py ${1#*=}; echo MGS2_OPT2=e01ff9ff ;;
  *) echo "runs45b.sh: no arm $1" >&2; return 1 ;; esac; }
run() { t=${1%%=*}; K=$(keys $1 | tr '\n' ' ') || exit 1; [ -n "$K" ] || exit 1
  REF=${REF:-$R44} sh tw_run45.sh $TW $t $X "$D" $K MGS2_GL_RAIN_NEAR=1 $EXTRA MGS2_HALF=10 MGS2_B43_SEEDLOG=23000:37800:$PWD/$TW/x86/seed_$t.txt \
    MGS2_ACTLOG=$PWD/$TW/x86/act_$t.txt:23000:37800 > ${G2}_$t.out 2>&1; gzip -f $TW/x86/out_$t.log $TW/x86/seed_$t.txt $TW/x86/act_$t.txt; }
for a in "$@"; do run $a & done; wait
for a in "$@"; do t=${a%%=*}; echo "$t: $(grep -a 'reference lines\|equals\|differ' ${G2}_$t.out | tr '\n' ' ' | cut -c1-200)"
  echo "  digest lines $(zcat $TW/x86/out_$t.log.gz | grep -a 'frame [0-9a-f]\{16\}' | md5sum | cut -c1-12) $(zcat $TW/x86/out_$t.log.gz | grep -a -c 'frame [0-9a-f]\{16\}')"
  echo "  content $(zcat $TW/x86/out_$t.log.gz | grep -a 'picture: vb [0-9]* content ' | md5sum | cut -c1-12) $(zcat $TW/x86/out_$t.log.gz | grep -a -c 'picture: vb [0-9]* content ')"
  echo "  seed log: sv $(zcat $TW/x86/seed_$t.txt.gz | grep -c '^sv ') lines md5 $(zcat $TW/x86/seed_$t.txt.gz | grep '^sv ' | md5sum | cut -c1-12); sd $(zcat $TW/x86/seed_$t.txt.gz | grep -c '^sd ') md5 $(zcat $TW/x86/seed_$t.txt.gz | grep '^sd ' | md5sum | cut -c1-12); st md5 $(zcat $TW/x86/seed_$t.txt.gz | grep '^st ' | md5sum | cut -c1-12)"
  echo "  act log: P $(zcat $TW/x86/act_$t.txt.gz | grep -c '^P ') lines md5 $(zcat $TW/x86/act_$t.txt.gz | grep '^P ' | md5sum | cut -c1-12)"
  echo "  $(zcat $TW/x86/out_$t.log.gz | grep -a '^g45 turn' | sed -n '5p;52p' | cut -c1-300 | tr '\n' '|')"; done
echo "runs45b.sh: done $(date -u +%H:%M:%S)"
