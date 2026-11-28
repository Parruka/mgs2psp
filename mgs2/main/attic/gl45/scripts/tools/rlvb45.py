"""rlvb45.py <log a .gz> <log b .gz> <boot binary> (gl45, python3 -I): the "rl:" lines (MGS2_READ_LOG) of two read-hash twin runs, per logged
vblank: loads in both, loads whose word differs (the address never may), and for each differing load its reader (function + offset
through nm), the lanes that differ and the address; then the totals by (reader function, lanes, address block).  rl_cmp.py's pairing."""
import sys, gzip, subprocess, bisect
def load(fn):
    d = {}
    for l in gzip.open(fn, 'rt', errors='replace'):
        if l.startswith('rl: vb '):
            p = l.split(); d[(int(p[2]), int(p[3]))] = (int(p[4], 16), p[5], p[6], p[7])
    return d
a = load(sys.argv[1]); b = load(sys.argv[2])
syms = []
for l in subprocess.run(['nm', '-n', sys.argv[3]], capture_output=True, text=True).stdout.splitlines():
    p = l.split()
    if len(p) == 3 and p[1] in 'tTwW': syms.append((int(p[0], 16), p[2]))
base = [s for s in syms if s[1] == 'rt_dgt_rd'][0][0]; addrs = [s[0] for s in syms]
def name(o):
    try: v = int(o.lstrip("rw"), 16) + base
    except ValueError: return o
    i = bisect.bisect_right(addrs, v) - 1
    return '%s+%x' % (syms[i][1], v - syms[i][0])
def lanes(ad, x, y):
    n = len(x) // 2; s = set()
    for i in range(n):
        if x[2 * i:2 * i + 2] != y[2 * i:2 * i + 2]: s.add('xyzw'[((ad + (n - 1 - i)) & 15) >> 2])
    return ''.join(c for c in 'xyzw' if c in s)
vbs = sorted(set(k[0] for k in a)); tot = {}; nd = 0; na = 0
for vb in vbs:
    ka = [k for k in a if k[0] == vb]; kb = [k for k in b if k[0] == vb]
    if len(ka) != len(kb): print('vb %d: COUNT DIFFERS %d / %d' % (vb, len(ka), len(kb))); continue
    out = []
    for k in sorted(ka):
        x, y = a[k], b[k]
        if x[0] != y[0]: na += 1; out.append('ADDRESS %08x / %08x #%d' % (x[0], y[0], k[1])); continue
        if x[1] != y[1]:
            r = name(x[2]); ln = lanes(x[0], x[1], y[1]); out.append('%s %s @%08x' % (r, ln, x[0]))
            t = (r.split('+')[0], ln, '%08x' % (x[0] & ~0xfff)); tot[t] = tot.get(t, 0) + 1
    nd += len(out)
    rs = {}
    for o in out: rs[o.split('+')[0] + ' ' + o.split(' ')[1]] = rs.get(o.split('+')[0] + ' ' + o.split(' ')[1], 0) + 1
    print('vb %d: loads %d, differing %d%s' % (vb, len(ka), len(out), (': ' + ', '.join('%s x%d' % kv for kv in sorted(rs.items()))) if out else ''))
print('TOTAL: vblanks logged %d, differing loads %d, with another address %d' % (len(vbs), nd, na))
for t, n in sorted(tot.items(), key=lambda x: -x[1]): print('  %6d  reader %s  lanes %s  block %s' % (n, t[0], t[1], t[2]))
