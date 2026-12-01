#!/bin/sh
# fl53m.sh (gl53; attic/gl53/state.md 6: gl52 fl52m.sh with build_gl53, p53, u53, ord53). fl52m.sh (gl51 M51 build; attic/gl51/state.md 8): build_gl50/fl50c.sh with gl51's objects (build_gl51/u52) through rl53m.sh in gl50's
# order (build_gl50/ord_c/s2): a trial link p53_t with gl50's final pads (RO_PAD 0x9a9, ME_PRE 0x1fc0, ME_PAD 0x1580, XL_PAD 0x210,
# END_PAD 0x540); padfit42.py against gl45's final ELF as gl46-gl50; the final link p53 with the fitted pads and the same link again as
# p53_b: the 10 files byte for byte; sizes against gl50's; the wraps; g4_50.sh (imports against gl50's).
R=/home/claude/main/build_gl53; G=/home/claude/main/build_gl50; cd $R || exit 1; T43=/home/claude/main/build_gl45/psp/MGS2T.elf
for d in p53 p53_t p53_b; do [ -e $R/$d ] && { echo "fl53m.sh: $R/$d exists"; exit 1; }; done
RO_PAD=0x3a9 ME_PRE=0x1d80 ME_PAD=0x1580 XL_PAD=0x1d0 END_PAD=0x540 sh rl53m.sh p53_t > $R/fl53m_t.out 2>&1; echo "trial rc $?"; tail -n 4 $R/fl53m_t.out | cut -c1-200
python3 -I /home/claude/main/build_gl42/tools/padfit42.py $R/p53_t/MGS2T.elf $R/u53 0x3a9 0x1d80 0x1580 0x1d0 0x540 $T43 > $R/padfit53m.out 2>&1 || { cat $R/padfit53m.out; exit 1; }; cat $R/padfit53m.out
RO=$(grep '^PADS: RO_PAD' $R/padfit53m.out | awk '{ print $3 }'); L=$(grep '^ *ME_PRE ' $R/padfit53m.out)
PRE=$(echo "$L" | awk '{ print $2 }'); MEP=$(echo "$L" | awk '{ print $4 }'); XLP=$(echo "$L" | awk '{ print $6 }'); END=$(echo "$L" | awk '{ print $8 }')
echo "fl53m.sh: pads RO_PAD $RO ME_PRE $PRE ME_PAD $MEP XL_PAD $XLP END_PAD $END"
for v in "$RO" "$PRE" "$MEP" "$XLP" "$END"; do case $v in 0x*) ;; *) echo "fl53m.sh: a pad not read: '$v'"; exit 1 ;; esac; done
for d in p53 p53_b; do RO_PAD=$RO ME_PRE=$PRE ME_PAD=$MEP XL_PAD=$XLP END_PAD=$END sh rl53m.sh $d > $R/fl53m_$d.out 2>&1; echo "$d rc $?"; done
n=0; for f in MGS2T.elf EBOOT.PBP ovl_d00t.bin ovl_d01t.bin ovl_init.bin ovl_n_title.bin ovl_r_title.bin ovl_r_tnk0.bin ovl_w00a.bin ovl_w01a.bin; do
  cmp -s $R/p53/$f $R/p53_b/$f && n=$((n + 1)) || echo "fl53m.sh: $f DIFFERS between p53 and p53_b"; done; echo "fl53m.sh: linked twice: $n of 10 files byte-equal"
python3 -I /home/claude/main/build_gl42/tools/padfit42.py $R/p53/MGS2T.elf $R/u53 $RO $PRE $MEP $XLP $END $T43 | tail -n 4
export PATH=/home/claude/pspsdk/pspdev/bin:$PATH
psp-size $G/psp/MGS2T.elf $R/p53/MGS2T.elf; for e in $G/psp/MGS2T.elf $R/p53/MGS2T.elf; do psp-nm $e | awk '$3 == "_end"'; done
psp-readelf -l $R/p53/MGS2T.elf | grep -c LOAD | sed 's/^/LOAD segments: /'
echo "wraps resolved: $(psp-nm $R/p53/MGS2T.elf | grep -c ' __wrap_') wraps, undefined: $(psp-nm -u $R/p53/MGS2T.elf | grep -c '__wrap_\|__real_')"
A=$G/psp sh $G/g4_50.sh $R/p53 > $R/g4_53m.out 2>&1; cat $R/g4_53m.out | cut -c1-250
md5sum $R/p53/EBOOT.PBP $G/psp/EBOOT.PBP; echo "fl53m.sh: done $(date -u +%H:%M:%S)"
