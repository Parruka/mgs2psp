#!/bin/sh
# chain45c.sh (gl45): after chain45r.sh's order search: gate (rt45b.sh rc 0, s2's 8 guard windows "under" their caps in lay/ls_s2.out),
# fl45.sh s2 (trial link, padfit, final link twice, rt_new45, g4_45), gate (10 of 10 files byte-equal, the ME checks PASS), then at
# once: fin45.sh (the package pk_f45 and its four emulator runs, one at a time) and beside it two streams of the cost model on psp
# (model45.sh: r1 r2 r3 g | d1 d2 d3 d4; counts, not times: running side by side does not change them).  Stops at the first failed gate.
R=/home/claude/main/build_gl45; cd $R || exit 1
until grep -q 'chain45: rt45b.sh rc' chain45.out; do sleep 30; done
grep -q 'chain45: rt45b.sh rc 0' chain45.out && grep -q 'rt45b.sh: done' rt45b.out || { echo "chain45c: rt45b.sh failed"; exit 1; }
n=$(grep -c '^bind: .* under$' lay/ls_s2.out); m=$(grep -c '^bind: ' lay/ls_s2.out)
echo "chain45c: s2 guard windows under their caps: $n of $m $(date -u +%H:%M:%S)"; [ "$n" = 8 ] && [ "$m" = 8 ] || exit 1
sh fl45.sh s2 > fl45.out 2>&1; echo "chain45c: fl45.sh rc $? $(date -u +%H:%M:%S)"
grep -q 'linked twice: 10 of 10 files byte-equal' fl45.out || { echo "chain45c: the two links differ or fl45.sh stopped"; tail -n 5 fl45.out; exit 1; }
for c in xme_me_chk xme_rest_chk mesec_chk me_call_chk; do grep -q "$c.*PASS" g4_45_psp.out || { echo "chain45c: $c not PASS"; exit 1; }; done
grep -q 'differences: 0' g4_45_psp.out || { echo "chain45c: imports differ from gl44's"; exit 1; }
echo "chain45c: fl45 gates ok; EBOOT $(md5sum < psp/EBOOT.PBP | cut -c1-32) $(date -u +%H:%M:%S)"
sh model45.sh $R/psp r1 r2 r3 g > model45_fa.out 2>&1 &
sh model45.sh $R/psp d1 d2 d3 d4 > model45_fb.out 2>&1 &
sh fin45.sh > fin45.out 2>&1; echo "chain45c: fin45.sh done $(date -u +%H:%M:%S)"
wait; echo "chain45c: model streams done $(date -u +%H:%M:%S)"
