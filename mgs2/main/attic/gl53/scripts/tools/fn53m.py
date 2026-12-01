"""fn53m.py WIN_A WIN_B [N] (gl53; attic/gl53/state.md 6): per-function model cost, ms a PICTURE (score53m.py's cost: (1.65 instr + 68 I-miss
+ 86 D-miss) / 333000, a window = 80 vblanks, a picture = 2 vblanks), of build_gl53/model windows A and B on gl53's link p53, and the
N largest differences A - B [C model]."""
import sys, os, bisect, subprocess
sys.argv += [] ; A, B = sys.argv[1], sys.argv[2]; N = int(sys.argv[3]) if len(sys.argv) > 3 else 40
NM = '/home/claude/pspsdk/pspdev/bin/psp-nm'; PD = '/home/claude/main/build_gl53/p53'; MD = '/home/claude/main/build_gl53/model'
S = []
for elf in (PD + '/MGS2T.elf', PD + '/ovl_w00a.elf'):
    for l in subprocess.run([NM, '-S', '--defined-only', elf], capture_output=True, text=True).stdout.split('\n'):
        f = l.split()
        if len(f) == 4 and f[2] in 'tTwW': S.append((int(f[0], 16), int(f[1], 16), f[3]))
S.sort(); st = [s[0] for s in S]
def fn(p):
    D = {}
    for ln in open(os.path.join(MD, p)):
        if ln[0] == '#': continue
        f = ln.split()
        if len(f) < 4: continue
        pc = int(f[0], 16); k = bisect.bisect_right(st, pc) - 1
        n = S[k][2] if k >= 0 and pc < S[k][0] + S[k][1] else '?'
        x = D.setdefault(n, [0, 0, 0]); x[0] += int(f[1]); x[1] += int(f[2]); x[2] += int(f[3])
    return {n: 2 * (1.65 * x[0] + 68 * x[1] + 86 * x[2]) / 333000.0 / 80 for n, x in D.items()}
a, b = fn(A), fn(B)
d = sorted(set(a) | set(b), key=lambda n: -abs(a.get(n, 0) - b.get(n, 0)))
print('%s - %s [C model], ms a picture: total %+.2f' % (A, B, sum(a.values()) - sum(b.values())))
for n in d[:N]: print('  %-34s %7.3f %7.3f %+7.3f' % (n[:34], a.get(n, 0), b.get(n, 0), a.get(n, 0) - b.get(n, 0)))
