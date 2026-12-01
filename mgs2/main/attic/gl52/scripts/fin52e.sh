#!/bin/sh
# fin52e.sh (gl52: fin51e.sh with build_gl52, the twin tw (sch52, sch52d, h052), gl51's emulator runs as the earlier build's (= gl50's),
# turnchk51 (the OPT2 words are gl51's), the m51 and n52 lines, rd52pc (rd/mkpc52.py))
# fin50e.sh (gl50: fin49e.sh with build_gl50, gl50's twin arms (sch50, sch50d, h050, lw50), gl49's references to vb 30,500, turnchk50, the
# lever r and people np6 split lines, the memory-at-start lines, rd50pc) fin49e.sh (gl49: build_gl48/fin48e.sh with build_gl49, the twin tw (tw49.sh) and gl49's split): the emulator runs of fin49d.sh ab against
# the references: hash lines to vb 30,500 against gl48's (hashref_gl48; fh0: the twin's h049 = gl48's h048s there), after it against the
# twin's sch49 (f2 f3 fh1) / h049 (fh0); every hash / picture / content line to vb 30,500 against gl48's own emulator run of the same kind;
# digests by kind against the twin's sch49 (f2, f3) and sch49d (fh1: every frame, the dry and half-rate turns too); fh1 against fh0;
# turnchk49; the pokes; the dry49 lines against the twin's totals; fpu49 / div49 / endtest; totals and heap; rd49pc on f2; rdbbox on f2.
R=/home/claude/main/build_gl52; cd $R || exit 1; T=$R/tw/x86; G48=/home/claude/main/build_gl50/cfg/hashref_gl49.txt; G50=/home/claude/main/build_gl50; G51=/home/claude/main/build_gl51   # (G48: gl49's reference to vb 30,500)
for t in f2 f3 fh1 fh0; do echo "== em_$t"; cat $R/em_$t.out | cut -c1-200; md5sum $R/emu_$t/log.txt | cut -c1-8; done
echo "== hash lines to vb 30,500 against gl49's reference hashref_gl49 (fh0: the twin's h050), after it against the twin's sch50 / h050 arm"
for t in f2 f3 fh1 fh0; do python3 -I -c "
import re, sys
t, lg, r0, r1 = sys.argv[1:]
def ref(p): return {int(l.split()[0]): l.split()[1] for l in open(p) if l.strip()}
A = ref(r0); B = ref(r1); H = [(int(m.group(1)), m.group(2)) for m in (re.match(r'hash: vb (\d+) ee ([0-9a-f]+)', l) for l in open(lg, errors='replace')) if m]
pre = [(v, h) for v, h in H if v <= 30500]; post = [(v, h) for v, h in H if v > 30500]
print('  %s: %d lines to 30,500, %d differ from %s; %d after, %d differ from %s; last vb %d' % (t, len(pre), sum(1 for v, h in pre if A.get(v) != h), r0.split('/')[-1], len(post),
      sum(1 for v, h in post if B.get(v) != h), r1.split('/')[-1], H[-1][0] if H else -1))
