#!/bin/sh
# chain45d.sh (gl45): chain45c.sh's second half again with the order folder ord/s2p (tools/padbb45.py: ord/s2 plus a gap of each
# bbox.o function's size at its listed place, so the listed functions sit where the search placed them; the first final link with
# ord/s2 is recorded in first_link/).  fl45.sh s2p (trial link, padfit, final link twice, rt_new45, g4_45), gate (10 of 10 files
# byte-equal, the ME checks PASS, imports 0 differences), then at once: fin45.sh (the package pk_f45 and its four emulator runs, one at
# a time) and beside it two streams of the cost model on psp (model45.sh: r1 r2 r3 g | d1 d2 d3 d4).  Stops at the first failed gate.
R=/home/claude/main/build_gl45; cd $R || exit 1
sh fl45.sh s2p > fl45.out 2>&1; echo "chain45d: fl45.sh rc $? $(date -u +%H:%M:%S)"
grep -q 'linked twice: 10 of 10 files byte-equal' fl45.out || { echo "chain45d: the two links differ or fl45.sh stopped"; tail -n 5 fl45.out; exit 1; }
for c in xme_me_chk xme_rest_chk mesec_chk me_call_chk; do grep -q "$c.*PASS" g4_45_psp.out || { echo "chain45d: $c not PASS"; exit 1; }; done
grep -q 'differences: 0' g4_45_psp.out || { echo "chain45d: imports differ from gl44's"; exit 1; }
echo "chain45d: fl45 gates ok; EBOOT $(md5sum < psp/EBOOT.PBP | cut -c1-32) $(date -u +%H:%M:%S)"
sh model45.sh $R/psp r1 r2 r3 g > model45_fa.out 2>&1 &
sh model45.sh $R/psp d1 d2 d3 d4 > model45_fb.out 2>&1 &
sh fin45.sh > fin45.out 2>&1; echo "chain45d: fin45.sh done $(date -u +%H:%M:%S)"
wait; echo "chain45d: model streams done $(date -u +%H:%M:%S)"
