"""mktable45.py (gl45, python3 -I): README.txt's turn table from tools/sched45.py (one line a turn; + = on, - = off)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sched45 as S
print('  vblanks       turn kind                        B V F P S  OPT2 word  switches             digests               shots        scene')
for t in range(S.N):
    lo = 24000 + 100 * t; k = S.K[t]; r = S.root(k); lb = S.LBITS.get(k, 0)
    sw = ' '.join('+' if x else '-' for x in (r in 'Cc', r == 'c', lb & 0x00800000, lb & 0x03000000, lb & 0x0c000000))
    sh = ' '.join(str(s) for s in S.SHOTS if lo <= s < lo + 100) or '-'
    print(('  %d-%d   t%-3d %-27s %s  %s   NGE %d  bound %d  XP %d  %-20s  %-11s  %s' % (lo, lo + 99, t, S.KN[k], sw, S.opt2(k), S.NGE[r], S.BOUND[r], S.xp(t), S.digtxt(t), sh, S.scene(t))).rstrip())
