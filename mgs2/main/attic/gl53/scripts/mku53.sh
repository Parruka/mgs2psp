#!/bin/sh
# mku53.sh (gl53; attic/gl53/state.md: gl52 mku52.sh with build_gl53, u53, c53, ns53.sh, tree t54, title gl53). mku52.sh (gl51; attic/gl51/state.md): build_gl51/u51 = build_gl50/u50n (gl50's objects after nobrk49.py) with gl51's objects:
#  1. every ME-safe ge object, ge_fxthin.o and xl_psp.o compiled again from /home/claude/t52 with gl50's own command lines
#     (build_gl50/u/cc_*.log) in build_gl51/c51, through ns51.sh (build_gl50/m shows build_gl51/m52 -> t52, so the profile ids, which hash
#     the source path, are gl50's) with gl50's profile (build_gl50/gcda copied in), then psp.sh's objcopy steps and nobrk49.py;
#  2. main_psp.o compiled again with HARNESS_TITLE "MGS2 harness gl51" (no profile; its code must equal gl50's);
#  3. an object byte-equal to u50n's stays gl50's; the others replace u50n's.  A list: c51/changed.txt.
set -e
R=/home/claude/main/build_gl53; G=/home/claude/main/build_gl50; U=$R/u53; C=$R/c53
[ -e $U ] && { echo "mku53.sh: $U exists"; exit 1; }; [ -e $C ] && { echo "mku53.sh: $C exists"; exit 1; }
export PATH=/home/claude/pspsdk/pspdev/bin:$PATH
mkdir -p $C; cp $G/gcda/*.gcda $C/
ME="xlive xlate gsfront texconv texcache gelive gebatch xconv vu1conv gelist gsup2 xlme xme me_rt"
for o in $(for f in $ME xme_me fxthin; do echo ge_$f.o; done) xl_psp.o main_psp.o; do
  cmd=$(sed -n 's/^cmd: //p' $G/u/cc_$o.log); [ -n "$cmd" ] || { echo "mku53.sh: no command for $o"; exit 1; }
  [ $o = main_psp.o ] && cmd=$(echo "$cmd" | sed 's/-DHARNESS_TITLE="MGS2 harness gl50"/-DHARNESS_TITLE="MGS2 harness gl53"/')
  echo "cmd: $cmd" > $C/cc_$o.log
  $R/ns53.sh sh -c "cd $C && $cmd" >> $C/cc_$o.log 2>&1 || { echo "mku53.sh: $o failed"; tail -5 $C/cc_$o.log; exit 1; }
done
cd $C
for f in $ME; do
  [ $f = me_rt ] || psp-objcopy --redefine-sym memcpy=me_memcpy --redefine-sym memset=me_memset --redefine-sym memcmp=me_memcmp ge_$f.o
  psp-objcopy --rename-section .bss.h39=.me_bss.h39 --rename-section .bss=.me_bss --rename-section .data=.me_data ge_$f.o
done
psp-objcopy --redefine-sym memcpy=me_memcpy --redefine-sym memset=me_memset --redefine-sym memcmp=me_memcmp ge_xme_me.o
psp-objcopy --rename-section .bss=.me_bss --rename-section .data=.me_data ge_xme_me.o
psp-objcopy --rename-section .bss.me=.me_bss xl_psp.o
python3 -I $G/tools/nobrk49.py *.o
strings main_psp.o | grep 'MGS2 harness'
psp-objdump -d $G/u50n/main_psp.o | tail -n +4 > d50.txt; psp-objdump -d main_psp.o | tail -n +4 > d53.txt
cmp -s d50.txt d53.txt && echo "main_psp.o: code equal to gl50's" || { echo "main_psp.o: code DIFFERS from gl50's"; exit 1; }
rm d50.txt d53.txt
: > changed.txt
for o in *.o; do
  if cmp -s $o $G/u50n/$o; then echo "$o: byte-equal to gl50's (kept)"; else echo "$o" >> changed.txt; echo "$o: differs from gl50's: $(psp-size $o | tail -1 | awk '{print $1}') text bytes, gl50 $(psp-size $G/u50n/$o | tail -1 | awk '{print $1}')"; fi
done
grep -h "coverage\|profile" cc_*.log | sort | uniq -c | head -20
cp -a $G/u50n $U
for o in $(cat changed.txt); do cp $o $U/$o; done
md5sum $U/*.o > $R/u53.md5; echo "mku53.sh: done; replaced: $(tr '\n' ' ' < changed.txt)"
