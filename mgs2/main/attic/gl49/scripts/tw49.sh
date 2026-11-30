#!/bin/sh
# tw49.sh [ctl] (gl49; attic/gl49/state.md): the x86 twin of gl49 in build_gl49/tw/x86 (or tw_ctl/x86 with 'ctl': gl48's tw2 link redone
# from the same objects, which must give build_gl48/tw2/x86/boot byte for byte, 55e940e1, the proof that this link line is gl48's).
# gl49's twin: gl48's tw2 objects (build_gl45/tw/x86's, xlive_chk.o from t48 = t49's, the x19 units from build19/x86, gen_s_w01a.o from
# hr/tw/obj) with: boot_rt.o compiled here from t49/boot/boot_x86.c (ee_poke takes 32 entries; nothing else changed), gen_nat.o =
# build_gl45/tw/x86/gen.o with P13bf78 made weak beside P1214a0 / P12e8b8 / P12e790 (P13bf78_orig at its place: boot/dry49.h's sea
# wrapper), and dry49_x86.o (boot/dry49.h), linked with --wrap=rt_half_skip,--wrap=fx_thin_scan.
set -e
M=/home/claude/main; MG=/mnt/project-files/mgs2; T=/home/claude/t49; G45=$M/build_gl45/tw/x86; O=$M/build19/x86; GV=$T/gen41/gen_vu.h
RT=$MG/third_party/ps2rc/ps2rc/iop/rt; AU=$MG/third_party/ps2rc/audio
K=${1:-tw}; X=$M/build_gl49/$K/x86; mkdir -p $X; cd $X
UNITS="gen_dispatch gen_s_init gen_s_r_title gen_s_r_tnk0 gen_s_n_title gen_s_d00t gen_s_d01t"
IOPO="iop_main.o iop_rt.o iop_rt_libs.o iop_rt_ucontext.o jsifman.o cdbios.o spu2_lite.o"
GEO="ge_xlive.o ge_xlate.o ge_gsfront.o ge_gsup.o ge_xldig.o ge_texconv.o ge_texcache.o ge_gelive.o ge_gebatch.o ge_xconv.o ge_vu1conv.o ge_gelist.o ge_fxthin.o ge_c1model.o ge_c2model.o ge_c3model.o ge_xlme.o"
for o in $GEO gen_s_w00a.o; do [ -e $o ] || ln -s $G45/$o $o; done
[ -e xlive_chk.o ] || ln -s $M/build_gl48/tw2/x86/xlive_chk.o xlive_chk.o
if [ "$K" = tw_ctl ]; then
  for o in boot_rt.o gen_nat.o; do [ -e $o ] || ln -s $G45/$o $o; done
  nice -n 19 gcc -o boot boot_rt.o gen_nat.o gen_s_w00a.o $(for u in $UNITS; do printf "$O/%s.o " $u; done) /home/claude/hr/tw/obj/gen_s_w01a.o $(for u in $IOPO; do printf "$O/%s " $u; done) xlive_chk.o $GEO -lm > link.log 2>&1
  echo "ctl link rc $?: $(md5sum boot)"; exit 0
fi
CF="-O1 -g0 -w -I$T/runtime -I$T/boot -fwrapv -fno-strict-aliasing -DGEN_MM_FAST -DGUEST_SPR0"
{ echo "cmd: gcc boot_rt.o"; nice -n 19 gcc $CF -DNAT_HOOK -DMGS2_XLIVE "-DMGS2_GEN_VU=\"$GV\"" -DVP_FAST -DVP_VFPU -I$RT -I$AU -DGUEST_SPLIT_RT -c $T/boot/boot_x86.c -o boot_rt.o; } > cc_boot_rt.o.log 2>&1; echo "boot_rt.o rc $?"
gcc -O1 -g0 -Wall -c $T/boot/dry49_x86.c -o dry49_x86.o > cc_dry49.log 2>&1; echo "dry49_x86.o rc $?"
OC=; for f in P1214a0 P12e8b8 P12e790 P13bf78; do
  a=$(nm $G45/gen.o | awk -v f=$f '$3 == f && $2 == "T" { print $1 }'); [ -n "$a" ] || { echo "tw49.sh: no $f in gen.o"; exit 1; }
  OC="$OC --add-symbol ${f}_orig=.text:0x$a,global,function --weaken-symbol $f"; done
objcopy $OC $G45/gen.o gen_nat.o
echo "gen_nat.o: $(nm gen_nat.o | grep 'P1214a0\|P12e8b8\|P12e790\|P13bf78' | tr '\n' ';')"
echo "P13bf78 references in gen.o: $(objdump -r $G45/gen.o | awk '$3 ~ /^P13bf78/ { print $2 }' | sort | uniq -c | tr -s ' \n' ' ')"
nice -n 19 gcc -o boot boot_rt.o gen_nat.o gen_s_w00a.o $(for u in $UNITS; do printf "$O/%s.o " $u; done) /home/claude/hr/tw/obj/gen_s_w01a.o $(for u in $IOPO; do printf "$O/%s " $u; done) xlive_chk.o $GEO dry49_x86.o \
  -Wl,--wrap=rt_half_skip,--wrap=fx_thin_scan -lm > link.log 2>&1
echo "boot link rc $?: $(md5sum boot)"; tail -n 5 link.log
