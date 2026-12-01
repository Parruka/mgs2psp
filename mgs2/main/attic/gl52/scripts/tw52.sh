#!/bin/sh
# tw52.sh (gl52: tw51.sh with build_gl52 and t53)
# tw50.sh [folder] [tree] (gl50; attic/gl50/state.md): the x86 twin of gl50 in build_gl50/<folder, default tw>/x86, compiled from <tree,
# default /home/claude/t50>: every ge object, xlive_chk.o and boot_rt.o (boot_x86.c) from the tree (tw45.sh's flags), dry49_x86.o (tw49.sh),
# gen_nat.o = build_gl45/tw/x86/gen.o with P1214a0 P12e8b8 P12e790 P13bf78 made weak (tw49.sh), gen_s_w00a.o build_gl45's, the x19 units
# from build19/x86, gen_s_w01a.o from hr/tw/obj; linked as tw49.sh (--wrap=rt_half_skip,--wrap=fx_thin_scan).  One compile at a time, nice 19.
set -e
M=/home/claude/main; MG=/mnt/project-files/mgs2; T=${2:-/home/claude/t53}; G45=$M/build_gl45/tw/x86; O=$M/build19/x86; GV=$T/gen41/gen_vu.h
RT=$MG/third_party/ps2rc/ps2rc/iop/rt; AU=$MG/third_party/ps2rc/audio
X=$M/build_gl52/${1:-tw}/x86; mkdir -p $X; cd $X
UNITS="gen_dispatch gen_s_init gen_s_r_title gen_s_r_tnk0 gen_s_n_title gen_s_d00t gen_s_d01t"
IOPO="iop_main.o iop_rt.o iop_rt_libs.o iop_rt_ucontext.o jsifman.o cdbios.o spu2_lite.o"
cu() { o=$1; shift; { echo "cmd: gcc $*"; nice -n 19 gcc "$@" -o $o; } > cc_$o.log 2>&1; r=$?; echo "$o rc $r" >> cc_$o.log; [ $r = 0 ] || { tail -n 20 cc_$o.log; return 1; }; }
CF="-O1 -g0 -w -I$T/runtime -I$T/boot -fwrapv -fno-strict-aliasing -DGEN_MM_FAST -DGUEST_SPR0"
GF="-O2 -g0 -ffp-contract=off -Wall -Wextra -Wno-missing-field-initializers -DGU_SENT -DXL_CENSUS"
for f in ${ONLY:-xlive xlate gsfront xldig texconv texcache gelive gebatch xconv vu1conv gelist fxthin c1model c2model c3model xlme gsup chk rt dry}; do
  case $f in
  gsup) cu ge_gsup.o $GF -c $T/ge/gsup2.c ;;
  chk) cu xlive_chk.o -O2 -g0 -Wall -Wextra -DGU_SENT -DNAT_HOOK -c $T/boot/xlive_chk.c ;;
  rt) cu boot_rt.o $CF -DNAT_HOOK -DMGS2_XLIVE "-DMGS2_GEN_VU=\"$GV\"" -DVP_FAST -DVP_VFPU -I$RT -I$AU -DGUEST_SPLIT_RT -c $T/boot/boot_x86.c ;;
  dry) cu dry49_x86.o -O1 -g0 -Wall -c $T/boot/dry49_x86.c ;;
  *) cu ge_$f.o $GF -c $T/ge/$f.c ;;
  esac; done
[ -e gen_s_w00a.o ] || ln -s $G45/gen_s_w00a.o gen_s_w00a.o
OC=; for f in P1214a0 P12e8b8 P12e790 P13bf78; do
  a=$(nm $G45/gen.o | awk -v f=$f '$3 == f && $2 == "T" { print $1 }'); [ -n "$a" ] || { echo "tw50.sh: no $f in gen.o"; exit 1; }
  OC="$OC --add-symbol ${f}_orig=.text:0x$a,global,function --weaken-symbol $f"; done
[ -e gen_nat.o ] || objcopy $OC $G45/gen.o gen_nat.o
GEO="ge_xlive.o ge_xlate.o ge_gsfront.o ge_gsup.o ge_xldig.o ge_texconv.o ge_texcache.o ge_gelive.o ge_gebatch.o ge_xconv.o ge_vu1conv.o ge_gelist.o ge_fxthin.o ge_c1model.o ge_c2model.o ge_c3model.o ge_xlme.o"
nice -n 19 gcc -o boot boot_rt.o gen_nat.o gen_s_w00a.o $(for u in $UNITS; do printf "$O/%s.o " $u; done) /home/claude/hr/tw/obj/gen_s_w01a.o $(for u in $IOPO; do printf "$O/%s " $u; done) xlive_chk.o $GEO dry49_x86.o \
  -Wl,--wrap=rt_half_skip,--wrap=fx_thin_scan -lm > link.log 2>&1
echo "tw50.sh: boot link rc $?: $(md5sum boot)"; tail -n 5 link.log
