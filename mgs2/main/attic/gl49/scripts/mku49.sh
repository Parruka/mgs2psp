#!/bin/sh
# mku49.sh (gl49; attic/gl49/state.md): build_gl49/u49 = gl48's u objects (build_gl48/u, the PGO=use compile of t48) with gl49's changes:
#  1. main_psp.o compiled again with HARNESS_TITLE "MGS2 harness gl49" (gl48's u took psp.sh's default "gl46"; the unit has no profile;
#     its code must be gl48's word for word: checked below), through ns49.sh as gl48's command line;
#  2. fpg49.o (psp/fpg49.c: the freeze guards and the dry turns' wraps), -Os, -mno-check-zero-division, no -ffunction-sections, its
#     .rodata renamed .data.fpg49r;
#  3. gen.o: P13bf78 (the sea builder) made weak, P13bf78_orig added at its place (references checked: 1 call, 1 table word);
#  4. every object but fpg49.o: GCC's zero-division 'break 7' after each 'bne rt; div' turned into a nop (tools/nobrk49.py).
set -e
R=/home/claude/main/build_gl49; U=$R/u49; [ -e $U ] && { echo "mku49.sh: $U exists"; exit 1; }
export PATH=/home/claude/pspsdk/pspdev/bin:$PATH; SDK=/home/claude/pspsdk/pspdev/psp/sdk
cp -a /home/claude/main/build_gl48/u $U; cd $U
mv main_psp.o main_psp.o.gl48
BASEF="-O2 -G0 -w -fpermissive -fwrapv -fno-strict-aliasing -ffp-contract=off -fno-math-errno -ffixed-23 -D_PSP_FW_VERSION=600"
$R/ns49.sh sh -c "cd $U && psp-gcc $BASEF  -DMGS2_XL -DMGS2_GL -DPOOL_KB=512 -ffunction-sections -DGUEST_SPRSTATE -DOVL_SIZE=0x460000 '-DHARNESS_TITLE=\"MGS2 harness gl49\"' -I$SDK/include -I/home/claude/main/build_gl45/m/runtime -c /home/claude/main/build_gl45/m/psp/main_psp.c -o main_psp.o"
psp-objdump -d main_psp.o.gl48 | tail -n +4 > d48.txt; psp-objdump -d main_psp.o | tail -n +4 > d49.txt
cmp -s d48.txt d49.txt && echo "main_psp.o: code equal to gl48's" || { echo "main_psp.o: code DIFFERS from gl48's"; exit 1; }
psp-objdump -s -j .rodata.str1.4 main_psp.o.gl48 > s48.txt 2>/dev/null || true; psp-objdump -s -j .rodata.str1.4 main_psp.o > s49.txt 2>/dev/null || true
echo "main_psp.o: string section lines differing: $(diff s48.txt s49.txt | grep -c '^>')"; strings main_psp.o | grep 'MGS2 harness'
rm d48.txt d49.txt s48.txt s49.txt main_psp.o.gl48
psp-gcc $BASEF -Os -fno-merge-constants -mno-check-zero-division -I$SDK/include -I/home/claude/t49/ge -I/home/claude/t49/boot -c /home/claude/t49/psp/fpg49.c -o fpg49.o
psp-objcopy --rename-section .rodata=.data.fpg49r fpg49.o   # its constants beside .data: gl48's .rodata (and .data, with the pads) keep their offsets
echo "fpg49.o: $(psp-size fpg49.o | tail -n 1)"
f=P13bf78; sec=$(psp-objdump -t gen.o | awk -v f=$f '$NF == f { print $(NF-2) }'); val=$(psp-nm gen.o | awk -v f=$f '$3 == f && $2 == "T" { print $1 }')
refs="$(psp-objdump -r gen.o | awk -v f=$f '$3 == f { print $2 }' | sort | uniq -c | tr -s ' \n' ' ')"
[ "$refs" = " 1 R_MIPS_26 1 R_MIPS_32 " ] && [ -n "$sec" ] && [ -n "$val" ] || { echo "mku49.sh: gen.o's $f: '$sec' '$val' '$refs'"; exit 1; }
[ -z "$(psp-nm gen.o | awk '{ print $3 }' | grep "^$f\.")" ] || { echo "mku49.sh: a clone of $f"; exit 1; }
psp-objcopy --add-symbol ${f}_orig=$sec:0x$val,global,function --weaken-symbol $f gen.o
echo "gen.o: $f in $sec at 0x$val; references$refs; now: $(psp-nm gen.o | grep "$f" | tr '\n' ';')"
python3 -I $R/tools/nobrk49.py $(ls *.o | grep -v '^fpg49\.o$')
