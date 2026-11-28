#!/bin/sh
# fin48e.sh (gl48: fin48c.sh on the rebuilt EBOOT's runs (fin48d.sh a, b) with the twin tw2 (MGS2_GL_STEPHOOK)): the hashes to the probe's
# start against gl45's / gl38's references and after it against tw2's sch48s / h048s arms; every emulator line to vb 29,500 against gl47's
# own emulator runs (build_gl47/emu_*: hash, picture and content lines); digests by kind against tw2's sch48s (f2, f3) and sch48d (fh1:
# every frame, the half-rate turns too); fh1 against fh0; turnchk48; the pokes; MGS2_GL_STEPHOOK's lines; totals and heap; rd48pc on
# f2; rdbbox on f2.
R=/home/claude/main/build_gl48; cd $R || exit 1; T=$R/tw2/x86; G45=/home/claude/main/build_gl47/cfg/hashref_gl47.txt; G38=/home/claude/main/build_gl41/cfg/hashref_gl38.txt
for t in f2 f3 fh1 fh0; do echo "== em_$t"; cat $R/em_$t.out | cut -c1-200; done
echo "== hash lines to vb 29,500 against gl45's (f2 f3 fh1) / gl38's (fh0) reference, after it against tw2's sch48s / h048s arm"
for t in f2 f3 fh1 fh0; do python3 -I -c "
import re, sys
t, lg, r0, r1 = sys.argv[1:]
def ref(p): return {int(l.split()[0]): l.split()[1] for l in open(p) if l.strip()}
A = ref(r0); B = ref(r1); H = [(int(m.group(1)), m.group(2)) for m in (re.match(r'hash: vb (\d+) ee ([0-9a-f]+)', l) for l in open(lg, errors='replace')) if m]
pre = [(v, h) for v, h in H if v <= 29500]; post = [(v, h) for v, h in H if v > 29500]
print('  %s: %d lines to 29,500, %d differ from %s; %d after, %d differ from %s; %d differ from the gl45/gl38 reference after 29,500' % (t, len(pre),
      sum(1 for v, h in pre if A.get(v) != h), r0.split('/')[-1], len(post), sum(1 for v, h in post if B.get(v) != h), r1.split('/')[-1], sum(1 for v, h in post if A.get(v) != h)))
" $t $R/emu_$t/log.txt $( [ $t = fh0 ] && echo $G38 $T/hashref_h048s.txt || echo $G45 $T/hashref_sch48s.txt ); done
echo "== every hash / picture / content line to vb 29,500 against gl47's emulator run of the same kind (f2 f3 fh1 fh0)"
for t in f2 f3 fh1 fh0; do python3 -I -c "
import re, sys
a, b = sys.argv[1:]
def L(p):
    o = []
    for s in open(p, encoding='latin-1').read().splitlines():
        m = re.match(r'(hash: vb|picture: vb) (\d+) (.*)$', s)
        if not m or int(m.group(2)) > 29500: continue
        if m.group(1) == 'picture: vb' and not (re.match(r'buffer \d+ list [0-9a-f]+ frame [0-9a-f]+:', m.group(3)) or m.group(3).startswith('content ')): continue
        o.append(s)
    return o
A, B = L(a), L(b); d = [i for i in range(min(len(A), len(B))) if A[i] != B[i]]
print('  %s: gl47 %d lines, gl48 %d lines, %d differ%s' % (sys.argv[2].split('/')[-2], len(A), len(B), len(d) + abs(len(A) - len(B)), (': first ' + A[d[0]][:120] + ' | ' + B[d[0]][:120]) if d else ''))
" /home/claude/main/build_gl47/emu_$t/log.txt $R/emu_$t/log.txt; done
for t in f2 f3; do echo "== $t's digests by kind against tw2's sch48s arm"; python3 -I tools/k0cmp48.py $T/out_sch48s.log.gz $R/emu_$t/log.txt; done
echo "== fh1's digests (every frame from 24,000) by kind against tw2's sch48d arm (the same digests on the twin): THE HALF-RATE TURNS' FRAMES"; python3 -I tools/k0cmp48.py $T/out_sch48d.log.gz $R/emu_fh1/log.txt
echo "== THE HEAP GATE's digests: fh1 against fh0, by kind"; python3 -I tools/k0cmp48.py $R/emu_fh0/log.txt $R/emu_fh1/log.txt 0 1073741824 B
for t in f2 f3 fh1; do echo "== $t's turns against sched48"; python3 -I tools/turnchk48.py $R/emu_$t/log.txt | tail -n 3 | cut -c1-600; done
echo "== pokes and MGS2_GL_STEPHOOK"; for t in f2 f3 fh1 fh0; do echo "-- $t: $(grep -a '^poke: \|STEPHOOK' $R/emu_$t/log.txt | cut -c1-160 | tr '\n' '|')"; done
echo "-- twin: $(zcat $T/out_sch48s.log.gz | grep -a 'gl48' | grep -v '^split' | cut -c1-160 | tr '\n' '|')"
echo "== totals and heap"; for t in f2 f3 fh1 fh0; do echo "-- $t"; grep -a "^gl40 XP totals\|^F1 totals\|^bound totals\|^natcull: totals\|^nge totals\|^nge people totals\|^b43\|^nge converter\|headroom\|malloc can still\|^nat: PROBLEMS\|NAT PROBLEMS\|^memory (gl41)\|^picture heap (gl41)\|me picture loop (gl41)\|me picture loop: no thread\|textures refused\|me picture lines\|growth late\|the carve\|^gl45 \|^gl46 \|^gl47 \|XP check\|missing function\|^end:" $R/emu_$t/log.txt | cut -c1-600; done
python3 -I rd/mkpc48.py $R/emu_f2/log.txt $R/rd/rd48pc_f.py && python3 -I rd/rd48pc_f.py $R/emu_f2 > $R/rd/rd48pc_f2.out 2>&1; grep -n '^== \(END\|HASHES\|DIGESTS\|CONTENT\|SCHEDULE\|HEAP\|GL4\|PROBE\)' $R/rd/rd48pc_f2.out | cut -c1-300
echo "== rdbbox.py on f2's bbox.txt"; python3 -I $R/rd/rdbbox.py $R/emu_f2 > $R/rdbbox_f2.out 2>&1; echo "rdbbox rc $?" >> $R/rdbbox_f2.out; cat $R/rdbbox_f2.out | cut -c1-300
echo "fin48e.sh: done $(date -u +%H:%M:%S)"
