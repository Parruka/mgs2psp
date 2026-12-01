"""bmpdiff52.py DIR_A DIR_B (gl52): the emulator's pictures (shot_*.bmp, live_*.bmp) present in both folders compared by IMAGE DATA (the
pixel rows, not the file): for each, the size, the pixels that differ (any channel) and the largest channel difference.  Numbers only;
the pictures stay in the container."""
import sys, os, struct
def px(p):
    b = open(p, 'rb').read()
    assert b[:2] == b'BM', p
    off = struct.unpack_from('<I', b, 10)[0]; w, h = struct.unpack_from('<ii', b, 18); bpp = struct.unpack_from('<H', b, 28)[0]
    bp = bpp // 8; row = (w * bp + 3) & ~3; H = abs(h)
    return w, H, bp, [b[off + y * row: off + y * row + w * bp] for y in range(H)]
a, b = sys.argv[1], sys.argv[2]; tot = 0; n = 0
names = sorted(set(os.listdir(a)) & set(os.listdir(b)), key=lambda s: (s.split('_')[0], int(s.split('_')[1].split('.')[0])))
for f in names:
    if not f.endswith('.bmp'): continue
    wa, ha, ba, ra = px(os.path.join(a, f)); wb, hb, bb, rb = px(os.path.join(b, f))
    if (wa, ha, ba) != (wb, hb, bb): print('%-18s SIZE DIFFERS %dx%dx%d vs %dx%dx%d' % (f, wa, ha, 8 * ba, wb, hb, 8 * bb)); n += 1; continue
    d = 0; mx = 0
    for x, y in zip(ra, rb):
        if x == y: continue
        for i in range(0, wa * ba, ba):
            if x[i:i + 3] != y[i:i + 3]:
                d += 1; mx = max(mx, max(abs(x[i + j] - y[i + j]) for j in range(3)))
    print('%-18s %dx%d: pixels differing %d of %d (%.4f %%), largest channel difference %d' % (f, wa, ha, d, wa * ha, 100.0 * d / (wa * ha), mx))
    tot += d; n += 1
print('pictures compared %d, pixels differing in all %d; only in %s: %s; only in %s: %s' % (n, tot, a, sorted(set(os.listdir(a)) - set(os.listdir(b))), b, sorted(set(os.listdir(b)) - set(os.listdir(a)))))
