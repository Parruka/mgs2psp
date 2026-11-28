"""mkcfg45.py OUT [pgo] [KEY=VALUE ...]: gl45's cfg from gl44's delivery cfg (build_gl44/cfg/mgs2_gl44.cfg, 1cf3d930): a gl45 header,
the schedule keys replaced by tools/sched45.py's (pgo: its 128-turn training keys and no shots), MGS2_OPT2 with B, V and gl45's cuts off
(e01ff9ff), MGS2_NGE_HPROBE=0.  Extra KEY=VALUE arguments replace a key of the same name or are appended as test keys.  -KEY removes a key."""
import sys, os, hashlib
here = os.path.dirname(os.path.abspath(__file__))
src = open('/home/claude/main/build_gl44/cfg/mgs2_gl44.cfg').read()
assert hashlib.md5(src.encode()).hexdigest()[:8] == '1cf3d930'
src = src.split('\n')
if src[-1] == '': src.pop()
args = sys.argv[2:]; pgo = bool(args) and args[0] == 'pgo'
if pgo: args = args[1:]
head = '''# gl45 (2026-11-28; a MEASUREMENT build like gl39-gl44: from vb 24,000 the turns switch things on and off, on purpose).  gl44's file
# with these changes, each marked 'gl45' where it stands; no other setting changed:
#  1. Three cuts of the main CPU's time, each behind its own bits of MGS2_OPT2 and ON only in its own turns (a bit SET = the cut on);
#     none changes anything on screen:
#       F  bit 23 (00800000): the runtime's short path for the game's scratchpad DMA transfers (runtime only; the game's state is the same
#          to the byte with it on or off).
#       P  bits 24 and 25 (03000000): in a turn with the people native, the game's own people builder returns at once on a step whose
#          picture is not shown; and the native people's reuse check uses a cheaper sum over the same words.
#       S  bits 26 and 27 (0c000000): on a step whose picture is not shown, StoreMatrixObjs (0x120860) and the sea's builder (0x13bf78)
#          return at once.  (Bit 28 was a third function, DG_WritePrimPacks: dropped, no word sets it.)
#     Words: e01ff9ff (B, V and the cuts off: before the turns, the deck's base and the anchors), e03ff9ff (B), e07ff9ff (B + V), and
#     each with a lever's bits: F +00800000, P +03000000, S +0c000000, all three +0f800000.
#     NOTE: gl44's words (ff9ff9ff, ffbff9ff, fffff9ff) have bits 23-28 set: in gl45 they would mean every cut ON.
#  2. The turns (README.txt has the table).  The deck t0-t49: K-A in t0 and t2 and K7 in t19, t39, t49 as gl44; every other turn K-N2,
#     with a lever (F, P, S or all three) in every second turn.  The rain wait t50-t67: K-N2BV (gl44's best kind) with a lever in every
#     second turn, t57 the one K-N2B turn (the tie to gl44), digests in t67 (K-N2BV).  The walk t68-t73: K-N2BV, all three levers in t69,
#     t71 and t73 (t73 with digests).
#  3. MGS2_NGE_HPROBE=0: the reuse check's timing probe (gl42) off in the whole run.
# The P and S turns change the game's state hash (packets and their book-keeping that nobody sends or reads), so hashref.txt is gl45's
# own (the PC twin with these keys); with every new bit clear the build gives gl44's lines.
# gl44's notes follow.'''

K = dict(l.split('=', 1) for l in os.popen('python3 -I %s %s' % (os.path.join(here, 'sched45.py'), 'pgokeys' if pgo else 'keys')).read().split('\n') if l)
rep = {k: K[k] for k in ('MGS2_OPT_CYCLE', 'MGS2_OPT2_CYCLE', 'MGS2_HALF_CYCLE', 'MGS2_BOUND_CYCLE', 'MGS2_NAT_F1_CYCLE', 'MGS2_DIG_CYCLE', 'MGS2_XP_CYCLE', 'MGS2_NGE_CYCLE')}
rep['MGS2_OPT2'] = 'e01ff9ff'; rep['MGS2_NGE_HPROBE'] = '0'
gone = (('MGS2_GL_SHOT',) if pgo else ())
extra = {}; minus = set()
for a in args:
    if a.startswith('-'): minus.add(a[1:])
    else: k, v = a.split('=', 1); extra[k] = v
out = head.split('\n'); seen = set()
for l in src:
    k = l.split('=', 1)[0] if l.startswith('MGS2_') else None
    if k in minus: out.append('# gl45 test file: taken out: ' + l); seen.add(k)
    elif k in extra: out += ['# gl45 test key (was: %s)' % l, '%s=%s' % (k, extra[k])]; seen.add(k)
    elif k in rep and rep[k] != l.split('=', 1)[1]: out += ["# gl45: gl45's value (see the top; gl44: %s)" % (l.split('=', 1)[1] if len(l) < 60 else l.split('=', 1)[1][:40] + '...'), '%s=%s' % (k, rep[k])]
    elif k in gone: out.append('# gl45: taken out%s: %s' % (' (the PGO training: no shots)' if k == 'MGS2_GL_SHOT' else '', l))
    else: out.append(l)
assert not (minus - seen), minus - seen
for k, v in extra.items():
    if k not in seen: out += ['# gl45 test key', '%s=%s' % (k, v)]
open(sys.argv[1], 'w').write('\n'.join(out) + '\n')
keys = [l.split('=')[0] for l in out if l.startswith('MGS2_')]
assert len(keys) == len(set(keys)), 'a key twice'
sys.path.insert(0, here); import sched45
for l in out:   # the trap: every OPT2 word is one of the table's (bits 21-28 as the table says, nothing else moved)
    if l.startswith('MGS2_OPT2'):
        for w in l.split('=', 1)[1].split(','): assert w in sched45.ALLOWED, (l[:40], w)
print(sys.argv[1], 'MGS2 keys', len(keys), '(+5 defaults in main_psp.c: the table holds 64)')
