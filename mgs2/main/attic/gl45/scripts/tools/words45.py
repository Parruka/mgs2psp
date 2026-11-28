"""words45.py <or mask hex> [and mask hex]: stdin = schedule keys (KEY=VALUE lines); every word of MGS2_OPT2_CYCLE (and MGS2_OPT2, when
present) gets gl45's bits 23-28 cleared (& ~0x1f800000, or the given and mask), then the or mask.  The twin's screening arms."""
import sys
orm = int(sys.argv[1], 16); andm = int(sys.argv[2], 16) if len(sys.argv) > 2 else 0xffffffff & ~0x1f800000
for l in sys.stdin.read().split('\n'):
    if not l: continue
    k, v = l.split('=', 1)
    if k in ('MGS2_OPT2_CYCLE', 'MGS2_OPT2'): v = ','.join('%08x' % ((int(w, 16) & andm) | orm) for w in v.split(','))
    print('%s=%s' % (k, v))
