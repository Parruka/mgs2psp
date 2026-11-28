"""mkcfg48.py (gl48): cfg/mgs2_gl48.cfg = build_gl47/cfg/mgs2_gl47.cfg with gl48's header, MGS2_OPT2_CYCLE from tools/sched48.py (every turn
from t55 K-N2BV + ALL, effff9ff) and the new line MGS2_POKE (the wait word's turns), the new key MGS2_GL_STEPHOOK=29500 (psp/xl_psp.c, boot/xlive_chk.c; added 22:00 UTC);
every other line gl47's.  Checks that every other
sched48 key equals gl47's line."""
import sys, subprocess
sys.path.insert(0, '/home/claude/main/build_gl48/tools'); import sched48 as S48
R = '/home/claude/main/build_gl48/'
src = open('/home/claude/main/build_gl47/cfg/mgs2_gl47.cfg').read().split('\n')
ks = dict(l.split('=', 1) for l in subprocess.run([sys.executable, '-I', R + 'tools/sched48.py', 'keys'], capture_output=True, text=True, check=True).stdout.split())
HDR = '''# gl48 (2026-11-28; a SPEED PROBE: the end of the run is played at HALF RATE in turns, on purpose, with the game's own mechanism and
# NONE of the half-rate fixes: Snake, the guards and the rain are slow there.  The picture is not wrong, the game is slow.)
# gl47's file with these changes, each marked 'gl48' where it stands; no other setting changed:
#  1. MGS2_OPT2_CYCLE: from t55 (vb 29,500) every turn is K-N2BV + ALL (effff9ff, every cut on, as gl45's rain ALL turns).
#  2. New line MGS2_POKE (the harness's existing dev key, boot.c ee_poke, at most 8 entries): at the start of the named vblanks the game's
#     wait word 0x18db74 (the minimum vblanks a game step lasts; the in-engine cutscenes set it to 2) is set: 2 at vb 29,600, 29,800,
#     30,000, 30,200 (half rate: one game step a picture), 0 at 29,700, 29,900, 30,100, 30,300 (full rate, the deck's own value).
#     log.txt has a 'poke: vb N 0018db74 = W' line for each, steps.csv's 'wait' column the word at every vblank.
#     Turns: t55 F, t56 H, t57 F, t58 H, t59 F, t60 H, t61 F, t62 H, t63 F, then F to the end (H half rate, F full rate).
# The game's state hash is gl45's to vb 29,500 (that vblank's hash is taken before the turn's first step); from vb 30,000 on hashref.txt
# is gl48's own (the PC twin with these keys).  Digests in t67 as gl45 (full rate again, after the probe).
#  3. vblanks 30800 (gl47: 31400): the run ends after t67.  After the probe the guards are where the full-rate route never had them, and
#     at vb 30,895 the game calls a guard function (0x242600) this build's reduced translation does not hold (the PC twin with these keys
#     stops there: 'missing function 242600'; the half-rate study's twin met the same one at 30,976).  So t68-t73 (the walk) and the
#     digest turn t73 are not run; the shots listed after vb 30,800 are not taken.
#  4. New line MGS2_GL_STEPHOOK=29500 (new in gl48's EBOOT, psp/xl_psp.c; the PC twin's boot/xlive_chk.c the same): from the hook of
#     vb 29,500, a hook after a vblank WITHOUT a game step (no draw-pipeline call: at the wait word 2 every second vblank) keeps the
#     picture's frame open (no end, no begin).  At the wait word 2 a step's transfers come with the NEXT step, one vblank later than at
#     full rate, so without it every frame of a half-rate turn ended before its transfers came and was EMPTY (the opening's in-engine
#     cutscenes have the same: gl47's twin and emulator, attic/gl48/state.md).  At full rate every vblank has a step: no change.  Before
#     vb 29,500 nothing changes (gl47's code path).  log.txt: 'picture: gl48 MGS2_GL_STEPHOOK from vb 29500: ...' lines.
# gl47's notes follow.'''
out = HDR.split('\n'); n = 0
for l in src:
    k = l.split('=', 1)[0]
    if k == 'MGS2_OPT2_CYCLE':
        out += ['# gl48: K-N2BV + ALL (effff9ff) in every turn from t55 (was: %s)' % ','.join(l.split('=', 1)[1].split(',')[55:]),
                'MGS2_OPT2_CYCLE=' + ks['MGS2_OPT2_CYCLE'],
                '# gl48: the wait word 0x18db74 in turns (2 = half rate in t56, t58, t60, t62; 0 = full rate again from t57, t59, t61, t63)',
                'MGS2_POKE=' + ks['MGS2_POKE'],
                '# gl48: from the hook of vb 29,500 a hook after a vblank without a game step keeps the frame open (header, item 4)',
                'MGS2_GL_STEPHOOK=%d' % S48.PVB]; n += 1; continue
    if l == 'vblanks 31400':
        out += ['# gl48: the run ends after t67 (was: vblanks 31400): the game reaches a function the build does not hold at vb 30,895', 'vblanks 30800']; n += 1; continue
    if k in ks and k != 'MGS2_POKE': assert l == k + '=' + ks[k], k
    out.append(l)
assert n == 2 and sum(1 for l in out if l.startswith('MGS2_POKE=')) == 1 and sum(1 for l in out if l.startswith('MGS2_GL_STEPHOOK=')) == 1
assert not any(l.startswith('MGS2_GL_STEPHOOK=') for l in src)
open(R + 'cfg/mgs2_gl48.cfg', 'w').write('\n'.join(out))
print('keys', sum(1 for l in out if l.startswith('MGS2_')), 'lines', len(out))
