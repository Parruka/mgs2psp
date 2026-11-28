"""mkemu47.py (gl47: mkemu46.py on the gl47 cfg, + the DEV fake stop / fake fault variants; gl46: mkemu45.py on gl46 cfg; gl45:): the emulator test variants of cfg/mgs2_gl47.cfg in cfg_emu/, as build_gl42/cfg_emu (each change marked 'gl47 test key'):
  mgs2_gl45_xpchk.cfg  + MGS2_XP_CHECK=1 (the XP check in every plan)
  mgs2_gl45_h1.cfg     digests in every frame from 24,000 (MGS2_GL_DIG=24000:31400, MGS2_DIG_CYCLE all 0), the package's turns
  mgs2_gl45_h0.cfg     h1 with nothing native (MGS2_NGE_CYCLE all 0) and option B, V44 and gl45's cuts off in every turn (MGS2_OPT2_CYCLE all e01ff9ff):
                       gl38's state hash (hashref_gl38), the heap gate's pair"""
import re
R = '/home/claude/main/build_gl47/'
src = open(R + 'cfg/mgs2_gl47.cfg').read().split('\n')
def sub(lines, key, val, note='was'):
    out = []; n = 0
    for l in lines:
        if l.startswith(key + '='):
            out.append('# gl47 test key (%s: %s)' % (note, l)); out.append(key + '=' + val); n += 1
        else: out.append(l)
    assert n == 1, (key, n); return out
def val(lines, key): return [l for l in lines if l.startswith(key + '=')][0].split('=', 1)[1]
x = list(src); i = max(k for k, l in enumerate(x) if l.strip()); x[i + 1:i + 1] = ['# gl47 test key', 'MGS2_XP_CHECK=1']
open(R + 'cfg_emu/mgs2_gl47_xpchk.cfg', 'w').write('\n'.join(x))
h1 = sub(src, 'MGS2_GL_DIG', '24000:31400'); h1 = sub(h1, 'MGS2_DIG_CYCLE', '0' * len(val(src, 'MGS2_DIG_CYCLE')))
open(R + 'cfg_emu/mgs2_gl47_h1.cfg', 'w').write('\n'.join(h1))
h0 = sub(h1, 'MGS2_NGE_CYCLE', '0' * len(val(src, 'MGS2_NGE_CYCLE')), 'the delivery file has')
h0 = sub(h0, 'MGS2_OPT2_CYCLE', ','.join(['e01ff9ff'] * len(val(src, 'MGS2_OPT2_CYCLE').split(','))), 'the delivery file has')
open(R + 'cfg_emu/mgs2_gl47_h0.cfg', 'w').write('\n'.join(h0))

# gl47: the DEV fake stops (as gl46's by hand: vblanks 3400, MGS2_WIT_FAKE) and the fake fault (MGS2_WIT_FAKE_FAULT=1: the stand-in's
# start-again path, view 1 left out, so the stand-in paints through view 2, its uncached VRAM)
def fake(lines, vb, ff=None):
    y = list(lines); n = [k for k, l in enumerate(y) if l == 'vblanks 31400']; assert len(n) == 1
    y[n[0]] = 'vblanks 3400'
    k = [k for k, l in enumerate(y) if l == 'MGS2_WIT=1']; assert len(k) == 1
    y[k[0] + 1:k[0] + 1] = ['MGS2_WIT_FAKE=%d' % vb] + (['MGS2_WIT_FAKE_FAULT=%d' % ff] if ff is not None else [])
    return y
open(R + 'cfg_emu/mgs2_gl47_fake3050.cfg', 'w').write('\n'.join(fake(src, 3050)))
open(R + 'cfg_emu/mgs2_gl47_fake3150.cfg', 'w').write('\n'.join(fake(src, 3150)))
open(R + 'cfg_emu/mgs2_gl47_ff1_3050.cfg', 'w').write('\n'.join(fake(src, 3050, 1)))
