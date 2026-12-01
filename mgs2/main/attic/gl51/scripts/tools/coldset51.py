"""coldset51.py MODEL_FILE... (gl51): the ME side's executions by I-cache set (address mod 8 KB, 64-byte lines) on gl50's model windows
[C model, gl50's ELF and objects], then the 8-byte-aligned start (mod 8 KB) of the coldest window of SIZE bytes (env SIZE).  Used to
place a function new in gl51 (kick_ad, hot only in M51 bit-2 turns) where gl50's ME code is least run."""
import sys, os, bisect, subprocess, glob
NM = '/home/claude/pspsdk/pspdev/bin/psp-nm'; R = '/home/claude/main/build_gl50'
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
    o = OBJ.get(n, OBJ.get(n.split('.')[0], '?')); return o.startswith('ge_') and o != 'ge_fxthin'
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
best = min(range(0, 8192, 8), key=lambda a: sum(W[((a >> 6) + j) & 127] for j in range(nl)))
tot = sum(W); print('ME-side executions %d; coldest %d-byte window starts at mod 0x%04x: %.2f %% of them (mean window %.2f %%)' % (
    tot, size, best, 100.0 * sum(W[((best >> 6) + j) & 127] for j in range(nl)) / tot, 100.0 * nl / 128))
print('TARGET 0x%04x' % best)
