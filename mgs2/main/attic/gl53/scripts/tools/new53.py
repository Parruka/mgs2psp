"""new53.py (gl53; attic/gl53/state.md 6): P51_NEW entries for gl53's S53 code (padord51.py): the run's hot functions as one contiguous
block from env START (mod 8 KB; tools: build_gl52/tools/coldset52.py on gl50's e1 + e2 windows with today's ship path and lw_walk /
lw_nat_end left out, idle in S53 turns), sizes from env U (gl53's objects); lw_walk53 and lw_nat_end53 at lw_walk's and lw_nat_end's gl50
addresses mod 8 KB (env WALK, NEND), the functions they replace in S53 turns.  The learning (gl_s53_cap, gu_clut_fresh, tk_s53_find) is
left out of the order (cold)."""
import os, subprocess
U = os.environ['U']; start = int(os.environ['START'], 16)
BLK = [('ge_gelive.o', 'gl_s53_run'), ('ge_gelive.o', 's53_find'), ('ge_gelive.o', 's53_reset'), ('ge_gelive.o', 'gl_s53_learn'),
       ('ge_xlme.o', 'lw_s53'), ('ge_xlate.o', 'xl_s53_form'), ('ge_xlate.o', 'xl_s53_vq'), ('ge_xlate.o', 'xl_s53_end'),
       ('ge_vu1conv.o', 'vc_xform_p'), ('ge_xconv.o', 'xc_s53_grp'), ('ge_xconv.o', 'xc_s53_cut'), ('ge_xconv.o', 'xc_s53_gs'),
       ('ge_gsup2.o', 'gu_seq'), ('ge_gsup2.o', 'gu_pages_since'), ('ge_gsup2.o', 'gu_blocks_sig'), ('ge_gsup2.o', 'gu_cbp_get'),
       ('ge_gsup2.o', 'gu_cbp_set'), ('ge_texcache.o', 'tk_s53_ok'), ('ge_texcache.o', 'tk_s53_sw'), ('ge_texcache.o', 'tk_s53_touch')]
def size(o, fn):
    for l in subprocess.run(['/home/claude/pspsdk/pspdev/bin/psp-objdump', '-h', os.path.join(U, o)], capture_output=True, text=True, check=True).stdout.split('\n'):
        f = l.split()
        if len(f) >= 7 and f[1] in ('.text.' + fn, '.text.hot.' + fn):
            return int(f[2], 16), int(f[6].split('**')[1])
    raise SystemExit('new53.py: no %s in %s' % (fn, o))
a, out = start, []
for o, fn in BLK:
    z, al = size(o, fn); a = (a + (1 << al) - 1) & -(1 << al); out.append('%s:%s:0x%04x' % (o, fn, a & 8191)); a += z
out += ['ge_xlme.o:lw_walk53:0x%04x' % int(os.environ['WALK'], 16), 'ge_xlme.o:lw_nat_end53:0x%04x' % int(os.environ['NEND'], 16)]
print(' '.join(out))
import sys; print('new53.py: block %d bytes from mod 0x%04x' % (a - start, start), file=sys.stderr)
