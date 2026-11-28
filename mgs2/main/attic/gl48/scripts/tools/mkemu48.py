"""mkemu48.py (gl48: mkemu47.py on the gl48 cfg, without the DEV fake stops; the probe's MGS2_POKE stays in every variant, so fh0's reference is the twin arm h048; gl47: mkemu46.py on the gl47 cfg, + the DEV fake stop / fake fault variants; gl46: mkemu45.py on gl46 cfg; gl45:): the emulator test variants of cfg/mgs2_gl48.cfg in cfg_emu/, as build_gl42/cfg_emu (each change marked 'gl47 test key'):
  mgs2_gl45_xpchk.cfg  + MGS2_XP_CHECK=1 (the XP check in every plan)
  mgs2_gl45_h1.cfg     digests in every frame from 24,000 (MGS2_GL_DIG=24000:31400, MGS2_DIG_CYCLE all 0), the package's turns
  mgs2_gl45_h0.cfg     h1 with nothing native (MGS2_NGE_CYCLE all 0) and option B, V44 and gl45's cuts off in every turn (MGS2_OPT2_CYCLE all e01ff9ff):
                       gl38's state hash (hashref_gl38), the heap gate's pair"""
import re
R = '/home/claude/main/build_gl48/'
src = open(R + 'cfg/mgs2_gl48.cfg').read().split('\n')
def sub(lines, key, val, note='was'):
    out = []; n = 0
    for l in lines:
        if l.startswith(key + '='):
            out.append('# gl48 test key (%s: %s)' % (note, l)); out.append(key + '=' + val); n += 1
        else: out.append(l)
    assert n == 1, (key, n); return out
def val(lines, key): return [l for l in lines if l.startswith(key + '=')][0].split('=', 1)[1]
x = list(src); i = max(k for k, l in enumerate(x) if l.strip()); x[i + 1:i + 1] = ['# gl48 test key', 'MGS2_XP_CHECK=1']
open(R + 'cfg_emu/mgs2_gl48_xpchk.cfg', 'w').write('\n'.join(x))
h1 = sub(src, 'MGS2_GL_DIG', '24000:31400'); h1 = sub(h1, 'MGS2_DIG_CYCLE', '0' * len(val(src, 'MGS2_DIG_CYCLE')))
open(R + 'cfg_emu/mgs2_gl48_h1.cfg', 'w').write('\n'.join(h1))
h0 = sub(h1, 'MGS2_NGE_CYCLE', '0' * len(val(src, 'MGS2_NGE_CYCLE')), 'the delivery file has')
h0 = sub(h0, 'MGS2_OPT2_CYCLE', ','.join(['e01ff9ff'] * len(val(src, 'MGS2_OPT2_CYCLE').split(','))), 'the delivery file has')
open(R + 'cfg_emu/mgs2_gl48_h0.cfg', 'w').write('\n'.join(h0))

