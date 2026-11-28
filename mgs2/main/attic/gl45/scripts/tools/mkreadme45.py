"""mkreadme45.py (gl45, python3 -I): README.txt and the two drafts from their templates (README.tpl.txt, docs/*.tpl.md): each @@NAME@@
token is replaced by docs/fill/NAME.txt (its text without the last newline; TABLE comes from tools/mktable45.py).  Stops when a token
has no file or one is left; prints the longest line of each output."""
import os, re, sys, subprocess
R = '/home/claude/main/build_gl45/'
def fill(src, dst):
    s = open(R + src).read()
    for tok in sorted(set(re.findall(r'@@([A-Z0-9_]+)@@', s))):
        if tok == 'TABLE': v = subprocess.run([sys.executable, '-I', R + 'tools/mktable45.py'], capture_output=True, text=True, check=True).stdout.rstrip('\n')
        else:
            p = R + 'docs/fill/%s.txt' % tok
            if not os.path.exists(p): sys.exit('mkreadme45: no %s for %s' % (p, src))
            v = open(p).read().rstrip('\n')
        s = s.replace('@@%s@@' % tok, v)
    assert '@@' not in s, 'a token left in ' + src
    open(R + dst, 'w').write(s)
    print(dst, len(s), 'bytes', s.count('\n'), 'lines, longest', max(len(l) for l in s.split('\n')))
fill('README.tpl.txt', 'README.txt')
fill('docs/deviations_draft.tpl.md', 'docs/deviations_draft.md')
fill('docs/harness_draft.tpl.md', 'docs/harness_draft.md')
