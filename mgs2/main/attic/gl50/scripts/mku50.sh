#!/bin/sh
# mku50.sh (gl50; attic/gl50/state.md): build_gl50/u50n = the PGO=use compile build_gl50/u (rt50a.sh: gl50's own profile; psp.sh already
# made P1214a0 / P12e8b8 / P12e790 / P13bf78 weak with their _orig names, compiled fpg49.o without a profile, title gl50) with gl49's last
# step (mku49.sh 4): every object but fpg49.o: GCC's zero-division 'break 7' after each 'bne rt; div' turned into a nop (tools/nobrk49.py;
# every instruction keeps its address, so the traces of u hold for u50n).
set -e
R=/home/claude/main/build_gl50; U=$R/u50n; [ -e $U ] && { echo "mku50.sh: $U exists"; exit 1; }
export PATH=/home/claude/pspsdk/pspdev/bin:$PATH
cp -a $R/u $U; cd $U
strings main_psp.o | grep 'MGS2 harness'
psp-nm gen.o | grep -w 'P13bf78\|P13bf78_orig\|P1214a0\|P1214a0_orig' | tr '\n' ';'; echo
[ -f fpg49.o ] || { echo "mku50.sh: no fpg49.o in u"; exit 1; }
python3 -I $R/tools/nobrk49.py $(ls *.o | grep -v '^fpg49\.o$')
md5sum *.o > $R/u50n.md5; echo "mku50.sh: done $(ls *.o | wc -l) objects"
