#!/bin/sh
# fin49e.sh (gl49: build_gl48/fin48e.sh with build_gl49, the twin tw (tw49.sh) and gl49's split): the emulator runs of fin49d.sh ab against
# the references: hash lines to vb 30,500 against gl48's (hashref_gl48; fh0: the twin's h049 = gl48's h048s there), after it against the
# twin's sch49 (f2 f3 fh1) / h049 (fh0); every hash / picture / content line to vb 30,500 against gl48's own emulator run of the same kind;
# digests by kind against the twin's sch49 (f2, f3) and sch49d (fh1: every frame, the dry and half-rate turns too); fh1 against fh0;
# turnchk49; the pokes; the dry49 lines against the twin's totals; fpu49 / div49 / endtest; totals and heap; rd49pc on f2; rdbbox on f2.
R=/home/claude/main/build_gl49; cd $R || exit 1; T=$R/tw/x86; G48=/home/claude/main/build_gl48/cfg/hashref_gl48.txt
for t in f2 f3 fh1 fh0; do echo "== em_$t"; cat $R/em_$t.out | cut -c1-200; md5sum $R/emu_$t/log.txt | cut -c1-8; done
echo "== hash lines to vb 30,500 against gl48's reference (fh0: the twin's h049), after it against the twin's sch49 / h049 arm"
for t in f2 f3 fh1 fh0; do python3 -I -c "
import re, sys
t, lg, r0, r1 = sys.argv[1:]
def ref(p): return {int(l.split()[0]): l.split()[1] for l in open(p) if l.strip()}
A = ref(r0); B = ref(r1); H = [(int(m.group(1)), m.group(2)) for m in (re.match(r'hash: vb (\d+) ee ([0-9a-f]+)', l) for l in open(lg, errors='replace')) if m]
pre = [(v, h) for v, h in H if v <= 30500]; post = [(v, h) for v, h in H if v > 30500]
print('  %s: %d lines to 30,500, %d differ from %s; %d after, %d differ from %s; last vb %d' % (t, len(pre), sum(1 for v, h in pre if A.get(v) != h), r0.split('/')[-1], len(post),
      sum(1 for v, h in post if B.get(v) != h), r1.split('/')[-1], H[-1][0] if H else -1))
" $t $R/emu_$t/log.txt $( [ $t = fh0 ] && echo $T/hashref_h049.txt $T/hashref_h049.txt || echo $G48 $T/hashref_sch49.txt ); done
echo "== every hash / picture / content line to vb 30,500 against gl48's emulator run of the same kind (f2 f3 fh1 fh0)"
for t in f2 f3 fh1 fh0; do python3 -I -c "
import re, sys
a, b = sys.argv[1:]
def L(p):
    o = []
    for s in open(p, encoding='latin-1').read().splitlines():
        m = re.match(r'(hash: vb|picture: vb) (\d+) (.*)$', s)
        if not m or int(m.group(2)) > 30500: continue
        if m.group(1) == 'picture: vb' and not (re.match(r'buffer \d+ list [0-9a-f]+ frame [0-9a-f]+:', m.group(3)) or m.group(3).startswith('content ')): continue
        o.append(s)
    return o
A, B = L(a), L(b); d = [i for i in range(min(len(A), len(B))) if A[i] != B[i]]
print('  %s: gl48 %d lines, gl49 %d lines, %d differ%s' % (sys.argv[2].split('/')[-2], len(A), len(B), len(d) + abs(len(A) - len(B)), (': first ' + A[d[0]][:120] + ' | ' + B[d[0]][:120]) if d else ''))
" /home/claude/main/build_gl48/emu_$t/log.txt $R/emu_$t/log.txt; done
for t in f2 f3; do echo "== $t's digests by kind against the twin's sch49 arm"; python3 -I tools/k0cmp49.py $T/out_sch49.log.gz $R/emu_$t/log.txt; done
echo "== fh1's digests (every frame from 24,000) by kind against the twin's sch49d arm: THE DRY AND HALF-RATE TURNS' FRAMES"; python3 -I tools/k0cmp49.py $T/out_sch49d.log.gz $R/emu_fh1/log.txt
echo "== THE HEAP GATE's digests: fh1 against fh0, by kind"; python3 -I tools/k0cmp49.py $R/emu_fh0/log.txt $R/emu_fh1/log.txt 0 1073741824 B
for t in f2 f3 fh1; do echo "== $t's turns against sched49"; python3 -I tools/turnchk49.py $R/emu_$t/log.txt | tail -n 3 | cut -c1-600; done
echo "== pokes, STEPHOOK, dry49 (twin sch49's end line: $(zcat $T/out_sch49.log.gz | grep -a '^dry49' | cut -c1-140))"
for t in f2 f3 fh1 fh0; do echo "-- $t: $(grep -a -c '^poke: ' $R/emu_$t/log.txt) pokes; $(grep -a 'STEPHOOK' $R/emu_$t/log.txt | head -1 | cut -c1-100)"; grep -a '^dry49' $R/emu_$t/log.txt | cut -c1-200; done
echo "== fpu49 / div49 / poke49 / endtest (f2)"; grep -a '^fpu49\|^div49\|^poke49\|^gl49' $R/emu_f2/log.txt | cut -c1-300; cat $R/emu_f2/endtest.txt
for t in f3 fh1 fh0; do echo "-- $t endtest: $(cat $R/emu_$t/endtest.txt | cut -c1-140)"; done
echo "== totals and heap"; for t in f2 f3 fh1 fh0; do echo "-- $t"; grep -a "^gl40 XP totals\|^F1 totals\|^bound totals\|^natcull: totals\|^nge totals\|^nge people totals\|^nge converter\|headroom\|malloc can still\|^nat: PROBLEMS\|NAT PROBLEMS\|^memory (gl41)\|^picture heap (gl41)\|me picture loop (gl41)\|me picture loop: no thread\|textures refused\|growth late\|XP check\|missing function\|^end:" $R/emu_$t/log.txt | grep -av '^me turn\|^main turn' | cut -c1-600; done
python3 -I rd/mkpc49.py $R/emu_f2/log.txt $R/rd/rd49pc.py && python3 -I rd/rd49pc.py $R/emu_f2 > $R/rd/rd49pc_f2.out 2>&1; echo "rd49pc rc $?"; grep -n '^== \(END\|HASHES\|DIGESTS\|CONTENT\|SCHEDULE\|HEAP\|DRY\|GL49\|PROBE\)' $R/rd/rd49pc_f2.out | cut -c1-300
echo "== rdbbox.py on f2's bbox.txt"; python3 -I $R/rd/rdbbox.py $R/emu_f2 > $R/rdbbox_f2.out 2>&1; echo "rdbbox rc $?" >> $R/rdbbox_f2.out; cat $R/rdbbox_f2.out | cut -c1-300
echo "fin49e.sh: done $(date -u +%H:%M:%S)"
