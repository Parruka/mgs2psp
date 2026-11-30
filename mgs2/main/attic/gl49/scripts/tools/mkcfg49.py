"""mkcfg49.py (gl49; attic/gl49/state.md): cfg/mgs2_gl49.cfg = build_gl48/cfg/mgs2_gl48.cfg with gl49's header and these lines changed
(each with a '# gl49' note above it): vblanks 32000; the eight turn cycles to 80 turns from tools/sched49.py (t0-t64 gl48's words, then
the dry turns); MGS2_POKE with 10 entries; MGS2_GL_SHOT (gl48's to 29,502, then 31,850 and 31,950); MGS2_GL_LIVE 31800:32000:25:8 (the
walk, as gl48's 30500:31400 was); MGS2_GL_DIG 29490:32000 (the walk's digest turns t78 and t79); the new key MGS2_ENDTEST=1.  Every
other line gl48's.  Checks: every cycle has 80 entries and its first 65 (t0-t64) equal gl48's (gl48's t65-t73 were the walk)."""
import sys, subprocess
sys.path.insert(0, '/home/claude/main/build_gl49/tools'); import sched49 as S49
R = '/home/claude/main/build_gl49/'
src = open('/home/claude/main/build_gl48/cfg/mgs2_gl48.cfg').read().split('\n')
ks = dict(l.split('=', 1) for l in subprocess.run([sys.executable, '-I', R + 'tools/sched49.py', 'keys'], capture_output=True, text=True, check=True).stdout.split())
HDR = '''# gl49 (2026-11-30; a SPEED MEASUREMENT like gl48: the end of the run switches things on and off in turns, on purpose; the picture
# and the game differ from the full game there by design.  Read README.txt first.)
# gl48's file with these changes, each marked 'gl49' where it stands; no other setting changed:
#  1. FREEZE GUARDS (new in the EBOOT, no key; nothing for you to set): every thread the program makes runs with the FPU's exception
#     enables OFF (the game thread keeps its own setting, 0x01000001); the flags an FPU operation raises are logged per thread every
#     window ('fpu49' lines) and at the end; a zero divisor in our 64-bit divisions is answered without a trap and logged ('div49').
#  2. New key MGS2_ENDTEST=1: AT THE END SCREEN, after every log and the black box are written and closed, a self-test of the crash
#     catcher (MGS2_EXC=3): two deliberate exceptions in a helper thread, an FPU 0/0 and a 'break'.  Two red crash records appear on
#     the screen ON PURPOSE (each with a green 'END TEST, planned' note); endtest.txt says whether the catcher took each.  No button.
#     If the catcher does not take one, the PSP may stop at the end screen: hold POWER to switch it off; nothing is lost then.  0 = off.
#  3. The DRY-DECK turns: in the rain wait after gl48's probe, turns with NO rain, no sea, still lamps, still ropes, no thunder flash and
#     no chimney smoke (MGS2_HALF_CYCLE words 3eb), at full rate (t65, t67, t69) and at half rate (t72, t74, t76; MGS2_POKE sets the wait
#     word 2 at vb 31,100 and 0 at 31,800), each between plain turns of its rate; and on the walk t79 (t78 plain), both with digests.
#  4. The pad (pad.txt, new): every event after vb 30,500 moved 1,300 vblanks later, so Snake stands in the rain wait to vb 31,800
#     (gl48: to 30,500) and walks from 31,801.  Lines to vb 30,500 = gl48's.
#  5. vblanks 32000 (gl48: 30800): the run ends after t79.  The eight turn cycles have 80 turns (t0-t64 gl48's words).
#  6. MGS2_GL_SHOT: gl48's shots to 29,502, then 31,850 (t78) and 31,950 (t79, dry); MGS2_GL_LIVE on the walk 31800:32000:25:8;
#     MGS2_GL_DIG to 32,000.
#  7. deck 29500 (gl48: 24000): steps.csv and the end's deck summary start at the probe (vb 29,501), the turns the reader uses; the
#     window lines still cover every turn.  It keeps the memory the record takes (about 56 bytes a step) to 140 KB.
# The game's state hash is gl48's to vb 30,500; from vb 30,600 on, hashref.txt is gl49's own (the PC twin with these keys and pad):
# the dry turns change what the game computes (the guards' dice too), by design.
# gl48's notes follow.'''
NOTE = {
 'MGS2_OPT_CYCLE': '80 turns (gl48: 74), all ffffffff as gl48\'s',
 'MGS2_OPT2_CYCLE': '80 turns: t0-t64 gl48\'s words, t65-t79 K-N2BV + ALL (effff9ff) as gl48\'s t55-t73',
 'MGS2_POKE': '10 entries: gl48\'s 8 (the probe t56-t62), then 31100 = 2 (half rate from t71) and 31800 = 0 (full rate from t78); entries 9 and 10 by the EBOOT\'s gl49 unit',
 'MGS2_HALF_CYCLE': '80 turns: b (gl48\'s) except the dry turns t65 t67 t69 t72 t74 t76 t79: 3eb (b + the dry bits 0x3e0)',
 'MGS2_BOUND_CYCLE': '80 turns (t74-t79 as t73: 4)', 'MGS2_NGE_CYCLE': '80 turns (t74-t79 as t73: 2)', 'MGS2_NAT_F1_CYCLE': '80 turns (all 1)',
 'MGS2_DIG_CYCLE': '80 turns: digests on (0) in t78 and t79 (the walk); gl48\'s t67 and t73 (now the dry rain wait and a plain H turn) off',
 'MGS2_XP_CYCLE': '80 turns: 7 in t78 and t79 (the digest turns), 3 elsewhere'}
