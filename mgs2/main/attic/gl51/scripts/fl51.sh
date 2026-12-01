#!/bin/sh
# fl51.sh (gl51, attic/gl51/state.md 3): build_gl50/fl50c.sh for the refresh fix: gl50's objects (build_gl50/u50n) in gl49's order
# (build_gl46/ord/s2q) through rl51.sh: a trial link psp_t with gl49's final pads (RO_PAD 0x1d59, ME_PRE 0xd00, ME_PAD 0x1580, XL_PAD 0x210,
# END_PAD 0x1940); padfit42.py against gl45's final ELF as gl46-gl50; the final link psp with the fitted pads and the same link again as
# psp_b: the 10 files byte for byte; sizes against gl49's and gl50's; the wraps; g4_51.sh (imports against gl50's).
R=/home/claude/main/build_gl51; G=/home/claude/main/build_gl50; cd $R || exit 1; T43=/home/claude/main/build_gl45/psp/MGS2T.elf
for d in psp psp_t psp_b; do [ -e $R/$d ] && { echo "fl51.sh: $R/$d exists"; exit 1; }; done
RO_PAD=0x1d59 ME_PRE=0xd00 ME_PAD=0x1580 XL_PAD=0x210 END_PAD=0x1940 sh rl51.sh psp_t > $R/fl51_t.out 2>&1; echo "trial rc $?"; tail -n 4 $R/fl51_t.out | cut -c1-200
python3 -I /home/claude/main/build_gl42/tools/padfit42.py $R/psp_t/MGS2T.elf $G/u50n 0x1d59 0xd00 0x1580 0x210 0x1940 $T43 > $R/padfit51.out 2>&1 || { cat $R/padfit51.out; exit 1; }; cat $R/padfit51.out
RO=$(grep '^PADS: RO_PAD' $R/padfit51.out | awk '{ print $3 }'); L=$(grep '^ *ME_PRE ' $R/padfit51.out)
PRE=$(echo "$L" | awk '{ print $2 }'); MEP=$(echo "$L" | awk '{ print $4 }'); XLP=$(echo "$L" | awk '{ print $6 }'); END=$(echo "$L" | awk '{ print $8 }')
echo "fl51.sh: pads RO_PAD $RO ME_PRE $PRE ME_PAD $MEP XL_PAD $XLP END_PAD $END"
for v in "$RO" "$PRE" "$MEP" "$XLP" "$END"; do case $v in 0x*) ;; *) echo "fl51.sh: a pad not read: '$v'"; exit 1 ;; esac; done
for d in psp psp_b; do RO_PAD=$RO ME_PRE=$PRE ME_PAD=$MEP XL_PAD=$XLP END_PAD=$END sh rl51.sh $d > $R/fl51_$d.out 2>&1; echo "$d rc $?"; done
n=0; for f in MGS2T.elf EBOOT.PBP ovl_d00t.bin ovl_d01t.bin ovl_init.bin ovl_n_title.bin ovl_r_title.bin ovl_r_tnk0.bin ovl_w00a.bin ovl_w01a.bin; do
  cmp -s $R/psp/$f $R/psp_b/$f && n=$((n + 1)) || echo "fl51.sh: $f DIFFERS between psp and psp_b"; done; echo "fl51.sh: linked twice: $n of 10 files byte-equal"
python3 -I /home/claude/main/build_gl42/tools/padfit42.py $R/psp/MGS2T.elf $G/u50n $RO $PRE $MEP $XLP $END $T43 | tail -n 4
export PATH=/home/claude/pspsdk/pspdev/bin:$PATH; G49=/home/claude/main/build_gl49/psp/MGS2T.elf
psp-size $G49 $G/psp/MGS2T.elf $R/psp/MGS2T.elf; for e in $G49 $G/psp/MGS2T.elf $R/psp/MGS2T.elf; do psp-nm $e | awk '$3 == "_end"'; done
psp-readelf -l $R/psp/MGS2T.elf | grep -c LOAD | sed 's/^/LOAD segments: /'
echo "wraps resolved (fpg49.o's __wrap_ / __real_ in the ELF): $(psp-nm $R/psp/MGS2T.elf | grep -c ' __wrap_') wraps, undefined: $(psp-nm -u $R/psp/MGS2T.elf | grep -c '__wrap_\|__real_')"
for o in $G/u50n/*.o; do b=$(basename $o); case $b in ovl_hdr_*) continue ;; esac; [ -e $R/psp/$b ] && ! cmp -s $o $R/psp/$b && echo "fl51.sh: object $b differs from u50n's"; done; echo "fl51.sh: objects checked against u50n"
A=$G/psp sh $G/g4_50.sh $R/psp > $R/g4_51_psp.out 2>&1; cat $R/g4_51_psp.out | cut -c1-250
md5sum $R/psp/EBOOT.PBP $G/psp/EBOOT.PBP; echo "fl51.sh: done $(date -u +%H:%M:%S)"
