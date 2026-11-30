#!/usr/bin/env python3
"""nobrk49.py <object.o> ... (python3 -I; gl49, attic/gl49/state.md): GCC's zero-division check in each object turned off at the object's
own layout.  psp-gcc's -mcheck-zero-division (its default) emits every integer division as the template
    bne  rt, $0, 1f      (0x14000002 | rt << 21)
    div  rs, rt          (SPECIAL, funct 0x1a; divu 0x1b)   <- in the branch's delay slot
    break 7              (0x0007000d)
 1:
so a zero divisor traps (Cause 9).  This script writes 'nop' (0) over each such 'break 7' whose two words before are that bne on the
div's own rt and a div / divu: a zero divisor then gives the divide unit's value and the run goes on, as with -mno-check-zero-division,
while every instruction keeps its address (the compile with that flag drops the bne and the break, 8 bytes a division, and so moves every
later function: gl48 found a 300-byte shift worth +11% model I-misses).  A 'break 7' not in that pattern, or with a relocation on it or
on the two words before, is left as it is and named.  Objects are changed in place; prints per object: found, patched, left."""
import sys, struct

def sections(b):
    assert b[:4] == b'\x7fELF' and b[4] == 1 and b[5] == 1, 'ELF32 little-endian only'
    shoff, = struct.unpack_from('<I', b, 0x20); shentsize, shnum, shstrndx = struct.unpack_from('<HHH', b, 0x2e)
    S = []
    for i in range(shnum):
        name, typ, flags, addr, off, size, link, info, align, entsize = struct.unpack_from('<10I', b, shoff + i * shentsize)
        S.append(dict(name=name, type=typ, flags=flags, off=off, size=size, info=info, entsize=entsize))
    so = S[shstrndx]['off']
    for s in S:
        e = b.index(b'\0', so + s['name']); s['n'] = b[so + s['name']:e].decode()
    return S

def main():
    tot = [0, 0, 0]
    for p in sys.argv[1:]:
        b = bytearray(open(p, 'rb').read()); S = sections(b); found = patched = 0; left = []
        relw = {}   # section index -> set of relocated offsets
        for s in S:
            if s['type'] in (9, 4):   # SHT_REL, SHT_RELA
                es = s['entsize'] or (8 if s['type'] == 9 else 12)
                relw.setdefault(s['info'], set()).update(struct.unpack_from('<I', b, s['off'] + k * es)[0] for k in range(s['size'] // es))
        for i, s in enumerate(S):
            if s['type'] != 1 or not (s['flags'] & 4): continue   # PROGBITS + EXECINSTR
            r = relw.get(i, set())
            for o in range(8, s['size'] - 3, 4):
                a = s['off'] + o
                if struct.unpack_from('<I', b, a)[0] != 0x0007000d: continue
                found += 1
                d, = struct.unpack_from('<I', b, a - 4); br, = struct.unpack_from('<I', b, a - 8)
                rt = (d >> 16) & 31
                ok = (d & 0xfc00ffff) in (0x1a, 0x1b) and br == (0x14000002 | rt << 21) and not ({o, o - 4, o - 8} & r)
                if ok: struct.pack_into('<I', b, a, 0); patched += 1
                else: left.append('%s+%#x (%08x %08x)' % (s['n'], o, br, d))
        if patched: open(p, 'wb').write(b)
        print('%s: break 7 found %d, patched %d, left %d%s' % (p, found, patched, len(left), (': ' + ', '.join(left)) if left else ''))
        tot[0] += found; tot[1] += patched; tot[2] += len(left)
    print('nobrk49: %d objects, break 7 found %d, patched %d, left %d' % (len(sys.argv) - 1, tot[0], tot[1], tot[2]))

if __name__ == '__main__':
    main()
