"""mkcfg50.py (gl50; attic/gl50/state.md): cfg/mgs2_gl50.cfg = build_gl49/cfg/mgs2_gl49.cfg with gl50's header and these lines changed (each
with a '# gl50' note above it): MGS2_OPT2_CYCLE (tools/sched50.py: t0-t64 gl49's words with bit 30 clear, then lever R in turns),
MGS2_OPT2 (bit 30 clear), MGS2_HALF_CYCLE (the dry turns t70-t74 and t79), MGS2_POKE (half rate from 30,500, full from 31,500),
MGS2_ENDTEST=0.  Every other line gl49's; the other cycles are checked equal to gl49's."""
import sys, subprocess
R = '/home/claude/main/build_gl50/'
src = open('/home/claude/main/build_gl49/cfg/mgs2_gl49.cfg').read().split('\n')
ks = dict(l.split('=', 1) for l in subprocess.run([sys.executable, '-I', R + 'tools/sched50.py', 'keys'], capture_output=True, text=True, check=True).stdout.split())
HDR = '''# gl50 (2026-11-30; a SPEED MEASUREMENT like gl48 / gl49: the end of the run switches things on and off in turns, on purpose; the
# picture and the game differ from the full game there by design.  Read README.txt first.)
# gl49's file with these changes, each marked 'gl50' where it stands; no other setting changed:
#  1. LEVER R (new in the EBOOT; bit 30 of the MGS2_OPT2_CYCLE word, 0x40000000): the Media Engine passes the radar lines' (chain 10)
#     items whose VU writes a later item writes again, with the same picture and state (proven on the PC).  On in t66 t68 (half rate),
#     t71 t73 (dry, half rate), t76 (full rate); off everywhere else.  Bit 30 was unused by gl49 (set in all its words): off now.
#  2. The rain wait from vb 30,500 (Snake still standing; pad.txt = gl49's): half rate t65-t74 (MGS2_POKE 30,500 = 2), the dry turns
#     t70-t74 (MGS2_HALF_CYCLE 3eb), full rate t75-t77 (MGS2_POKE 31,500 = 0), then gl49's walk t78 / t79 with digests.
#  3. MGS2_ENDTEST=0: no crash-catcher test at the end screen (gl49: 1).
#  4. New log lines (no key): 'memory at start (gl50)', 'people np6 split', 'lever r'.
# The game's state hash is gl49's to vb 30,500; from vb 30,600 on, hashref.txt is gl50's own (the PC twin with these keys and pad).
# gl49's notes follow.'''
NOTE = {
 'MGS2_OPT2_CYCLE': '80 turns: gl49\'s words with bit 30 clear (lever R off), except t66 t68 t71 t73 t76 (bit 30 set: lever R on)',
 'MGS2_HALF_CYCLE': '80 turns: b except the dry turns t70-t74 and t79: 3eb',
 'MGS2_POKE': '10 entries: gl48\'s 8, then 30500 = 2 (half rate from t65) and 31500 = 0 (full rate from t75)'}
SAME = ['MGS2_OPT_CYCLE', 'MGS2_BOUND_CYCLE', 'MGS2_NGE_CYCLE', 'MGS2_NAT_F1_CYCLE', 'MGS2_DIG_CYCLE', 'MGS2_XP_CYCLE']
out = HDR.split('\n'); done = set()
for l in src:
    k = l.split('=', 1)[0]
    if k in SAME: assert l == k + '=' + ks[k], k; out.append(l); continue
    if k in NOTE:
        old = l.split('=', 1)[1]; new = ks[k]
        if k == 'MGS2_OPT2_CYCLE':
            o, n = old.split(','), new.split(',')
            assert len(o) == len(n) == 80
            for t in range(80): assert int(n[t], 16) & ~0x40000000 == int(o[t], 16) & ~0x40000000, t
        out += ['# gl50: %s (was: %s)' % (NOTE[k], l if len(l) < 400 else l[:200] + ' ...'), k + '=' + new]; done.add(k); continue
    if l == 'MGS2_OPT2=e01ff9ff':
        out += ['# gl50: bit 30 (lever R) clear (was: MGS2_OPT2=e01ff9ff)', 'MGS2_OPT2=a01ff9ff']; done.add('MGS2_OPT2'); continue
    if l == 'MGS2_ENDTEST=1':
        out += ['# gl50: the end test off (was: MGS2_ENDTEST=1)', 'MGS2_ENDTEST=0']; done.add('MGS2_ENDTEST'); continue
    out.append(l)
assert done == set(NOTE) | {'MGS2_OPT2', 'MGS2_ENDTEST'}, done
for k in list(NOTE) + SAME + ['MGS2_OPT2', 'MGS2_ENDTEST']: assert sum(1 for l in out if l.startswith(k + '=')) == 1, k
open(R + 'cfg/mgs2_gl50.cfg', 'w').write('\n'.join(out))
print('keys', sum(1 for l in out if l.startswith('MGS2_')), 'lines', len(out), 'changed', len(done))