" $t $R/emu_$t/log.txt $( [ $t = fh0 ] && echo $T/hashref_h052.txt $T/hashref_h052.txt || echo $G48 $T/hashref_sch52.txt ); done
echo "== every hash / picture / content line to vb 30,500 against gl50's emulator run of the same kind (f2 f3 fh1 fh0)"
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
print('  %s: gl50 %d lines, gl52 %d lines, %d differ%s' % (sys.argv[2].split('/')[-2], len(A), len(B), len(d) + abs(len(A) - len(B)), (': first ' + A[d[0]][:120] + ' | ' + B[d[0]][:120]) if d else ''))
" $G50/emu_$t/log.txt $R/emu_$t/log.txt; done
for t in f2 f3; do echo "== $t's digests by kind against the twin's sch52 arm"; python3 -I $G50/tools/k0cmp49.py $T/out_sch52.log.gz $R/emu_$t/log.txt; done
echo "== fh1's digests (every frame from 24,000) by kind against the twin's sch52d arm: THE R, DRY AND HALF-RATE TURNS' FRAMES"; python3 -I $G50/tools/k0cmp49.py $T/out_sch52d.log.gz $R/emu_fh1/log.txt
echo "== THE HEAP GATE's digests: fh1 against fh0, by kind"; python3 -I $G50/tools/k0cmp49.py $R/emu_fh0/log.txt $R/emu_fh1/log.txt 0 1073741824 B
for t in f2 f3 fh1; do echo "== $t's turns against sched51 (= sched52's OPT2 words)"; python3 -I $G51/tools/turnchk51.py $R/emu_$t/log.txt | tail -n 3 | cut -c1-600; done
echo "== pokes, STEPHOOK, dry49 (twin sch50's end line: $(zcat $T/out_sch52.log.gz | grep -a '^dry49' | cut -c1-140))"
for t in f2 f3 fh1 fh0; do echo "-- $t: $(grep -a -c '^poke: ' $R/emu_$t/log.txt) pokes; $(grep -a 'STEPHOOK' $R/emu_$t/log.txt | head -1 | cut -c1-100)"; grep -a '^dry49' $R/emu_$t/log.txt | cut -c1-200; done
echo "== fpu49 / div49 / poke49 / endtest (f2)"; grep -a '^fpu49\|^div49\|^poke49\|^gl49' $R/emu_f2/log.txt | cut -c1-300; cat $R/emu_f2/endtest.txt
for t in f3 fh1 fh0; do echo "-- $t endtest: $(cat $R/emu_$t/endtest.txt | cut -c1-140)"; done
echo "== totals and heap"; for t in f2 f3 fh1 fh0; do echo "-- $t"; grep -a "^gl40 XP totals\|^F1 totals\|^bound totals\|^natcull: totals\|^nge totals\|^nge people totals\|^nge converter\|headroom\|malloc can still\|^nat: PROBLEMS\|NAT PROBLEMS\|^memory (gl41)\|^picture heap (gl41)\|me picture loop (gl41)\|me picture loop: no thread\|textures refused\|growth late\|XP check\|missing function\|^end:" $R/emu_$t/log.txt | grep -av '^me turn\|^main turn' | cut -c1-600; done
python3 -I rd/mkpc52.py $R/emu_f2/log.txt $R/rd/rd52pc.py && python3 -I rd/rd52pc.py $R/emu_f2 > $R/rd/rd52pc_f2.out 2>&1; echo "rd52pc rc $?"; grep -n '^== \(END\|HASHES\|DIGESTS\|CONTENT\|SCHEDULE\|HEAP\|DRY\|GL49\|PROBE\|LEVER\|PEOPLE NP6\|ME BY\|MEMORY\|M51\|N52\)\|STOP LINE\|N52 CHECK\|M51 CHECK' $R/rd/rd52pc_f2.out | cut -c1-300
echo "== rdbbox.py on f2's bbox.txt"; python3 -I $R/rd/rdbbox.py $R/emu_f2 > $R/rdbbox_f2.out 2>&1; echo "rdbbox rc $?" >> $R/rdbbox_f2.out; cat $R/rdbbox_f2.out | cut -c1-300
echo "== lever R (the emulator's lever r lines)"
for t in f2 f3 fh1 fh0; do echo "-- $t: $(grep -a -c '^lever r vb' $R/emu_$t/log.txt) lines; totals $(grep -a '^lever r vb' $R/emu_$t/log.txt | python3 -I -c "
import re, sys
t = [0] * 6
for l in sys.stdin:
    m = re.search(r'runs (\d+), their items (\d+), items passed (\d+), STROW tags in runs (\d+), runs with none passed (\d+), items out of form (\d+)', l)
    if m: t = [a + int(b) for a, b in zip(t, m.groups())]
