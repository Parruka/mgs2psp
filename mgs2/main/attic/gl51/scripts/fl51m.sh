#!/bin/sh
# fl51m.sh (gl51 M51 build; attic/gl51/state.md 8): build_gl50/fl50c.sh with gl51's objects (build_gl51/u51) through rl51m.sh in gl50's
# order (build_gl50/ord_c/s2): a trial link p51_t with gl50's final pads (RO_PAD 0x9a9, ME_PRE 0x1fc0, ME_PAD 0x1580, XL_PAD 0x210,
# END_PAD 0x540); padfit42.py against gl45's final ELF as gl46-gl50; the final link p51 with the fitted pads and the same link again as
# p51_b: the 10 files byte for byte; sizes against gl50's; the wraps; g4_50.sh (imports against gl50's).
R=/home/claude/main/build_gl51; G=/home/claude/main/build_gl50; cd $R || exit 1; T43=/home/claude/main/build_gl45/psp/MGS2T.elf
for d in p51 p51_t p51_b; do [ -e $R/$d ] && { echo "fl51m.sh: $R/$d exists"; exit 1; }; done
RO_PAD=0x9a9 ME_PRE=0x1fc0 ME_PAD=0x1580 XL_PAD=0x210 END_PAD=0x540 sh rl51m.sh p51_t > $R/fl51m_t.out 2>&1; echo "trial rc $?"; tail -n 4 $R/fl51m_t.out | cut -c1-200
python3 -I /home/claude/main/build_gl42/tools/padfit42.py $R/p51_t/MGS2T.elf $R/u51 0x9a9 0x1fc0 0x1580 0x210 0x540 $T43 > $R/padfit51m.out 2>&1 || { cat $R/padfit51m.out; exit 1; }; cat $R/padfit51m.out
RO=$(grep '^PADS: RO_PAD' $R/padfit51m.out | awk '{ print $3 }'); L=$(grep '^ *ME_PRE ' $R/padfit51m.out)
PRE=$(echo "$L" | awk '{ print $2 }'); MEP=$(echo "$L" | awk '{ print $4 }'); XLP=$(echo "$L" | awk '{ print $6 }'); END=$(echo "$L" | awk '{ print $8 }')
echo "fl51m.sh: pads RO_PAD $RO ME_PRE $PRE ME_PAD $MEP XL_PAD $XLP END_PAD $END"
for v in "$RO" "$PRE" "$MEP" "$XLP" "$END"; do case $v in 0x*) ;; *) echo "fl51m.sh: a pad not read: '$v'"; exit 1 ;; esac; done
for d in p51 p51_b; do RO_PAD=$RO ME_PRE=$PRE ME_PAD=$MEP XL_PAD=$XLP END_PAD=$END sh rl51m.sh $d > $R/fl51m_$d.out 2>&1; echo "$d rc $?"; done
n=0; for f in MGS2T.elf EBOOT.PBP ovl_d00t.bin ovl_d01t.bin ovl_init.bin ovl_n_title.bin ovl_r_title.bin ovl_r_tnk0.bin ovl_w00a.bin ovl_w01a.bin; do
  cmp -s $R/p51/$f $R/p51_b/$f && n=$((n + 1)) || echo "fl51m.sh: $f DIFFERS between p51 and p51_b"; done; echo "fl51m.sh: linked twice: $n of 10 files byte-equal"
python3 -I /home/claude/main/build_gl42/tools/padfit42.py $R/p51/MGS2T.elf $R/u51 $RO $PRE $MEP $XLP $END $T43 | tail -n 4
export PATH=/home/claude/pspsdk/pspdev/bin:$PATH
psp-size $G/psp/MGS2T.elf $R/p51/MGS2T.elf; for e in $G/psp/MGS2T.elf $R/p51/MGS2T.elf; do psp-nm $e | awk '$3 == "_end"'; done
psp-readelf -l $R/p51/MGS2T.elf | grep -c LOAD | sed 's/^/LOAD segments: /'
echo "wraps resolved: $(psp-nm $R/p51/MGS2T.elf | grep -c ' __wrap_') wraps, undefined: $(psp-nm -u $R/p51/MGS2T.elf | grep -c '__wrap_\|__real_')"
A=$G/psp sh $G/g4_50.sh $R/p51 > $R/g4_51m.out 2>&1; cat $R/g4_51m.out | cut -c1-250
md5sum $R/p51/EBOOT.PBP $G/psp/EBOOT.PBP; echo "fl51m.sh: done $(date -u +%H:%M:%S)"
