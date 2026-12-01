#!/bin/sh
# pwchk53.sh <dir> (gl53; attic/gl53/state.md 6): the changed ge objects compiled again from t54 (through ns53.sh, gl50's profile, gl50's
# command lines with the profile warnings on) into <dir>; then, against gl52's same compile (scratchpad pw52, ns52.sh / t53): the functions
# that LOST gl50's profile in gl53 but not in gl52, and the .text sections of gl52's objects missing in gl53's (IPA changes: clones, inlining).
set -e
S=$1; P=/tmp/claude-0/-home-claude/a7d20bd4-7c06-5849-bdd4-c955873f09a9/scratchpad/pw52
mkdir -p $S; cp /home/claude/main/build_gl50/gcda/*.gcda $S/; export PATH=/home/claude/pspsdk/pspdev/bin:$PATH
for o in ${OBJS:-ge_gelive ge_gsup2 ge_texcache ge_vu1conv ge_xconv ge_xlate ge_xlme xl_psp}; do
  cmd=$(sed -n 's/^cmd: //p' /home/claude/main/build_gl50/u/cc_$o.o.log | sed -e 's/ -w / /' -e 's/-Wno-missing-profile/-Wmissing-profile/' -e 's/-Wno-error=coverage-mismatch/-Wcoverage-mismatch -Wno-error=coverage-mismatch -Wno-error=missing-profile/')
  /home/claude/main/build_gl53/ns53.sh sh -c "cd $S && $cmd" > $S/w_$o.txt 2>&1 || { echo "$o: compile failed"; tail -3 $S/w_$o.txt; exit 1; }
  f() { grep 'control flow checksum\|number of counters\|control flow of function' $1 | sed -e "s/.*function '\([^']*\)'.*/\1/" | sort -u; }
  f $P/w_$o.txt > $S/l52_$o.txt; f $S/w_$o.txt > $S/l53_$o.txt
  psp-objdump -h $P/$o.o | awk '$2 ~ /^\.text/ {print $2}' | sort > $S/s52_$o.txt
  psp-objdump -h $S/$o.o | awk '$2 ~ /^\.text/ {print $2}' | sort > $S/s53_$o.txt
  echo "$o: lost NEW: $(comm -13 $S/l52_$o.txt $S/l53_$o.txt | tr '\n' ' ')| gl52 sections gone: $(comm -23 $S/s52_$o.txt $S/s53_$o.txt | tr '\n' ' ')"
done
