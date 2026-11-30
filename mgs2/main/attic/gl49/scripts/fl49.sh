#!/bin/sh
# fl49.sh (gl49; attic/gl49/state.md): gl48's final link (build_gl48/fl48.sh) with build_gl49's objects (u49, mku49.sh) and gl48's order
# (build_gl46/ord/s2q, rl49.sh's default): a trial link psp_t with gl48's final pads (RO_PAD 0x17b9, ME_PRE 0x1b40, ME_PAD 0x1580, XL_PAD
# 0x210, END_PAD 0x1940); padfit42.py against gl45's final ELF as gl48's (.rodata, the .bss head, every .me_bss group at its offsets mod
# 0x2000, the image end); the final link psp with the fitted pads and the same link again as psp_b: the 10 files byte for byte;
# padfit on the final; sizes; every gl48 function at gl48's address (tools/addr49.py); rt_new49.sh (the model's I-misses on the real
# addresses, gl48's: deck 5,569,299, w01a 2,268,272); g4_49.sh psp (imports against gl48's).  psp_t and psp_b are left for a look.
R=/home/claude/main/build_gl49; cd $R || exit 1; T43=/home/claude/main/build_gl45/psp/MGS2T.elf
for d in psp psp_t psp_b; do [ -e $R/$d ] && { echo "fl49.sh: $R/$d exists"; exit 1; }; done
RO_PAD=0x17b9 ME_PRE=0x1b40 ME_PAD=0x1580 XL_PAD=0x210 END_PAD=0x1940 sh rl49.sh psp_t > $R/fl49_t.out 2>&1; echo "trial rc $?"; tail -n 4 $R/fl49_t.out | cut -c1-200
python3 -I /home/claude/main/build_gl42/tools/padfit42.py $R/psp_t/MGS2T.elf $R/u49 0x17b9 0x1b40 0x1580 0x210 0x1940 $T43 > $R/padfit49.out 2>&1 || { cat $R/padfit49.out; exit 1; }; cat $R/padfit49.out
RO=$(grep '^PADS: RO_PAD' $R/padfit49.out | awk '{ print $3 }'); L=$(grep '^ *ME_PRE ' $R/padfit49.out)
PRE=$(echo "$L" | awk '{ print $2 }'); MEP=$(echo "$L" | awk '{ print $4 }'); XLP=$(echo "$L" | awk '{ print $6 }'); END=$(echo "$L" | awk '{ print $8 }')
echo "fl49.sh: pads RO_PAD $RO ME_PRE $PRE ME_PAD $MEP XL_PAD $XLP END_PAD $END"
for v in "$RO" "$PRE" "$MEP" "$XLP" "$END"; do case $v in 0x*) ;; *) echo "fl49.sh: a pad not read: '$v'"; exit 1 ;; esac; done
for d in psp psp_b; do RO_PAD=$RO ME_PRE=$PRE ME_PAD=$MEP XL_PAD=$XLP END_PAD=$END sh rl49.sh $d > $R/fl49_$d.out 2>&1; echo "$d rc $?"; done
n=0; for f in MGS2T.elf EBOOT.PBP ovl_d00t.bin ovl_d01t.bin ovl_init.bin ovl_n_title.bin ovl_r_title.bin ovl_r_tnk0.bin ovl_w00a.bin ovl_w01a.bin; do
  cmp -s $R/psp/$f $R/psp_b/$f && n=$((n + 1)) || echo "fl49.sh: $f DIFFERS between psp and psp_b"; done; echo "fl49.sh: linked twice: $n of 10 files byte-equal"
python3 -I /home/claude/main/build_gl42/tools/padfit42.py $R/psp/MGS2T.elf $R/u49 $RO $PRE $MEP $XLP $END $T43 | tail -n 4
export PATH=/home/claude/pspsdk/pspdev/bin:$PATH; G48=/home/claude/main/build_gl48/psp/MGS2T.elf
psp-size $G48 $R/psp/MGS2T.elf; psp-nm $G48 | awk '$3 == "_end"'; psp-nm $R/psp/MGS2T.elf | awk '$3 == "_end"'
psp-readelf -l $R/psp/MGS2T.elf | grep -c LOAD | sed 's/^/LOAD segments: /'
python3 -I $R/tools/addr49.py $G48 $R/psp/MGS2T.elf $(for o in w00a w01a; do printf "%s %s " ${G48%/*}/ovl_$o.elf $R/psp/ovl_$o.elf; done)
echo "wraps resolved (fpg49.o's __wrap_ / __real_ in the ELF): $(psp-nm $R/psp/MGS2T.elf | grep -c ' __wrap_') wraps, undefined: $(psp-nm -u $R/psp/MGS2T.elf | grep -c '__wrap_\|__real_')"
psp-nm $R/psp/MGS2T.elf | grep -w 'P13bf78\|P13bf78_orig\|__wrap_rt_half_skip\|rt_half_skip\|__wrap_fx_thin_scan\|fx_thin_scan'
sh rt_new49.sh > $R/rt_new49.out 2>&1; cat $R/rt_new49.out | cut -c1-200
sh g4_49.sh $R/psp > $R/g4_49_psp.out 2>&1; cat $R/g4_49_psp.out | cut -c1-250
md5sum $R/psp/EBOOT.PBP; echo "fl49.sh: done $(date -u +%H:%M:%S)"
