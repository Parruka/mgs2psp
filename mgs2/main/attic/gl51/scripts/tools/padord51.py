"""padord51.py ORDER_DIR U0 U1 OUT_DIR OBJ... (gl51, attic/gl51/state.md 9): gl50's code order (layout_elf.ld) kept to the byte for
every function gl51 did not resize: each order entry of a changed object (OBJ...) whose sections' sizes or alignments differ between U0
(gl50's objects) and U1 (gl51's) becomes a pad of gl50's alignment and size in its place ('. = ALIGN(a); . = . + size;'), and the entry
itself moves to the end of the ordered list (before the last pin line), so every other function keeps gl50's address (and its I-cache
set).  New functions (not in the order) go where unlisted code goes, as before.  layout_w00a.ld / layout_w01a.ld are copied unchanged.
v2 (2026-11-30 22:50 UTC): each moved entry starts at its gl50 address mod 8 KB (the PSP I-cache's set index, 16 KB 2-way, 64-byte lines;
gl50's ELF, env P51_HOME), so a resized function keeps gl50's searched I-cache placement for its head; env P51_NEW "obj:fn:0xMOD ..." adds
entries for new functions (placed the same way at the given mod); the moved entries are ordered for the least gap (simulated from gl50's
address of the pin line; the linker computes the real gaps: '. = . + ((MOD - .) & 8191);')."""
import sys, os, re, subprocess, shutil, itertools
OD, U0, U1, OUT = sys.argv[1:5]; OBJS = set(sys.argv[5:])
OBJDUMP = '/home/claude/pspsdk/pspdev/bin/psp-objdump'
def secs(p):
    S = {}
    for l in subprocess.run([OBJDUMP, '-h', p], capture_output=True, text=True, check=True).stdout.split('\n'):
        f = l.split()
        if len(f) >= 7 and f[0].isdigit() and f[1].startswith('.text'): S[f[1]] = (int(f[2], 16), int(f[6].split('**')[1]))
    return S
S0 = {o: secs(os.path.join(U0, o)) for o in OBJS}; S1 = {o: secs(os.path.join(U1, o)) for o in OBJS}
os.makedirs(OUT, exist_ok=True)
lines = open(os.path.join(OD, 'layout_elf.ld')).read().split('\n')
pin = max(i for i, l in enumerate(lines) if l.strip().startswith('. = . + ((_l41_f'))
out, moved, kept, padded, pad_bytes = [], [], 0, 0, 0
for i, l in enumerate(lines):
    m = re.match(r'^(\s*)(\S+\.o)\((.*)\)\s*$', l)
    if i == pin: out += moved
    if not m or m.group(2) not in OBJS: out.append(l); continue
    o = m.group(2); pats = m.group(3).split()
    a = [(p, S0[o].get(p), S1[o].get(p)) for p in pats]
    hit0 = [x for x in a if x[1]]
    assert len(hit0) <= 1, (o, pats, hit0)   # one input section an entry (the linker's own order otherwise)
    if all(x[1] == x[2] for x in a): out.append(l); kept += 1; continue
    if hit0:
        sz, al = hit0[0][1]; out.append('%s. = ALIGN(%d); . = . + 0x%x;   /* gl51: pad for %s %s (gl50 %d B; gl51 %s) */' % (m.group(1), 1 << al, sz, o, hit0[0][0], sz,
                                         [x[2][0] for x in a if x[2]] or 'none'))
        pad_bytes += sz
    padded += 1; moved.append(l)
assert pin < len(lines)
NM = OBJDUMP.replace('objdump', 'nm'); HOME = os.environ.get('P51_HOME', '/home/claude/main/build_gl50/psp/MGS2T.elf')
A0 = {}
for l in subprocess.run([NM, '-S', '--defined-only', HOME], capture_output=True, text=True, check=True).stdout.split('\n'):
    f = l.split()
    if len(f) == 4 and f[2] in 'tTwW': A0.setdefault(f[3], (int(f[0], 16), int(f[1], 16)))