NEW = {'MGS2_GL_SHOT': ','.join(str(s) for s in S49.SHOTS), 'MGS2_GL_LIVE': '31800:32000:25:8', 'MGS2_GL_DIG': '29490:32000'}
NEWN = {'MGS2_GL_SHOT': 'gl48\'s shots to 29,502, then 31850 (t78) and 31950 (t79, dry): the later ones were gl48\'s walk, now at 31,801',
        'MGS2_GL_LIVE': 'live captures on the walk (gl48: 30500:31400, gl48\'s walk)', 'MGS2_GL_DIG': 'to 32,000 (the digest turns t78, t79)'}
out = HDR.split('\n'); done = set()
for l in src:
    k = l.split('=', 1)[0]
    if l == 'vblanks 30800':
        out += ['# gl49: the run ends after t79 (was: vblanks 30800)', 'vblanks 32000']; done.add('vblanks'); continue
    if l == 'deck 24000':
        out += ['# gl49: the timed steps\' record (steps.csv) and the end\'s deck summary from the probe (t55, vb 29,501), the reader\'s turns; '
                'a record of 8,000 steps from 24,000 left 15 KB of room at the heap\'s highest point (gate 32 KB; gl48: 91 KB) (was: deck 24000)',
                'deck 29500']; done.add('deck'); continue
    if k in ks:
        old = l.split('=', 1)[1]; new = ks[k]
        if k == 'MGS2_POKE': assert new.startswith(old + ','), k
        elif k == 'MGS2_OPT_CYCLE': assert new.startswith(old), k
        elif ',' in old: assert new.split(',')[:65] == old.split(',')[:65] and len(new.split(',')) == 80, k
        else: assert new[:65] == old[:65] and len(new) == 80, (k, old[:65], new[:65])
        if l == k + '=' + new: out.append(l); continue
        out += ['# gl49: %s (was: %s)' % (NOTE[k], l if len(l) < 400 else l[:200] + ' ...'), k + '=' + new]; done.add(k); continue
    if k in NEW:
        out += ['# gl49: %s (was: %s)' % (NEWN[k], l), k + '=' + NEW[k]]; done.add(k); continue
    out.append(l)
i = max(k for k, l in enumerate(out) if l.strip())
out[i + 1:i + 1] = ['# gl49: the crash catcher\'s end test at the end screen, after every log is closed (header, item 2); 0 = off', 'MGS2_ENDTEST=1']
need = {'vblanks', 'deck', 'MGS2_GL_SHOT', 'MGS2_GL_LIVE', 'MGS2_GL_DIG'} | set(NOTE)
assert done == need, (need - done, done - need)
for k in list(NOTE) + list(NEW) + ['MGS2_ENDTEST']: assert sum(1 for l in out if l.startswith(k + '=')) == 1, k
assert not any(l.startswith('MGS2_ENDTEST=') for l in src)
open(R + 'cfg/mgs2_gl49.cfg', 'w').write('\n'.join(out))
print('keys', sum(1 for l in out if l.startswith('MGS2_')), 'lines', len(out), 'changed', len(done), 'new 1')
