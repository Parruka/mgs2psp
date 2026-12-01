"""mkcfg53.py (gl53; attic/gl53/state.md): cfg/mgs2_gl53.cfg (delivery) and cfg/mgs2_gl53m.cfg (MODEL ONLY: the ship left out, M51 0x40,
in t68 t73) = build_gl52/cfg/mgs2_gl52.cfg with gl53's header and MGS2_M51_CYCLE / MGS2_N52_CYCLE from tools/sched53.py (each with a
'# gl53' note above it).  Every other line gl52's; the other cycles are checked equal to sched53.py's keys."""
import sys, subprocess
R = '/home/claude/main/build_gl53/'
src = open('/home/claude/main/build_gl52/cfg/mgs2_gl52.cfg').read().split('\n')
def ks(arg): return dict(l.split('=', 1) for l in subprocess.run([sys.executable, '-I', R + 'tools/sched53.py', arg], capture_output=True, text=True, check=True).stdout.split())
HDR = '''# gl53%s (2026-12-01; a SPEED MEASUREMENT like gl48-gl52: the end of the run switches things on and off in turns, on purpose; the
# picture and the game differ from the full game there by design.  Read README.txt first.)
# gl52's file (not delivered on its own) with these changes, each marked 'gl53' where it stands; no other setting changed:
#  1. S53 (new in the EBOOT; M51 bit 0x10 in MGS2_M51_CYCLE): the ship (chain 3) drawn from GE batches made from cooked states and
#     learnt textures, the PS2 state brought up to date once a run, proven on the PC (same game state, same GE list in every frame).
#     On (0x10 alone) in %s; with N52 and M51 1+2 (0x13 + N52) in t79.
#  2. N52 (gl52's): on in t79 only.  M51 1+2 (gl51's): in t79 only.  LEVER R (gl50's): on in t70-t74 (as gl52).
#  3. New log lines (no key): 's53 vb ...' a turn (runs drawn, groups, declines).
# The game's state hash is gl50's everywhere (hashref.txt = gl50's: the same pokes, dry turns and pad).
# gl52's notes follow.'''
SAME = ['MGS2_OPT_CYCLE', 'MGS2_OPT2_CYCLE', 'MGS2_HALF_CYCLE', 'MGS2_POKE', 'MGS2_BOUND_CYCLE', 'MGS2_NGE_CYCLE', 'MGS2_NAT_F1_CYCLE', 'MGS2_DIG_CYCLE', 'MGS2_XP_CYCLE']
for arg, out_name, tag, on in (('keys', 'mgs2_gl53.cfg', '', 't66 t68 t71 t73 t76'),
                               ('keysm', 'mgs2_gl53m.cfg', ' MODEL ONLY (never for the PSP: M51 0x40 in t68 t73 leaves the ship out)', 't66 t71 t76')):
    k_ = ks(arg); out = (HDR % (tag, on)).split('\n'); done = 0
    for l in src:
        k = l.split('=', 1)[0]
        if k in SAME: assert l == k + '=' + k_[k], k; out.append(l); continue
        if k == 'MGS2_M51_CYCLE':
            out[-1:] = ['# gl53: M51 a turn (hex; 1 texture by record, 2 A+D packets in line, 0x10 S53%s; tools/sched53.py; was: %s)' % (
                        ', 0x40 the ship left out (model only)' if arg == 'keysm' else '', l[:100]), k + '=' + k_[k]]
            done += 1; continue
        if k == 'MGS2_N52_CYCLE':
            out[-1:] = ['# gl53: N52 a turn (1: the people natively; tools/sched53.py)', k + '=' + k_[k]]; done += 1; continue
        out.append(l)
    assert done == 2, done
    for k in SAME + ['MGS2_M51_CYCLE', 'MGS2_N52_CYCLE', 'MGS2_OPT2', 'MGS2_ENDTEST']: assert sum(1 for l in out if l.startswith(k + '=')) == 1, k
    assert 'MGS2_ENDTEST=0' in out and 'MGS2_OPT2=a01ff9ff' in out
    open(R + 'cfg/' + out_name, 'w').write('\n'.join(out))
    print(out_name, 'keys', sum(1 for l in out if l.startswith('MGS2_')), 'lines', len(out))
