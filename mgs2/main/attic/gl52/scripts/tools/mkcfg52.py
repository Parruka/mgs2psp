"""mkcfg52.py (gl52; attic/gl52/state.md): cfg/mgs2_gl52.cfg = build_gl51/cfg/mgs2_gl51.cfg with gl52's header, MGS2_M51_CYCLE from
tools/sched52.py and MGS2_N52_CYCLE added (new key), each with a '# gl52' note above it.  Every other line gl51's (gl50's but lever R's
turns); the other cycles are checked equal to sched52.py's keys."""
import sys, subprocess
R = '/home/claude/main/build_gl52/'
src = open('/home/claude/main/build_gl51/cfg/mgs2_gl51.cfg').read().split('\n')
ks = dict(l.split('=', 1) for l in subprocess.run([sys.executable, '-I', R + 'tools/sched52.py', 'keys'], capture_output=True, text=True, check=True).stdout.split())
HDR = '''# gl52 (2026-12-01; a SPEED MEASUREMENT like gl48-gl51: the end of the run switches things on and off in turns, on purpose; the
# picture and the game differ from the full game there by design.  Read README.txt first.)
# gl51's file (not delivered on its own) with these changes, each marked 'gl52' where it stands; no other setting changed:
#  1. N52 (new in the EBOOT; MGS2_N52_CYCLE, 0 or 1 a turn): the people's groups drawn natively on the Media Engine (no PS2 state
#     emulation for them), proven on the PC (same game state, same GE list in every frame).  On in t68 t71 t73 t76 t79.
#  2. M51 (gl51's levers; MGS2_M51_CYCLE): 3 (texture by record + A+D packets in line) in t66 t73 t76 t79; 0 everywhere else.
#  3. LEVER R (gl50's): on in the dry half-rate turns t70-t74 (as gl51).
#  4. New log lines (no key): 'n52 vb ...' a turn; the people split line ends with the native runs' ends.
# The game's state hash is gl50's everywhere (hashref.txt = gl50's: the same pokes, dry turns and pad).
# gl51's notes follow.'''
SAME = ['MGS2_OPT_CYCLE', 'MGS2_OPT2_CYCLE', 'MGS2_HALF_CYCLE', 'MGS2_POKE', 'MGS2_BOUND_CYCLE', 'MGS2_NGE_CYCLE', 'MGS2_NAT_F1_CYCLE', 'MGS2_DIG_CYCLE', 'MGS2_XP_CYCLE']
out = HDR.split('\n'); done = 0
for l in src:
    k = l.split('=', 1)[0]
    if k in SAME: assert l == k + '=' + ks[k], k; out.append(l); continue
    if k == 'MGS2_M51_CYCLE':
        out[-1:] = ['# gl52: M51 a turn (hex; 1 texture by record, 2 A+D packets in line; tools/sched52.py; was: %s)' % l[:120], k + '=' + ks[k],
                    '# gl52: N52 a turn (1: the people natively; tools/sched52.py)', 'MGS2_N52_CYCLE=' + ks['MGS2_N52_CYCLE']]
        done += 1; continue
    if k in ('MGS2_N52', 'MGS2_N52_CYCLE'): raise SystemExit('gl51 cfg has ' + k)
    out.append(l)
assert done == 1
for k in SAME + ['MGS2_M51_CYCLE', 'MGS2_N52_CYCLE', 'MGS2_OPT2', 'MGS2_ENDTEST']: assert sum(1 for l in out if l.startswith(k + '=')) == 1, k
assert 'MGS2_ENDTEST=0' in out and 'MGS2_OPT2=a01ff9ff' in out
open(R + 'cfg/mgs2_gl52.cfg', 'w').write('\n'.join(out))
print('keys', sum(1 for l in out if l.startswith('MGS2_')), 'lines', len(out))
