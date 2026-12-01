#!/bin/sh
# mkx52.sh <ge name> ... (gl51): one ME-safe ge object again as mku51.sh makes it (gl50's command line and profile through ns51.sh,
# psp.sh's objcopy steps, nobrk49.py) into build_gl51/c51, then into u51 (u52.md5 rewritten); for a source changed after mku51.sh.
set -e
R=/home/claude/main/build_gl52; G=/home/claude/main/build_gl50; C=$R/c52; export PATH=/home/claude/pspsdk/pspdev/bin:$PATH
for f in "$@"; do o=ge_$f.o
  cmd=$(sed -n 's/^cmd: //p' $G/u/cc_$o.log); [ -n "$cmd" ] || { echo "mkx52.sh: no command for $o"; exit 1; }
  cp $G/gcda/ge_$f.gcda $C/ 2>/dev/null || true
  echo "cmd: $cmd" > $C/cc_$o.log; $R/ns52.sh sh -c "cd $C && $cmd" >> $C/cc_$o.log 2>&1 || { echo "mkx52.sh: $o failed"; tail -5 $C/cc_$o.log; exit 1; }
  cd $C; [ $f = me_rt ] || psp-objcopy --redefine-sym memcpy=me_memcpy --redefine-sym memset=me_memset --redefine-sym memcmp=me_memcmp $o
  psp-objcopy --rename-section .bss.h39=.me_bss.h39 --rename-section .bss=.me_bss --rename-section .data=.me_data $o
  python3 -I $G/tools/nobrk49.py $o; cp $o $R/u52/$o; echo "$o: $(psp-size $o | tail -1 | awk '{print $1}') text bytes (gl50 $(psp-size $G/u50n/$o | tail -1 | awk '{print $1}'))"
done
md5sum $R/u52/*.o > $R/u52.md5; echo "mkx52.sh: done"
