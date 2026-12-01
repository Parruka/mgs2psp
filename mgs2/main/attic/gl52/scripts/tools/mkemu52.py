"""mkemu51.py (gl51: mkemu50.py with build_gl52 and the gl51 cfg) mkemu50.py (gl50: mkemu49.py on the gl50 cfg; fh0's words a01ff9ff (lever R off), the twin arm h050) mkemu49.py (gl49: build_gl48/tools/mkemu48.py on the gl49 cfg; the pokes and the dry words stay in every variant, so fh0's reference is
the twin arm h049): the emulator test variants of cfg/mgs2_gl52.cfg in cfg_emu/ (each change marked 'gl49 test key'):
  mgs2_gl52_xpchk.cfg  + MGS2_XP_CHECK=1 (the XP check in every plan)                                   (f3; reference: the twin's sch49)
  mgs2_gl52_h1.cfg     digests in every frame from 24,000 (MGS2_GL_DIG=24000:32000, MGS2_DIG_CYCLE all 0) (fh1; the twin's sch49d)
  mgs2_gl52_h0.cfg     h1 with nothing native (MGS2_NGE_CYCLE all 0) and option B, V44 and gl45's cuts off in every turn
                       (MGS2_OPT2_CYCLE all e01ff9ff): the heap gate's pair                               (fh0; the twin's h049)
  gl50: mgs2_gl52_ge2e.cfg  + MGS2_GE2_EARLY=1 (the second frame memory taken at main's start: its cost on the heap)  (fe; the twin's sch50)"""
R = '/home/claude/main/build_gl52/'
src = open(R + 'cfg/mgs2_gl52.cfg').read().split('\n')
def sub(lines, key, val, note='was'):
    out = []; n = 0
    for l in lines:
        if l.startswith(key + '='):
            out.append('# gl51 test key (%s: %s)' % (note, l)); out.append(key + '=' + val); n += 1
        else: out.append(l)
    assert n == 1, (key, n); return out
def val(lines, key): return [l for l in lines if l.startswith(key + '=')][0].split('=', 1)[1]
x = list(src); i = max(k for k, l in enumerate(x) if l.strip()); x[i + 1:i + 1] = ['# gl51 test key', 'MGS2_XP_CHECK=1']
open(R + 'cfg_emu/mgs2_gl52_xpchk.cfg', 'w').write('\n'.join(x))
h1 = sub(src, 'MGS2_GL_DIG', '24000:32000'); h1 = sub(h1, 'MGS2_DIG_CYCLE', '0' * len(val(src, 'MGS2_DIG_CYCLE')))
open(R + 'cfg_emu/mgs2_gl52_h1.cfg', 'w').write('\n'.join(h1))
h0 = sub(h1, 'MGS2_NGE_CYCLE', '0' * len(val(src, 'MGS2_NGE_CYCLE')), 'the delivery file has')
h0 = sub(h0, 'MGS2_OPT2_CYCLE', ','.join(['a01ff9ff'] * len(val(src, 'MGS2_OPT2_CYCLE').split(','))), 'the delivery file has')
open(R + 'cfg_emu/mgs2_gl52_h0.cfg', 'w').write('\n'.join(h0))
ge = list(src); i = max(k for k, l in enumerate(ge) if l.strip()); ge[i + 1:i + 1] = ['# gl51 test key (MGS2_GE2_EARLY: the second frame memory taken at main\'s start)', 'MGS2_GE2_EARLY=1']
open(R + 'cfg_emu/mgs2_gl52_ge2e.cfg', 'w').write('\n'.join(ge))
for n, l in (('xpchk', x), ('h1', h1), ('h0', h0), ('ge2e', ge)): print(n, sum(1 for s in l if s.startswith('MGS2_')), 'keys')