print('runs %d, items %d, passed %d, STROW %d, none passed %d, out of form %d' % tuple(t))")"; done
echo "== people np6 split (f2: lines, and the first two)"; grep -a -c '^people np6 split' $R/emu_f2/log.txt; grep -a '^people np6 split' $R/emu_f2/log.txt | sed -n '30,31p' | cut -c1-700
echo "== memory at start (f2)"; grep -a '^memory at start\|^picture (gl50)' $R/emu_f2/log.txt | cut -c1-200
echo "== fe (the package's cfg + MGS2_GE2_EARLY=1): its cost against f2"; cat $R/em_fe.out | cut -c1-200
python3 -I -c "
import re, sys
def H(p): return [l for l in open(p, errors='replace').read().splitlines() if l.startswith('hash: vb')]
a, b = H(sys.argv[1]), H(sys.argv[2]); d = sum(1 for x, y in zip(a, b) if x != y) + abs(len(a) - len(b))
print('  hash lines: f2 %d, fe %d, %d differ' % (len(a), len(b), d))
" $R/emu_f2/log.txt $R/emu_fe/log.txt
for t in f2 fe; do echo "-- $t"; grep -a "^picture (gl50): MGS2_GE2_EARLY\|^memory at start (gl50): the user\|headroom\|malloc can still\|^memory (gl41): the break's highest\|^picture heap (gl41): the texture table\|^picture heap (gl41): newlib's room at" $R/emu_$t/log.txt | cut -c1-260 | head -n 10; done
echo "== gl52: every hash / picture / content line of the WHOLE run against gl51's emulator run of the same kind (N52, M51 and R are exact: 0 expected)"
for t in f2 f3 fh1 fh0 fe; do python3 -I -c "
import re, sys
def L(p):
    o = []
    for s in open(p, encoding='latin-1').read().splitlines():
        m = re.match(r'(hash: vb|picture: vb) (\d+) (.*)$', s)
        if not m: continue
        if m.group(1) == 'picture: vb' and not (re.match(r'buffer \d+ list [0-9a-f]+ frame [0-9a-f]+:', m.group(3)) or m.group(3).startswith('content ')): continue
        o.append(s)
    return o
A, B = L(sys.argv[1]), L(sys.argv[2]); d = [i for i in range(min(len(A), len(B))) if A[i] != B[i]]
print('  %s: gl51 %d lines, gl52 %d lines, %d differ%s' % (sys.argv[3], len(A), len(B), len(d) + abs(len(A) - len(B)), (': first ' + A[d[0]][:120] + ' | ' + B[d[0]][:120]) if d else ''))
" $G51/emu_$t/log.txt $R/emu_$t/log.txt $t; done
echo "== m51 (the emulator's m51 lines, totals: look-ups, answered, A+D in line, generic)"
for t in f2 f3 fh1 fh0 fe; do echo "-- $t: $(grep -a -c '^m51 vb' $R/emu_$t/log.txt) lines; $(grep -a '^m51 vb' $R/emu_$t/log.txt | python3 -I -c "
import re, sys
t = [0] * 4
for l in sys.stdin:
    m = re.search(r'tex look-ups (\d+), answered (\d+),.*A\+D packets in line (\d+), the generic way (\d+)', l)
    if m: t = [a + int(b) for a, b in zip(t, m.groups())]
print('look-ups %d, answered %d, A+D in line %d, generic %d' % tuple(t))")"; done
echo "== n52 (the emulator's n52 lines, totals: native groups, runs, today's way, textures by record, asked)"
for t in f2 f3 fh1 fh0 fe; do echo "-- $t: $(grep -a -c '^n52 vb' $R/emu_$t/log.txt) lines; $(grep -a '^n52 vb' $R/emu_$t/log.txt | python3 -I -c "
import re, sys
t = [0] * 6
for l in sys.stdin:
    m = re.search(r'native groups (\d+) in runs (\d+).*?today.s way (\d+):.*textures: by record (\d+) \(with the rows (\d+)\), recorded \d+, looked up (\d+), memo (\d+)', l)
    if m: g = [int(x) for x in m.groups()]; t = [a + b for a, b in zip(t, [g[0], g[1], g[2], g[3] + g[4], g[3] + g[4] + g[5] + g[6], 0])]
print('native groups %d in %d runs, today\'s way %d, textures by record %d of %d asked' % tuple(t[:5]))")"; done
echo "fin52e.sh: done $(date -u +%H:%M:%S)"
