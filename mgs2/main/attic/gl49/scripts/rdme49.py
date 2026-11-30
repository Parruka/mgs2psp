# rdme49.py (gl49, 2026-11-30): the Media Engine's time in the rain wait, by chain and by stage, from a gl49 log.
# Usage: python -I rdme49.py LOG [LOG ...]   (standard library only; prints a short summary; reads, writes nothing)
# Lines read: 'me chains' and 'nat split' (MGS2_NAT_SPLIT=1), 'me turn' (the ME's own time), 'np6 turn' (the people's records),
# and the start lines about the frame memories and the carve.  Turns: t = (vb - 24000) / 100; the probe's rain-wait turns are t55-t77
# (half rate: t56 58 60 62 71-77; dry: t65 67 69 full, t72 74 76 half).  ms a picture = ms in the turn / the lists (pictures) the ME read
# in it ('me chains' lists read; 100 / steps a picture when a turn has no such line).
import re, sys
HALF = {56, 58, 60, 62, 71, 72, 73, 74, 75, 76, 77}
DRY = {65, 67, 69, 72, 74, 76}
CHN = {2: 'people', 3: 'ship (opaque)', 5: 'sea', 6: 'sorted prims+meshes', 10: 'stage program (radar lines)'}
KEYS = ('second frame memory', 'carve after the opening', 'people stay', 'native step 2', 'nge: step 2', 'heap headroom', 'newlib')

def grp(t):
    if t < 55 or t > 77: return None
    return ('dry ' if t in DRY else 'plain ') + ('half' if t in HALF else 'full')

