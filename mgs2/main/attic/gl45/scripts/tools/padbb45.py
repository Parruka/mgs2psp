#!/usr/bin/env python3
"""padbb45.py <order_deck.txt> <funcs_deck.txt> <order folder in> <order folder out> (gl45)
The search's order lists functions of an object the layout tool does not place (bbox.o: one shared .text, not in layout_order.py's
object list): layout_order.py leaves them to the linker, so every listed function after them sits lower than layout_sim placed it
(gl45: 2,388 bytes before f45_spr_start; real I-misses of the ALL training windows 6 % above the simulated).  This copy of the order
folder holds, at each such function's listed place, a gap of the function's size (`. = . + size;`), so the listed functions sit where
the search placed them.  The gap follows the line of the nearest listed function before it; that line must be there exactly once."""
import sys, os, shutil, subprocess
order, funcs, din, dout = sys.argv[1:5]
size = {}
for l in open(funcs):
    p = l.split()
    if len(p) == 4 and p[0] == '0': size.setdefault(p[3], int(p[2], 16))
ld = open(os.path.join(din, 'layout_elf.ld')).read().split('\n')
lo = [l for l in open(os.path.join(os.path.dirname(din.rstrip('/')), 'lo_deck_%s.out' % os.path.basename(din.rstrip('/')))) if l.startswith('region 0')][-1]
missing = lo.split(': ', 2)[-1].split() if 'left to the linker:' in lo else []
names = [l.split()[1] for l in open(order) if len(l.split()) == 2 and l.split()[0] == '0']
print('left to the linker (%d): %s' % (len(missing), ' '.join(missing)))
assert set(missing) <= set(names) and all(m in size for m in missing)
def line_of(n):
    hits = [i for i, l in enumerate(ld) if '(.text.%s ' % n in l]
    return hits[0] if len(hits) == 1 else None
ins = {}; total = 0; prev = None
for n in names:
    if n in missing:
        if prev is None: sys.exit('padbb45: no listed function before ' + n)
        ins.setdefault(prev, []).append(n); total += size[n]
    else:
        i = line_of(n)
        if i is not None: prev = (i, n)
        else: prev = None      # a function in a shared section: no single line; a gap right after one is refused
out = []
for i, l in enumerate(ld):
    out.append(l)
    for (j, n), ms in ins.items():
        if j == i:
            for m in ms:
                out.append('    . = . + 0x%x;   /* %s: listed by the search, not placed by the layout tool (bbox.o) */' % (size[m], m))
                print('gap 0x%04x for %-16s after %s' % (size[m], m, n))
os.makedirs(dout)
open(os.path.join(dout, 'layout_elf.ld'), 'w').write('\n'.join(out))
for f in os.listdir(din):
    if f != 'layout_elf.ld': shutil.copy(os.path.join(din, f), os.path.join(dout, f))
print('gaps: %d functions, %d bytes; %s written' % (sum(len(v) for v in ins.values()), total, dout))
