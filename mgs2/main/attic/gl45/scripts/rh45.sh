#!/bin/sh
# rh45.sh (gl45): the READ-HASH twin for cuts 2 and 3 (build_gl43/rh43.sh's method, as build_gl44/rh44.sh): every unit with -DGEN_DG_TRACE.
# gen.o is compiled HERE from t45 with -DGEN_LITE (cut 3's entry test in 0x120860, 0x13bf78, 0x12d910; P1214a0, P12e8b8, P12e790 weakened
# behind their wrappers as tw45.sh), w00a from gen44/wpl with -DNAT_IN_TRACE (gl44's way: the natives run in a trace build) and boot_rt from
# t45's boot_x86.c; the other stages and the dispatcher are gl43's trace objects (build_gl43/rh/x86: no gl45 text in them), the ge objects
# build_gl45/tw's.  Into build_gl45/rh/x86; nice 19.
set -e
M=/home/claude/main; MG=/mnt/project-files/mgs2; T=/home/claude/t45; X=$M/build_gl45/rh/x86; O=$M/build_gl40/x19/x86; G=$M/gen; GV=$T/gen41/gen_vu.h
H43=$M/build_gl43/rh/x86; RT=$MG/third_party/ps2rc/ps2rc/iop/rt; AU=$MG/third_party/ps2rc/audio
mkdir -p $X; cd $X
IOPO="iop_main.o iop_rt.o iop_rt_libs.o iop_rt_ucontext.o jsifman.o cdbios.o spu2_lite.o"
cu() { o=$1; shift; s=$(date +%s); { echo "cmd: gcc $*"; nice -n 19 gcc "$@" -o $o; } > cc_$o.log 2>&1; r=$?; echo "$o rc $r $(( $(date +%s) - s )) s" >> cc_$o.log; tail -n 1 cc_$o.log; return $r; }
CF="-O1 -g0 -w -I$T/runtime -I$T/boot -fwrapv -fno-strict-aliasing -DGEN_MM_FAST -DGUEST_SPR0 -DGEN_DG_TRACE"
for o in gen_dispatch.o gen_s_init.o gen_s_r_title.o gen_s_r_tnk0.o gen_s_n_title.o gen_s_d00t.o gen_s_d01t.o gen_s_w01a.o; do cp $H43/$o .; done
for f in $M/build_gl45/tw/x86/ge_*.o $M/build_gl45/tw/x86/xlive_chk.o; do cp $f .; done
cu gen.o $CF -DGEN_LITE "-DGEN=\"$G/wh/gen_elf.h\"" -c $T/boot/gen.c &
cu gen_s_w00a.o $CF -DNAT_IN_TRACE "-DSTAGE_GEN=\"$M/gen44/wpl/gen_s_w00a.h\"" -c $T/boot/gen_stage.c &
cu boot_rt.o $CF -DNAT_HOOK -DMGS2_XLIVE "-DMGS2_GEN_VU=\"$GV\"" -DVP_FAST -DVP_VFPU -I$RT -I$AU -DGUEST_SPLIT_RT -c $T/boot/boot_x86.c &
wait
for o in gen.o gen_s_w00a.o boot_rt.o; do tail -n 1 cc_$o.log | grep -q ' rc 0 ' || { echo "rh45.sh: $o did not compile"; exit 1; }; done
OC=; for f in P1214a0 P12e8b8 P12e790; do
  a=$(nm gen.o | awk -v f=$f '$3 == f && $2 == "T" { print $1 }'); [ -n "$a" ] || { echo "rh45.sh: no $f in gen.o"; exit 1; }
  OC="$OC --add-symbol ${f}_orig=.text:0x$a,global,function --weaken-symbol $f"; done
objcopy $OC gen.o gen_nat.o
nice -n 19 gcc -o boot boot_rt.o gen_nat.o gen_dispatch.o gen_s_init.o gen_s_r_title.o gen_s_r_tnk0.o gen_s_n_title.o gen_s_d00t.o gen_s_d01t.o gen_s_w00a.o gen_s_w01a.o \
  $(for u in $IOPO; do printf "$O/%s " $u; done) xlive_chk.o ge_*.o -lm > link.log 2>&1
echo "boot link rc $?"; tail -n 20 link.log; md5sum *.o > objs.md5
