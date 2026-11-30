"""mkemu49.py (gl49: build_gl48/tools/mkemu48.py on the gl49 cfg; the pokes and the dry words stay in every variant, so fh0's reference is
the twin arm h049): the emulator test variants of cfg/mgs2_gl49.cfg in cfg_emu/ (each change marked 'gl49 test key'):
  mgs2_gl49_xpchk.cfg  + MGS2_XP_CHECK=1 (the XP check in every plan)                                   (f3; reference: the twin's sch49)
  mgs2_gl49_h1.cfg     digests in every frame from 24,000 (MGS2_GL_DIG=24000:32000, MGS2_DIG_CYCLE all 0) (fh1; the twin's sch49d)
  mgs2_gl49_h0.cfg     h1 with nothing native (MGS2_NGE_CYCLE all 0) and option B, V44 and gl45's cuts off in every turn
                       (MGS2_OPT2_CYCLE all e01ff9ff): the heap gate's pair                               (fh0; the twin's h049)"""
R = '/home/claude/main/build_gl49/'
src = open(R + 'cfg/mgs2_gl49.cfg').read().split('\n')
def sub(lines, key, val, note='was'):
    out = []; n = 0
    for l in lines:
        if l.startswith(key + '='):
            out.append('# gl49 test key (%s: %s)' % (note, l)); out.append(key + '=' + val); n += 1
        else: out.append(l)
    assert n == 1, (key, n); return out
def val(lines, key): return [l for l in lines if l.startswith(key + '=')][0].split('=', 1)[1]
x = list(src); i = max(k for k, l in enumerate(x) if l.strip()); x[i + 1:i + 1] = ['# gl49 test key', 'MGS2_XP_CHECK=1']
open(R + 'cfg_emu/mgs2_gl49_xpchk.cfg', 'w').write('\n'.join(x))
h1 = sub(src, 'MGS2_GL_DIG', '24000:32000'); h1 = sub(h1, 'MGS2_DIG_CYCLE', '0' * len(val(src, 'MGS2_DIG_CYCLE')))
open(R + 'cfg_emu/mgs2_gl49_h1.cfg', 'w').write('\n'.join(h1))
h0 = sub(h1, 'MGS2_NGE_CYCLE', '0' * len(val(src, 'MGS2_NGE_CYCLE')), 'the delivery file has')
h0 = sub(h0, 'MGS2_OPT2_CYCLE', ','.join(['e01ff9ff'] * len(val(src, 'MGS2_OPT2_CYCLE').split(','))), 'the delivery file has')
open(R + 'cfg_emu/mgs2_gl49_h0.cfg', 'w').write('\n'.join(h0))
for n, l in (('xpchk', x), ('h1', h1), ('h0', h0)): print(n, sum(1 for s in l if s.startswith('MGS2_')), 'keys')
