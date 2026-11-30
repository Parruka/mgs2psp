"""addr49.py <gl48 ELF> <gl49 ELF> [ovl ELF pairs...] (python3 -I; gl49, attic/gl49/state.md): every function symbol (nm T/t/W) of the
first ELF looked up by name in the second: how many keep their address, how many moved (and of those, how many keep the address mod
0x2000, the 8 KB way of the PSP's caches), the moved ones by size of the move; the functions only in the second (gl49's new ones)."""
import sys, subprocess, collections
NM = '/home/claude/pspsdk/pspdev/bin/psp-nm'
def funcs(p):
    d = {}
    for l in subprocess.run([NM, '-S', p], capture_output=True, text=True).stdout.splitlines():
        f = l.split()
        if len(f) == 4 and f[2] in 'TtWw': d.setdefault(f[3], (int(f[0], 16), int(f[1], 16)))
    return d
def cmp(a, b):
    A, B = funcs(a), funcs(b); same = mod = 0; moves = collections.Counter(); ex = collections.defaultdict(list)
    for n, (ad, sz) in A.items():
        if n not in B: continue
        bd = B[n][0]
        if bd == ad: same += 1; continue
        moves[bd - ad] += 1; ex[bd - ad].append(n)
        if (bd - ad) % 0x2000 == 0: mod += 1
    both = sum(1 for n in A if n in B); new = sorted((B[n][0], n) for n in B if n not in A); gone = sorted(n for n in A if n not in B)
    print('%s -> %s: functions in both %d: same address %d, moved %d (%d of them by a multiple of 0x2000)' % (a, b, both, same, both - same, mod))
    for d, c in moves.most_common(12): print('  moved by %+#x: %d (e.g. %s)' % (d, c, ' '.join(sorted(ex[d])[:5])))
    print('  only in the second: %d%s' % (len(new), (': ' + ' '.join('%s@%x' % (n, ad) for ad, n in new[:40])) if new else ''))
    print('  only in the first: %d%s' % (len(gone), (': ' + ' '.join(gone[:20])) if gone else ''))
for i in range(1, len(sys.argv) - 1, 2): cmp(sys.argv[i], sys.argv[i + 1])