def fn_of(l): return re.match(r'^\s*\S+\.o\(\.text\.(\S+?)[ )]', l).group(1)
def sz1(l):
    o = re.match(r'^\s*(\S+\.o)\(', l).group(1); fn = fn_of(l); S = S1.get(o) or secs(os.path.join(U1, o))
    x = [v for k, v in S.items() if k in ('.text.' + fn, '.text.hot.' + fn, '.text.unlikely.' + fn, '.text.startup.' + fn)]
    assert len(x) == 1, (l, x); return x[0]
ME = [(l, A0[fn_of(l)][0] & 8191) for l in moved]
for spec in os.environ.get('P51_NEW', '').split():
    o, fn, md = spec.split(':'); ME.append(('    %s(.text.%s .text.hot.%s .text.unlikely.%s .text.startup.%s)' % (o, fn, fn, fn, fn), int(md, 16)))
# the address the moved block starts at in gl50's layout: the end of the last function below the first one after the pin
pfn = re.match(r'^\s*\S+\.o\(\.text\.(\S+?)[ )]', lines[pin + 1]).group(1); pa = A0[pfn][0]
start = max(a + z for a, z in A0.values() if a + z <= pa and a < pa)
def gap(order):
    a = start; g = 0
    for l, md in order:
        z, al = sz1(l); b = (a + (1 << al) - 1) & -(1 << al); c = b + ((md - b) & 8191); g += c - a; a = c + z
    return g
def greedy(ME):   # more than 8 entries: the next entry is the one with the least gap from where the last ended
    left, a, out = list(ME), start, []
    while left:
        def g1(e):
            z, al = sz1(e[0]); b = (a + (1 << al) - 1) & -(1 << al); return (b + ((e[1] - b) & 8191)) - a
        e = min(left, key=g1); left.remove(e); out.append(e); z, al = sz1(e[0]); b = (a + (1 << al) - 1) & -(1 << al); a = b + ((e[1] - b) & 8191) + z
    return out
best = min(itertools.permutations(ME), key=gap) if len(ME) <= 8 else greedy(ME)
moved = []
VMA = [int(l.split()[3], 16) for l in subprocess.run([OBJDUMP, '-h', HOME], capture_output=True, text=True, check=True).stdout.split('\n')
       if len(l.split()) > 3 and l.split()[1] == '.text'][0]   # '.' is section-relative in an output section: the target is taken from .text's start
for l, md in best: moved += ['    . = . + ((0x%04x - .) & 8191);   /* gl51: gl50 address mod 8 KB 0x%04x (.text at 0x%x) */' % ((md - VMA) & 8191, md, VMA), l]
print('padord51: moved block from 0x%x (gl50), %d entries, simulated gaps %d bytes (in gl50 order %d)' % (start, len(ME), gap(best), gap(ME)))
out = []
for i, l in enumerate(lines):
    m = re.match(r'^(\s*)(\S+\.o)\((.*)\)\s*$', l)
    if i == pin: out += moved
    if not m or m.group(2) not in OBJS: out.append(l); continue
    o = m.group(2); pats = m.group(3).split(); a = [(p, S0[o].get(p), S1[o].get(p)) for p in pats]; hit0 = [x for x in a if x[1]]
    if all(x[1] == x[2] for x in a): out.append(l); continue
    if hit0:
        sz, al = hit0[0][1]; out.append('%s. = ALIGN(%d); . = . + 0x%x;   /* gl51: pad for %s %s (gl50 %d B; gl51 %s) */' % (m.group(1), 1 << al, sz, o, hit0[0][0], sz,
                                         [x[2][0] for x in a if x[2]] or 'none'))
open(os.path.join(OUT, 'layout_elf.ld'), 'w').write('\n'.join(out))
for f in ('layout_w00a.ld', 'layout_w01a.ld'): shutil.copy(os.path.join(OD, f), os.path.join(OUT, f))
for f in ('layout_w00a.ld', 'layout_w01a.ld'):
    assert not any(o in open(os.path.join(OD, f)).read() for o in OBJS), f
print('padord51: entries of the changed objects kept %d, padded and moved %d (%d bytes of pads); lines %d -> %d' % (kept, padded, pad_bytes, len(lines), len(out)))
for l in moved: print('  moved:', l.strip()[:140])
