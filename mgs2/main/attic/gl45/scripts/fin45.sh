#!/bin/sh
# fin45.sh [psp dir, default psp] [tag, default f] (gl45: build_gl44/fin44.sh with gl45's package (cfg/mgs2_gl45.cfg, cfg/hashref_gl45.txt),
# cfg variants (tools/mkemu45.py: h0 has B and V44 off), the twin's sch arm, k0cmp45, turnchk45, g4_45, mkpc45; gl44's three-start test of H1 is not run again: psp/ is gl44's):
#   <tag>2  the package as delivered (MGS2_BBOX=1);  <tag>3  with the XP check in every plan (cfg_emu/mgs2_gl45_xpchk.cfg);
#   <tag>h1 / <tag>h0  THE HEAP GATE's pair: digests in every frame from 24,000 (cfg_emu/mgs2_gl45_h1.cfg) with the package's turns, and
#           the same with MGS2_NGE_CYCLE all 0 and every OPT2 word e01ff9ff (h0: nothing native, no B, no V44, no gl45 cut: REF=hashref_gl38);
# then the digests by kind (tools/k0cmp45.py): <tag>2 and <tag>3 against the twin's sch arm, <tag>h1 against <tag>h0; each run's turns
# against tools/sched45.py (turnchk45); the heap lines and totals; the static gate (g4_45.sh); the reader made from <tag>2's log
# (rd/rd45pc_<tag>.py, run on <tag>2); rdbbox.py on <tag>2's bbox.txt.
# One emulator run at a time; each game folder is deleted after its run (literal paths); logs stay in emu_<tag>*.
R=/home/claude/main/build_gl45; cd $R || exit 1; P=${1:-psp}; F=${2:-f}
K=$R/pk_${F}45; [ -e $K ] && { echo "fin45.sh: $K exists"; exit 1; }
mkdir -p $K && cp $R/$P/EBOOT.PBP $R/$P/ovl_*.bin $K/ && cp $R/cfg/mgs2_gl45.cfg $K/mgs2.cfg && cp $R/cfg/hashref_gl45.txt $K/hashref.txt \
  && cp /home/claude/main/build_gl38/pk_f38/pad.txt $K/pad.txt || exit 1
( cd $K && md5sum * ) > $K.md5; cat $K.md5
del() { [ -d "/home/claude/main/build_gl45/ms/em_$1/.ppsspp" ] && case $1 in
  f2) rm -rf "/home/claude/main/build_gl45/ms/em_f2" ;; f3) rm -rf "/home/claude/main/build_gl45/ms/em_f3" ;;
  fh1) rm -rf "/home/claude/main/build_gl45/ms/em_fh1" ;; fh0) rm -rf "/home/claude/main/build_gl45/ms/em_fh0" ;;
  g2) rm -rf "/home/claude/main/build_gl45/ms/em_g2" ;; g3) rm -rf "/home/claude/main/build_gl45/ms/em_g3" ;;
  gh1) rm -rf "/home/claude/main/build_gl45/ms/em_gh1" ;; gh0) rm -rf "/home/claude/main/build_gl45/ms/em_gh0" ;; esac; }
PKG=$K sh em45.sh ${F}2 > $R/em_${F}2.out 2>&1; del ${F}2
PKG=$K sh em45.sh ${F}3 $R/cfg_emu/mgs2_gl45_xpchk.cfg > $R/em_${F}3.out 2>&1; del ${F}3
PKG=$K sh em45.sh ${F}h1 $R/cfg_emu/mgs2_gl45_h1.cfg > $R/em_${F}h1.out 2>&1; del ${F}h1
REF=/home/claude/main/build_gl41/cfg/hashref_gl38.txt PKG=$K sh em45.sh ${F}h0 $R/cfg_emu/mgs2_gl45_h0.cfg > $R/em_${F}h0.out 2>&1; del ${F}h0
ls $R/ms
for t in ${F}2 ${F}3 ${F}h1 ${F}h0; do echo "== em_$t"; cat $R/em_$t.out | cut -c1-200; done
for t in ${F}2 ${F}3; do echo "== $t's digests by kind against the twin's sch arm"; python3 -I tools/k0cmp45.py $R/tw/x86/out_sch.log.gz $R/emu_$t/log.txt; done
echo "== THE HEAP GATE's digests: ${F}h1 (native, B and V44 turns) against ${F}h0 (MGS2_NGE_CYCLE all 0, B and V44 off), by kind"; python3 -I tools/k0cmp45.py $R/emu_${F}h0/log.txt $R/emu_${F}h1/log.txt 0 1073741824 B
for t in ${F}2 ${F}3 ${F}h1; do echo "== $t's turns against sched45"; python3 -I tools/turnchk45.py $R/emu_$t/log.txt | tail -n 3 | cut -c1-600; done
echo "== totals and heap"; for t in ${F}2 ${F}3 ${F}h1 ${F}h0; do echo "-- $t"; grep -a "^gl40 XP totals\|^F1 totals\|^bound totals\|^natcull: totals\|^nge totals\|^nge people totals\|^b43\|^nge converter\|headroom\|malloc can still\|^nat: PROBLEMS\|NAT PROBLEMS\|^memory (gl41)\|^picture heap (gl41)\|me picture loop (gl41)\|me picture loop: no thread\|textures refused\|me picture lines\|growth late\|the carve\|^gl45 \|XP check" $R/emu_$t/log.txt | cut -c1-600; done
sh g4_45.sh $R/$P > $R/g4_45_$F.out 2>&1; cat $R/g4_45_$F.out
python3 -I rd/mkpc45.py $R/emu_${F}2/log.txt $R/rd/rd45pc_$F.py && python3 -I rd/rd45pc_$F.py $R/emu_${F}2 > $R/rd/rd45pc_${F}2.out 2>&1; grep -n '^== \(END\|HASHES\|DIGESTS\|CONTENT\|SCHEDULE\|HEAP\)' $R/rd/rd45pc_${F}2.out | cut -c1-300
echo "== rdbbox.py on ${F}2's bbox.txt"; python3 -I $R/rd/rdbbox.py $R/emu_${F}2 > $R/rdbbox_${F}2.out 2>&1; echo "rdbbox rc $?" >> $R/rdbbox_${F}2.out; cat $R/rdbbox_${F}2.out | cut -c1-300
echo "fin45.sh: done $(date -u +%H:%M:%S)"
