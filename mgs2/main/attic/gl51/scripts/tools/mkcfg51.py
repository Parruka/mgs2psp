"""mkcfg51.py (gl51; attic/gl51/state.md 8): cfg/mgs2_gl51.cfg = build_gl50/cfg/mgs2_gl50.cfg with gl51's header and these lines changed
(each with a '# gl51' note above it): MGS2_OPT2_CYCLE (tools/sched51.py: lever R in the dry half-rate turns t70-t74 instead of t66 t68 t71
t73 t76) and MGS2_M51_CYCLE added (new key).  Every other line gl50's; the other cycles are checked equal to gl50's."""
import sys, subprocess
R = '/home/claude/main/build_gl51/'
src = open('/home/claude/main/build_gl50/cfg/mgs2_gl50.cfg').read().split('\n')
ks = dict(l.split('=', 1) for l in subprocess.run([sys.executable, '-I', R + 'tools/sched51.py', 'keys'], capture_output=True, text=True, check=True).stdout.split())
HDR = '''# gl51 (2026-11-30; a SPEED MEASUREMENT like gl48-gl50: the end of the run switches things on and off in turns, on purpose; the
# picture and the game differ from the full game there by design.  Read README.txt first.)
# gl50's file with these changes, each marked 'gl51' where it stands; no other setting changed:
#  1. M51 (new in the EBOOT; MGS2_M51_CYCLE, one hex digit a turn): bit 1 the textures answered by their record within a picture, bit 2
#     the native groups' A+D packets decoded in line; each proven on the PC (same game state, same GE list in every frame).
#     M51 1 in t66 t71, M51 3 (1 + 2) in t68 t73 t76 t79; 0 everywhere else.
#  2. LEVER R (gl50's): on in the dry half-rate turns t70-t74 (was t66 t68 t71 t73 t76).
#  3. New log line (no key): 'm51 vb ...' a turn.
# The game's state hash is gl50's everywhere (hashref.txt = gl50's: the same pokes, dry turns and pad).
# gl50's notes follow.'''
NOTE = {'MGS2_OPT2_CYCLE': '80 turns: gl50\'s words with bit 30 (lever R) set in t70-t74 only'}
SAME = ['MGS2_OPT_CYCLE', 'MGS2_HALF_CYCLE', 'MGS2_POKE', 'MGS2_BOUND_CYCLE', 'MGS2_NGE_CYCLE', 'MGS2_NAT_F1_CYCLE', 'MGS2_DIG_CYCLE', 'MGS2_XP_CYCLE']
out = HDR.split('\n'); done = set()
for l in src:
    k = l.split('=', 1)[0]
    if k in SAME: assert l == k + '=' + ks[k], k; out.append(l); continue
    if k in NOTE:
        old = l.split('=', 1)[1]; new = ks[k]; o, n = old.split(','), new.split(',')
        assert len(o) == len(n) == 80
        for t in range(80): assert int(n[t], 16) & ~0x40000000 == int(o[t], 16) & ~0x40000000, t
        out += ['# gl51: %s (was: %s)' % (NOTE[k], l[:200] + ' ...'), k + '=' + new]; done.add(k)
        out += ['# gl51: M51 a turn (hex; 1 texture by record, 2 A+D packets in line; tools/sched51.py)', 'MGS2_M51_CYCLE=' + ks['MGS2_M51_CYCLE']]
        continue
    if k in ('MGS2_M51', 'MGS2_M51_CYCLE', 'MGS2_M51_CHK'): raise SystemExit('gl50 cfg has ' + k)
    out.append(l)
assert done == set(NOTE), done
for k in list(NOTE) + SAME + ['MGS2_M51_CYCLE', 'MGS2_OPT2', 'MGS2_ENDTEST']: assert sum(1 for l in out if l.startswith(k + '=')) == 1, k
assert 'MGS2_ENDTEST=0' in out and 'MGS2_OPT2=a01ff9ff' in out
open(R + 'cfg/mgs2_gl51.cfg', 'w').write('\n'.join(out))
print('keys', sum(1 for l in out if l.startswith('MGS2_')), 'lines', len(out), 'changed', len(done) + 1)
