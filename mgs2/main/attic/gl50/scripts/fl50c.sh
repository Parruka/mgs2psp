#!/bin/sh
# fl50c.sh (gl50, state.md 6): fl50.sh with the corrected order (build_gl50/ord_c/s2, rt50c.sh) and rt_new50c.sh (lay_c lists).
# fl50.sh [order folder name, default s2] (gl50: build_gl49/fl49.sh with build_gl50's objects (u50n, mku50.sh) and gl50's new order
# (build_gl50/ord/s2, rt50b.sh)): a trial link psp_t with gl49's final pads (RO_PAD 0x1d59, ME_PRE 0xd00, ME_PAD 0x1580, XL_PAD 0x210,
# END_PAD 0x1940); padfit42.py against gl45's final ELF as gl46-gl49 (.rodata, the .bss head, every .me_bss group at its offsets mod
# 0x2000, the image end: the data where gl45-gl49 had it); the final link psp with the fitted pads and the same link again as psp_b: the 10
# files byte for byte; padfit on the final; sizes against gl49's; the wraps; rt_new50.sh (the model's I-misses on the real addresses);
# g4_50.sh psp (imports against gl49's).  psp_t and psp_b are left for a look.
R=/home/claude/main/build_gl50; O=${1:-s2}; OD=$R/ord_c; cd $R || exit 1; T43=/home/claude/main/build_gl45/psp/MGS2T.elf
for d in psp psp_t psp_b; do [ -e $R/$d ] && { echo "fl50c.sh: $R/$d exists"; exit 1; }; done
[ -d $OD/$O ] || { echo "fl50c.sh: no $OD/$O"; exit 1; }
RO_PAD=0x1d59 ME_PRE=0xd00 ME_PAD=0x1580 XL_PAD=0x210 END_PAD=0x1940 ORD=$OD/$O sh rl50.sh psp_t > $R/fl50_t.out 2>&1; echo "trial rc $?"; tail -n 4 $R/fl50_t.out | cut -c1-200
python3 -I /home/claude/main/build_gl42/tools/padfit42.py $R/psp_t/MGS2T.elf $R/u50n 0x1d59 0xd00 0x1580 0x210 0x1940 $T43 > $R/padfit50.out 2>&1 || { cat $R/padfit50.out; exit 1; }; cat $R/padfit50.out
RO=$(grep '^PADS: RO_PAD' $R/padfit50.out | awk '{ print $3 }'); L=$(grep '^ *ME_PRE ' $R/padfit50.out)
PRE=$(echo "$L" | awk '{ print $2 }'); MEP=$(echo "$L" | awk '{ print $4 }'); XLP=$(echo "$L" | awk '{ print $6 }'); END=$(echo "$L" | awk '{ print $8 }')
echo "fl50c.sh: pads RO_PAD $RO ME_PRE $PRE ME_PAD $MEP XL_PAD $XLP END_PAD $END"
for v in "$RO" "$PRE" "$MEP" "$XLP" "$END"; do case $v in 0x*) ;; *) echo "fl50c.sh: a pad not read: '$v'"; exit 1 ;; esac; done
for d in psp psp_b; do RO_PAD=$RO ME_PRE=$PRE ME_PAD=$MEP XL_PAD=$XLP END_PAD=$END ORD=$OD/$O sh rl50.sh $d > $R/fl50_$d.out 2>&1; echo "$d rc $?"; done
n=0; for f in MGS2T.elf EBOOT.PBP ovl_d00t.bin ovl_d01t.bin ovl_init.bin ovl_n_title.bin ovl_r_title.bin ovl_r_tnk0.bin ovl_w00a.bin ovl_w01a.bin; do
  cmp -s $R/psp/$f $R/psp_b/$f && n=$((n + 1)) || echo "fl50c.sh: $f DIFFERS between psp and psp_b"; done; echo "fl50c.sh: linked twice: $n of 10 files byte-equal"
python3 -I /home/claude/main/build_gl42/tools/padfit42.py $R/psp/MGS2T.elf $R/u50n $RO $PRE $MEP $XLP $END $T43 | tail -n 4
export PATH=/home/claude/pspsdk/pspdev/bin:$PATH; G49=/home/claude/main/build_gl49/psp/MGS2T.elf
psp-size $G49 $R/psp/MGS2T.elf; psp-nm $G49 | awk '$3 == "_end"'; psp-nm $R/psp/MGS2T.elf | awk '$3 == "_end"'
psp-readelf -l $R/psp/MGS2T.elf | grep -c LOAD | sed 's/^/LOAD segments: /'
echo "wraps resolved (fpg49.o's __wrap_ / __real_ in the ELF): $(psp-nm $R/psp/MGS2T.elf | grep -c ' __wrap_') wraps, undefined: $(psp-nm -u $R/psp/MGS2T.elf | grep -c '__wrap_\|__real_')"
psp-nm $R/psp/MGS2T.elf | grep -w 'P13bf78\|P13bf78_orig\|__wrap_rt_half_skip\|rt_half_skip\|__wrap_fx_thin_scan\|fx_thin_scan'
sh rt_new50c.sh > $R/rt_new50c.out 2>&1; cat $R/rt_new50c.out | cut -c1-200
sh g4_50.sh $R/psp > $R/g4_50_psp.out 2>&1; cat $R/g4_50_psp.out | cut -c1-250
md5sum $R/psp/EBOOT.PBP; echo "fl50c.sh: done $(date -u +%H:%M:%S)"
