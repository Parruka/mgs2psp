#!/bin/sh
# fin46.sh (gl46: build_gl45/fin45.sh on the package pk47 (already made from psp/), em47.sh, the gl46 cfg variants (tools/mkemu46.py),
# gl45's twin (sch arm), k0cmp45, turnchk45, g4_47, rd/mkpc46 + rd/rdbbox (gl46)):
#   f2  the package as delivered (MGS2_BBOX=2, MGS2_WIT=1);  f3  + the XP check in every plan;
#   fh1 / fh0  THE HEAP GATE's pair (digests in every frame from 24,000; fh0 nothing native, no B / V44 / cuts: REF=hashref_gl38).
# One emulator run at a time; each game folder deleted after its run (literal paths); logs stay in emu_<tag>.
R=/home/claude/main/build_gl47; G=/home/claude/main/build_gl45; cd $R || exit 1; K=$R/pk47
del() { [ -d "/home/claude/main/build_gl47/ms/em_$1/.ppsspp" ] && case $1 in
  f2) rm -rf "/home/claude/main/build_gl47/ms/em_f2" ;; f3) rm -rf "/home/claude/main/build_gl47/ms/em_f3" ;;
  fh1) rm -rf "/home/claude/main/build_gl47/ms/em_fh1" ;; fh0) rm -rf "/home/claude/main/build_gl47/ms/em_fh0" ;; esac; }
PKG=$K sh em47.sh f2 > $R/em_f2.out 2>&1; del f2
PKG=$K sh em47.sh f3 $R/cfg_emu/mgs2_gl47_xpchk.cfg > $R/em_f3.out 2>&1; del f3
PKG=$K sh em47.sh fh1 $R/cfg_emu/mgs2_gl47_h1.cfg > $R/em_fh1.out 2>&1; del fh1
REF=/home/claude/main/build_gl41/cfg/hashref_gl38.txt PKG=$K sh em47.sh fh0 $R/cfg_emu/mgs2_gl47_h0.cfg > $R/em_fh0.out 2>&1; del fh0
ls $R/ms
for t in f2 f3 fh1 fh0; do echo "== em_$t"; cat $R/em_$t.out | cut -c1-200; done
for t in f2 f3; do echo "== $t's digests by kind against the twin's sch arm"; python3 -I $G/tools/k0cmp45.py $G/tw/x86/out_sch.log.gz $R/emu_$t/log.txt; done
echo "== THE HEAP GATE's digests: fh1 against fh0, by kind"; python3 -I $G/tools/k0cmp45.py $R/emu_fh0/log.txt $R/emu_fh1/log.txt 0 1073741824 B
for t in f2 f3 fh1; do echo "== $t's turns against sched45"; python3 -I $G/tools/turnchk45.py $R/emu_$t/log.txt | tail -n 3 | cut -c1-600; done
echo "== totals and heap"; for t in f2 f3 fh1 fh0; do echo "-- $t"; grep -a "^gl40 XP totals\|^F1 totals\|^bound totals\|^natcull: totals\|^nge totals\|^nge people totals\|^b43\|^nge converter\|headroom\|malloc can still\|^nat: PROBLEMS\|NAT PROBLEMS\|^memory (gl41)\|^picture heap (gl41)\|me picture loop (gl41)\|me picture loop: no thread\|textures refused\|me picture lines\|growth late\|the carve\|^gl45 \|^gl46 \|^gl47 \|XP check" $R/emu_$t/log.txt | cut -c1-600; done
python3 -I rd/mkpc47.py $R/emu_f2/log.txt $R/rd/rd47pc_f.py && python3 -I rd/rd47pc_f.py $R/emu_f2 > $R/rd/rd47pc_f2.out 2>&1; grep -n '^== \(END\|HASHES\|DIGESTS\|CONTENT\|SCHEDULE\|HEAP\|GL4\)' $R/rd/rd47pc_f2.out | cut -c1-300
echo "== rdbbox.py on f2's bbox.txt"; python3 -I $R/rd/rdbbox.py $R/emu_f2 > $R/rdbbox_f2.out 2>&1; echo "rdbbox rc $?" >> $R/rdbbox_f2.out; cat $R/rdbbox_f2.out | cut -c1-300
echo "fin47.sh: done $(date -u +%H:%M:%S)"
