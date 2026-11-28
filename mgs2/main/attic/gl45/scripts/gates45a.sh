#!/bin/sh
# gates45a.sh [pkg, default pk_n45] [build folder, default n45] [tag, default n1] (gl45's gates on a package, the no-PGO build first):
# the imports against gl44's final build (g4_45.sh); the emulator, loop apart, with the package's cfg against the package's hashref
# (gl45's own, the twin's sch arm) and its content against the twin's sch arm (tools/k0cmp45.py); the turn check (tools/turnchk45.py);
# the heap lines, the textures refused, the XP check; rdbbox.py on bbox.txt; the PC reader made from this run (rd/mkpc45.py) and run on it.
# The game folder is deleted after use (a .ppsspp tree, literal path).
R=/home/claude/main/build_gl45; cd $R || exit 1; K=${1:-pk_n45}; F=${2:-n45}; T=${3:-n1}
sh g4_45.sh $R/$F > $R/g4_45_$T.out 2>&1; cat $R/g4_45_$T.out | cut -c1-300
PKG=$R/$K sh em45.sh $T > $R/em_$T.out 2>&1
case $T in n1|n2|f2|f3) [ -d "/home/claude/main/build_gl45/ms/em_$T/.ppsspp" ] && rm -rf "/home/claude/main/build_gl45/ms/em_$T" ;; esac
ls $R/ms 2>/dev/null
echo "== em_$T"; cat $R/em_$T.out | cut -c1-200
echo "-- content and digests by kind against the twin's sch arm"; python3 -I $R/tools/k0cmp45.py $R/tw/x86/out_sch.log.gz $R/emu_$T/log.txt
echo "-- the turn check"; python3 -I $R/tools/turnchk45.py $R/emu_$T/log.txt | tail -n 4 | cut -c1-600
echo "-- heap, textures, XP check"; grep -a "^memory (gl41)\|^picture heap (gl41)\|textures refused\|malloc can still\|headroom\|me picture loop (gl41)\|me picture loop: no thread\|^nat: PROBLEMS\|NAT PROBLEMS\|XP check\|^gl40 XP totals" $R/emu_$T/log.txt | cut -c1-500 | tail -n 14
echo "== rdbbox.py on bbox.txt"; python3 -I $R/rd/rdbbox.py $R/emu_$T > $R/rdbbox_$T.out 2>&1; echo "rdbbox rc $?" >> $R/rdbbox_$T.out; cat $R/rdbbox_$T.out | cut -c1-300 | tail -n 12
echo "== the PC reader"; python3 -I $R/rd/mkpc45.py $R/emu_$T/log.txt $R/rd/rd45pc_$T.py && python3 -I $R/rd/rd45pc_$T.py $R/emu_$T > $R/rd/rd45pc_$T.out 2>&1; echo "rd45pc rc $?"
grep -a "^== HASHES\|^== DIGESTS\|^== CONTENT\|^== SCHEDULE CHECK\|as the emulator" $R/rd/rd45pc_$T.out | cut -c1-400
echo "gates45a.sh: done $(date -u +%H:%M:%S)"
