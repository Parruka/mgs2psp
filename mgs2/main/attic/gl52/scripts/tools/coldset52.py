"""coldset52.py MODEL_FILE... (gl52): coldset51.py's heat of gl50's ME code by I-cache set (address mod 8 KB, 64-byte lines) on gl50's
model windows [C model], leaving out the functions env EXCL names (the people's today's path, idle for the people in N52 turns), then the
start (mod 8 KB, 8-aligned) of a contiguous block of SIZE bytes (env) that meets the least of that heat (a set met twice counts twice)."""
import sys, os, bisect, subprocess, glob
NM = '/home/claude/pspsdk/pspdev/bin/psp-nm'; R = '/home/claude/main/build_gl50'; EX = set(os.environ.get('EXCL', '').split())
S = []
for l in subprocess.run([NM, '-S', '--defined-only', R + '/psp/MGS2T.elf'], capture_output=True, text=True).stdout.split('\n'):
    f = l.split()
    if len(f) == 4 and f[2] in 'tTwW': S.append((int(f[0], 16), int(f[1], 16), f[3]))
S.sort(); st = [s[0] for s in S]; OBJ = {}
for o in glob.glob(R + '/u50n/*.o'):
    for l in subprocess.run([NM, '--defined-only', o], capture_output=True, text=True).stdout.split('\n'):
        f = l.split()
        if len(f) == 3 and f[1] in 'tTwW': OBJ.setdefault(f[2], os.path.basename(o)[:-2])
def me(n):
    o = OBJ.get(n, OBJ.get(n.split('.')[0], '?')); return o.startswith('ge_') and o != 'ge_fxthin' and n.split('.')[0] not in EX
W = [0] * 128; cache = {}
for p in sys.argv[1:]:
    for ln in open(p):
        if ln[0] == '#': continue
        f = ln.split()
        if len(f) < 4: continue
        pc = int(f[0], 16); k = bisect.bisect_right(st, pc) - 1
        if k < 0 or pc >= S[k][0] + S[k][1]: continue
        n = S[k][2]; m = cache.get(n)
        if m is None: m = cache[n] = me(n)
        if m: W[(pc >> 6) & 127] += int(f[1])
size = int(os.environ.get('SIZE', '1356')); nl = (size + 63) // 64 + 1
cost = lambda a: sum(W[((a >> 6) + j) & 127] for j in range(nl))
best = min(range(0, 8192, 8), key=cost); tot = sum(W)
print('ME-side executions (EXCL left out) %d; %d-byte block: best start mod 0x%04x meets %.2f %% (mean start %.2f %%)' % (
    tot, size, best, 100.0 * cost(best) / tot, 100.0 * sum(cost(a) for a in range(0, 8192, 64)) / 128 / tot))
print('TARGET 0x%04x' % best)