def read(path):
    L = open(path, encoding='latin-1').read().splitlines()
    print('=== %s (%d lines)' % (path, len(L)))
    for k in KEYS:
        hits = [s for s in L if k in s]
        for s in hits[:2]: print('  [%s] %s' % (k, s[:260]))
        if not hits: print('  [%s] none' % k)
    ch, me, ns, np6 = {}, {}, {}, {}
    for s in L:
        m = re.match(r'me chains vb (\d+)-(\d+) .*?lists read (\d+).*?\(groups\):(.*) the ME.s walks ([\d.]+) ms', s)
        if m:
            a = int(m.group(1)); d = {}
            for q in m.group(4).split(';'):
                q = q.strip()
                n = re.match(r'(\d+|the transfers. ends \(held calls\)|other transfers): (\d+), ([\d.]+), (\d+), ([\d.]+) \((\d+)\)', q)
                if n:
                    key = int(n.group(1)) if n.group(1).isdigit() else ('ends' if 'ends' in n.group(1) else 'other')
                    d[key] = (float(n.group(3)), int(n.group(4)), float(n.group(5)), int(n.group(6)))
            ch[a] = (int(m.group(3)), float(m.group(5)), d); continue
        m = re.match(r'me turn vb (\d+)-(\d+) \(([\d.]+) ms\): the ME.s own time \(ms\): records ([\d.]+), thinning ([\d.]+), fills ([\d.]+), walks ([\d.]+), hooks ([\d.]+) '
                     r'\(frame ends and lists ([\d.]+), GE waits ([\d.]+), the rest ([\d.]+)\), hand-over ([\d.]+), idle ([\d.]+), all ([\d.]+)', s)
        if m:
            g = [float(x) for x in m.groups()[2:]]
            me[int(m.group(1))] = dict(rec=g[1], thin=g[2], fill=g[3], walk=g[4], lists=g[6], gew=g[7], hand=g[9], idle=g[10], all=g[11]); continue
        m = re.match(r'nat split vb (\d+)-(\d+) .*?groups in the timed merge runs (\d+), of them timed by stage (\d+) \(vertices (\d+).*?by stage \(each holds one read\):(.*?); sum ([\d.]+); the turn.s native time ([\d.]+) ms', s)
        if m:
            st = {}
            for q in m.group(6).split(','):
                q = q.strip(); w = q.rsplit(' ', 1)
                if len(w) == 2: st[w[0]] = float(w[1])
            ns[int(m.group(1))] = dict(groups=int(m.group(3)), timed=int(m.group(4)), vtx=int(m.group(5)), st=st, sum=float(m.group(7)), nat=float(m.group(8))); continue
        m = re.match(r'np6 turn vb (\d+)-(\d+) (me|main) turn arm (\d+): calls recorded (\d+), groups (\d+) \(most in a picture (\d+)\), pictures (\d+)', s)
        if m: np6[int(m.group(1))] = (int(m.group(5)), int(m.group(6)), int(m.group(8)))
    G = {}
    for a in sorted(set(ch) | set(me)):
        t = (a - 24000) // 100; g = grp(t)
        if g: G.setdefault(g, []).append((t, a))
    print('  turns found: me chains %d, me turn %d, nat split %d, np6 %d; rain-wait groups: %s' % (len(ch), len(me), len(ns), len(np6), ', '.join('%s %d' % (k, len(v)) for k, v in sorted(G.items()))))
    pv = [sum(np6[a][i] for a in np6 if grp((a - 24000) // 100)) for i in range(3)]
    print('  people records in the probe (np6, summed over t55-t77): %s' % ('calls %d, groups %d, pictures %d' % tuple(pv) if np6 else 'no np6 lines'))
    for g in sorted(G):
        tl = G[g]; n = len(tl)
        pics = lambda a: (ch[a][0] if a in ch and ch[a][0] else (100 if 'half' in g else 50))
        print('  --- %s: %d turns (t%s), ms a PICTURE' % (g, n, ' '.join(str(t) for t, _ in tl)))
        mm = [me[a] for _, a in tl if a in me]
        if mm:
            mp = [(me[a], pics(a)) for _, a in tl if a in me]
            av = lambda k: sum(x[k] / p for x, p in mp) / len(mp)
            busy = sum((x['all'] - x['idle'] - x['gew']) / p for x, p in mp) / len(mp)
            print('    ME own time: busy %.1f = walks %.1f + records %.1f + fills %.1f + frame ends and lists %.1f + hand-over %.1f + thinning %.1f; GE waits %.1f, idle %.1f'
                  % (busy, av('walk'), av('rec'), av('fill'), av('lists'), av('hand'), av('thin'), av('gew'), av('idle')))
        cc = [ch[a] for _, a in tl if a in ch and ch[a][0]]
        if cc:
            keys = sorted({k for c in cc for k in c[2]}, key=lambda k: (isinstance(k, str), k if not isinstance(k, str) else 0, str(k)))
            wk = sum(c[1] / c[0] for c in cc) / len(cc)
            row = []
            for k in keys:
                q = lambda i: sum(c[2].get(k, (0, 0, 0, 0))[i] / c[0] for c in cc) / len(cc)
                ms = q(0)
                if ms < 0.05: continue
                calls, nat, grpn = q(1), q(2), q(3)
                nm = CHN.get(k, k if isinstance(k, str) else 'chain %d' % k)
                row.append('%s %s: %.2f ms (%.0f%%), converter calls %.0f, native %.2f ms (%.0f groups)' % (k, nm, ms, 100.0 * ms / wk if wk else 0, calls, nat, grpn))
            print('    ME walks by chain (sum %.1f; lists read a turn %.1f):' % (wk, sum(c[0] for c in cc) / len(cc)))
            for r in row: print('      ' + r)
        nn = [ns[a] for _, a in tl if a in ns]; npic = sum(pics(a) for _, a in tl if a in ns) or 1
        if nn:
            st = {}
            for x in nn:
                for k, v in x['st'].items(): st[k] = st.get(k, 0) + v * x['timed']
            tt = sum(x['timed'] for x in nn) or 1
            gpp = sum(x['groups'] for x in nn) / npic
            print('    ship native: %.0f groups a picture, %.1f vertices a timed group, native %.2f ms a picture = %.1f us a group; us a timed group by stage (sum %.1f): %s' % (
                gpp, sum(x['vtx'] for x in nn) / tt, sum(x['nat'] for x in nn) / npic,
                sum(x['nat'] for x in nn) * 1000.0 / max(1, sum(x['groups'] for x in nn)), sum(st.values()) / tt,
                ', '.join('%s %.2f' % (k, v / tt) for k, v in st.items())))
    pl = [(t, a) for g in G for t, a in G[g] if g.startswith('plain') and a in ch and ch[a][0]]
    if pl:
        print('  --- by turn (plain turns): t rate pictures: walks a picture | people / ship / sea / sorted / stage program / ends a picture')
        for t, a in sorted(pl):
            c = ch[a]; f = lambda k: c[2].get(k, (0,))[0] / c[0]
            print('    t%d %s %d: %.1f | %.1f / %.1f / %.1f / %.1f / %.1f / %.1f' % (t, 'H' if t in HALF else 'F', c[0], c[1] / c[0], f(2), f(3), f(5), f(6), f(10), f('ends')))

for p in sys.argv[1:]: read(p)
