#!/usr/bin/env python3
"""padgl46.py <gl45 funcs_deck_f.txt> <gl46 funcs_deck_f.txt (a trial link)> <order folder in> <order folder out> (gl46)
gl46 changes harness functions only, but two of them are in gl45's code order (xl_psp.o mq_wait_thr, main_psp.o host_vb_begin) and
grew, which moved every listed function after them by 20-52 bytes (layout_sim on real addresses: +914 k fetch runs, +12 %).  This copy
of the order folder holds, at each listed function whose size differs from gl45's, a gap of gl45's size (`. = . + size;`) in place of
its line, so every other listed function keeps gl45's address; the changed function itself goes to the linker's default place (cold)."""
import sys, os, shutil
f45, f46, din, dout = sys.argv[1:5]
def rd(p):
    d = {}
    for l in open(p):
        x = l.split()
        if len(x) == 4 and x[0] == '0': d.setdefault(x[3], int(x[2], 16))
    return d
a, b = rd(f45), rd(f46)
ld = open(os.path.join(din, 'layout_elf.ld')).read().split('\n')
out = []; n = 0
for l in ld:
    s = l.strip(); nm = None
    if '(.text.' in s and s.endswith(')'):
        nm = s.split('(.text.', 1)[1].split()[0]
    if nm and nm in a and nm in b and a[nm] != b[nm]:
        out.append('    . = . + 0x%x;   /* %s: gl45 size 0x%x, gl46 0x%x: out of the order (gl46: padgl46.py), gl45 addresses kept */' % (a[nm], nm, a[nm], b[nm]))
        print('gap 0x%04x for %s (gl46 size 0x%x)' % (a[nm], nm, b[nm])); n += 1
    else: out.append(l)
os.makedirs(dout)
open(os.path.join(dout, 'layout_elf.ld'), 'w').write('\n'.join(out))
for f in os.listdir(din):
    if f != 'layout_elf.ld': shutil.copy(os.path.join(din, f), os.path.join(dout, f))
print('gaps: %d functions; %s written' % (n, dout))
