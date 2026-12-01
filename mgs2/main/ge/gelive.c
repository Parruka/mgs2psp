/* gelive.c: see gelive.h.  The rules are tools/gsref.c's export (ge_tex, ge_prim, xc_run), which the replay pictures were checked with:
   a CT32 / CT24 texture at block 0 or 0x1000 is a frame buffer (GE kind 2: the one being drawn, or the other), an indexed or 16-bit
   texture comes from the texture path, anything else draws untextured. */
#include <math.h>
#include <stdlib.h>
#include <string.h>
#include "gelive.h"
#include "gslayout.h"
#include "texconv.h"
#include "vu1conv.h"
#include "gelist.h"
#include "fxthin.h"   /* task #114 */
#include "me_rt.h"   /* task #149: -DMGS2_ME_SAFE (ME-safe calls) */
#include "natsplit.h"   /* gl34: NS_MARK */
#include "nge.h"           /* native step 1 (MGS2_NGE) */
#ifndef __psp__
#include "natsnap.h"
#include "reuse_probe.h"   /* gl36: the twin's probe (x86 only) */
#endif
/* native step 1: a transform batch's vertices and strips (after its GerXform, or a native batch's in the cooked arena: ge/nge.h) */
static inline const VcVert *nge_xv(const GerXform *x)
{ return x->pad == NGE_MAGIC ? (const VcVert *)nge_p(((const NgeTail *)(const void *)(x + 1))->vb) : (const VcVert *)(x + 1); }
static inline const uint16_t *nge_xr(const GerXform *x)
{ return x->pad == NGE_MAGIC ? (const uint16_t *)nge_p(((const NgeTail *)(const void *)(x + 1))->runs) : (const uint16_t *)((const VcVert *)(x + 1) + x->nv); }

static long gen_of(const GuMap *m)   /* moves whenever a texture source can have changed: transfers, local copies, drawn areas, CLUT loads */
{
  const GuStats *u = gu_stats(m); return u->xfers + u->xfer_local + u->drawn + u->loads;
}
static int add_tex(GlFrame *f, uint64_t key, const GerTex *t, int u0, int v0, const uint8_t *data, const uint32_t *pal, uint32_t size)
{
  uint32_t h = (uint32_t)((key * 0x9e3779b97f4a7c15ull) >> 54) & (GL_HASH - 1);
  for (int k = 0; k < GL_HASH; k++, h = (h + 1) & (GL_HASH - 1)) {
    int i = f->hash[h];
    if (i < 0) break;
    if (f->tkey[i] == key) return i;
  }
  int i = gb_tex(&f->o, t, u0, v0);
  if (i < 0) { f->n.tex_full++; return -1; }
  f->hash[h] = (int16_t)i; f->tkey[i] = key; f->tdata[i] = data; f->tpal[i] = pal; f->tsize[i] = size;
  f->n.tex_new++; if (t->kind == 1) { f->n.tbytes += size + t->npal * 4; if (t->psm == 16) f->n.tex16++; }
  return i;
}
/* the GE texture of a draw with TEX0 / CLAMP of context ctxt (or the CLAMP *clp), drawn into the frame buffer at block fbp: its index, or -1
   (untextured) */
static int gl_tex(GlFrame *f, const uint64_t *gr, int ctxt, uint32_t fbp, XcTex *xt, const uint64_t *clp)
{
  uint64_t t0 = gr[0x06 + ctxt], cl = clp ? *clp : gr[0x08 + ctxt], texa = gr[0x3b];
  int psm = (int)(t0 >> 20 & 63); uint32_t tbp = (uint32_t)(t0 & 0x3fff);
  f->n.tex_asks++;
  memset(xt, 0, sizeof *xt); xt->index = -1;
  if (psm == GS_CT32 || psm == GS_CT24) {   /* a frame buffer: the one being drawn (depth blur) or the other (motion trail) */
    if (tbp != 0 && tbp != 0x1000) { f->n.tex_unsup++; return -1; }
    GerTex t; memset(&t, 0, sizeof t); t.kind = 2; t.psm = tbp != fbp; t.tw = t.th = 512; t.bw = 512; t.rows = 272;
    int i = add_tex(f, 0xfb00000000000000ull | t.psm, &t, 0, 0, 0, 0, 0);
    if (i < 0) return -1;
    f->n.tex_fb++;
    xt->index = i; xt->kind = 2; xt->tw = xt->th = 512; xt->minalpha = 0;
    return i;
  }
  long gen = f->memo_on ? gen_of(f->map) : 0;
  if (f->memo_on && f->memo.valid && f->memo.t0 == t0 && f->memo.cl == cl && f->memo.texa == texa && f->memo.gen == gen) {
    f->n.tex_memo++;
    if (!f->memo_check) { *xt = f->memo.xt; return f->memo.ti; }
  }
  /* gl35, the texture kept by material (texcache.h tk_keep_ok; attic/gl35/keep_design.txt K3): a look-up with a record's TEX0, CLAMP and
     TEXA that would take the cache's pure path to the record's entries again is replayed; the rest of this function is the same */
  TkTex k; int kind = 0, kept = 0, kchk = 0; GlKeep *kr = 0;
  if (((xl_keep_bits & 8) || ((xl_keep_bits & 4) && xl_keep_nf)) && !f->memo_check) {
    kr = &f->kr[(uint32_t)(t0 ^ t0 >> 37 ^ cl * 0x9e3779b1u) & (GL_KEEP_N - 1)];
    if (kr->k.ok && kr->t0 == t0 && kr->cl == cl && kr->texa == texa && tk_keep_ok(f->tk, &kr->k, t0)) {
      if (xl_keep_chk) kchk = 1; else { tk_keep_again(f->tk, &kr->k, t0, &k); kind = TK_TEX; kept = 1; xl_nk_n[3]++; }
    }
  }
  if (!kept) kind = tk_get_um(f->tk, gr, ctxt, cl, &k);
  if (kr && !kept) {   /* the record of this look-up (none unless it took the pure path); the check mode: the kept one against it */
    const TkKeep *L = tk_keep_last(f->tk);
    if (kchk) { const TkKeep *K = &kr->k; xl_nk_n[4]++;
      if (kind != TK_TEX || !L->ok || L->g != K->g || L->t != K->t || L->pid_in != K->pid_in || L->pid != K->pid || L->ufgen != K->ufgen || L->kgen != K->kgen
          || L->fs != K->fs || L->i != K->i || L->j != K->j || L->w != K->w) xl_nk_n[5]++; }
    if (kind == TK_TEX && L->ok) { if (!kchk) xl_nk_n[6]++; kr->k = *L; kr->t0 = t0; kr->cl = cl; kr->texa = texa; } else kr->k.ok = 0;
  }   /* sb9: through the memo by uploads (OPT2_TX_UMEMO; off: tk_get_cl, as gl12) */
  if (kind != TK_TEX) {
    if (kind == TK_RT) f->n.tex_rt++; else if (kind == TK_LOST) f->n.tex_lost++; else f->n.tex_unsup++;
    if (f->memo_check && f->memo.valid && f->memo.t0 == t0 && f->memo.cl == cl && f->memo.texa == texa && f->memo.gen == gen) f->memo_bad++;
    f->memo.valid = 0; return -1;
  }
  uint64_t key = (k.id ^ (k.pal_id * 0xff51afd7ed558ccdull)) & ~0xff00000000000000ull;
  if (f->memo_check && f->memo.valid && f->memo.t0 == t0 && f->memo.cl == cl && f->memo.texa == texa && f->memo.gen == gen
      && (f->memo.ti < 0 || f->tkey[f->memo.ti] != key || f->memo.xt.minalpha != k.minalpha)) f->memo_bad++;
  GerTex t; memset(&t, 0, sizeof t);
  const TcTex *tt = k.tp; uint32_t size = k.size;   /* sb9: the description and tc_texture_size, as tk_get_um gives them */
  t.kind = 1; t.psm = (uint8_t)tt->psm; t.repeat = (uint8_t)tt->repeat; t.minalpha = (uint8_t)k.minalpha;
  t.tw = (uint16_t)tt->tw; t.th = (uint16_t)tt->th; t.bw = (uint16_t)tt->bw; t.rows = (uint16_t)tt->rows; t.size = size; t.npal = (uint32_t)k.npal;
  int i = add_tex(f, key, &t, tt->u0, tt->v0, k.data, k.pal, size);
  if (i < 0) { f->memo.valid = 0; return -1; }
  xt->index = i; xt->kind = 1; xt->tw = tt->tw; xt->th = tt->th; xt->u0 = tt->u0; xt->v0 = tt->v0; xt->minalpha = k.minalpha;
  if (f->memo_on) { f->memo.t0 = t0; f->memo.cl = cl; f->memo.texa = texa; f->memo.gen = gen; f->memo.ti = i; f->memo.xt = *xt; f->memo.valid = 1; }
  return i;
}
/* gl51 M51 bit 1 (attic/gl51/state.md 9): gl_tex with the picture's answers by record (GlM51; f->m51 & M51_TEX).  A function of its own so that
   gl_tex keeps gl50's code and profile (GCC matches a profile by the function's name and control flow); gl_tex_d picks one of the two */
static __attribute__((noinline)) int gl_tex51(GlFrame *f, const uint64_t *gr, int ctxt, uint32_t fbp, XcTex *xt, const uint64_t *clp)
{
  uint64_t t0 = gr[0x06 + ctxt], cl = clp ? *clp : gr[0x08 + ctxt], texa = gr[0x3b];
  int psm = (int)(t0 >> 20 & 63); uint32_t tbp = (uint32_t)(t0 & 0x3fff);
  f->n.tex_asks++;
  memset(xt, 0, sizeof *xt); xt->index = -1;
  if (psm == GS_CT32 || psm == GS_CT24) {   /* a frame buffer: the one being drawn (depth blur) or the other (motion trail) */
    if (tbp != 0 && tbp != 0x1000) { f->n.tex_unsup++; return -1; }
    GerTex t; memset(&t, 0, sizeof t); t.kind = 2; t.psm = tbp != fbp; t.tw = t.th = 512; t.bw = 512; t.rows = 272;
    int i = add_tex(f, 0xfb00000000000000ull | t.psm, &t, 0, 0, 0, 0, 0);
    if (i < 0) return -1;
    f->n.tex_fb++;
    xt->index = i; xt->kind = 2; xt->tw = xt->th = 512; xt->minalpha = 0;
    return i;
  }
  long gen = f->memo_on ? gen_of(f->map) : 0;
  if (f->memo_on && f->memo.valid && f->memo.t0 == t0 && f->memo.cl == cl && f->memo.texa == texa && f->memo.gen == gen) {
    f->n.tex_memo++;
    if (!f->memo_check) { *xt = f->memo.xt; return f->memo.ti; }
  }
  /* gl51 M51 bit 1: the picture's answer for this TEX0, CLAMP and TEXA, when what it read is as it was (texcache.h tk_m51_ok): the
     cache's use of its entries replayed (tk_m51_again), the answer and the memo as below; else the path below, recorded after it */
  GlM51 *me = 0; uint32_t mgen = 0; int mchk = 0;
  if ((f->m51 & M51_TEX) && f->mt && !f->memo_check && !(xl_keep_bits & 12)) {
    me = &f->mt[((uint32_t)t0 * 0x9e3779b1u ^ (uint32_t)(t0 >> 32) * 0x85ebca77u ^ (uint32_t)cl * 0xc2b2ae3du ^ (uint32_t)(cl >> 32) ^ (uint32_t)texa) >> 24 & (GL_M51_N - 1)];
    f->m51_n[GM51_ASK]++;
    if (me->pic == f->pic && me->t0 == t0 && me->cl == cl && me->texa == texa) {
      int why = 0;
      if (tk_m51_ok(f->tk, &me->k, t0, &why)) {
        if (!f->m51chk) {
          tk_m51_again(f->tk, &me->k); f->m51_n[GM51_HIT]++;
          const int i = me->ti;
          xt->index = i; xt->kind = 1; xt->tw = me->tw; xt->th = me->th; xt->u0 = me->u0; xt->v0 = me->v0; xt->minalpha = me->k.ok == 1 ? tk_m51_ma(f->tk, me->k.i) : 0;
          if (f->memo_on) { f->memo.t0 = t0; f->memo.cl = cl; f->memo.texa = texa; f->memo.gen = gen; f->memo.ti = i; f->memo.xt = *xt; f->memo.valid = 1; }
          return i;
        }
        mchk = 1;   /* the check mode: the path below, compared with this answer at the end */
      } else f->m51_n[GM51_SW + why - 1]++;
    } else f->m51_n[GM51_MISS]++;
    mgen = tk_m51_gen(f->tk);   /* (before the look-up, as the front takes its generation) */
  }
  /* gl35, the texture kept by material (texcache.h tk_keep_ok; attic/gl35/keep_design.txt K3): a look-up with a record's TEX0, CLAMP and
     TEXA that would take the cache's pure path to the record's entries again is replayed; the rest of this function is the same */
  TkTex k; int kind = 0, kept = 0, kchk = 0; GlKeep *kr = 0;
  if (((xl_keep_bits & 8) || ((xl_keep_bits & 4) && xl_keep_nf)) && !f->memo_check) {
    kr = &f->kr[(uint32_t)(t0 ^ t0 >> 37 ^ cl * 0x9e3779b1u) & (GL_KEEP_N - 1)];
    if (kr->k.ok && kr->t0 == t0 && kr->cl == cl && kr->texa == texa && tk_keep_ok(f->tk, &kr->k, t0)) {
      if (xl_keep_chk) kchk = 1; else { tk_keep_again(f->tk, &kr->k, t0, &k); kind = TK_TEX; kept = 1; xl_nk_n[3]++; }
    }
  }
  if (!kept) kind = tk_get_um(f->tk, gr, ctxt, cl, &k);
  if (kr && !kept) {   /* the record of this look-up (none unless it took the pure path); the check mode: the kept one against it */
    const TkKeep *L = tk_keep_last(f->tk);
    if (kchk) { const TkKeep *K = &kr->k; xl_nk_n[4]++;
      if (kind != TK_TEX || !L->ok || L->g != K->g || L->t != K->t || L->pid_in != K->pid_in || L->pid != K->pid || L->ufgen != K->ufgen || L->kgen != K->kgen
          || L->fs != K->fs || L->i != K->i || L->j != K->j || L->w != K->w) xl_nk_n[5]++; }
    if (kind == TK_TEX && L->ok) { if (!kchk) xl_nk_n[6]++; kr->k = *L; kr->t0 = t0; kr->cl = cl; kr->texa = texa; } else kr->k.ok = 0;
  }   /* sb9: through the memo by uploads (OPT2_TX_UMEMO; off: tk_get_cl, as gl12) */
  if (kind != TK_TEX) {
    if (me) { if (mchk) { f->m51_n[GM51_CHK]++; f->m51_n[GM51_BAD]++; } me->pic = 0; }   /* gl51 */
    if (kind == TK_RT) f->n.tex_rt++; else if (kind == TK_LOST) f->n.tex_lost++; else f->n.tex_unsup++;
    if (f->memo_check && f->memo.valid && f->memo.t0 == t0 && f->memo.cl == cl && f->memo.texa == texa && f->memo.gen == gen) f->memo_bad++;
    f->memo.valid = 0; return -1;
  }
  uint64_t key = (k.id ^ (k.pal_id * 0xff51afd7ed558ccdull)) & ~0xff00000000000000ull;
  if (f->memo_check && f->memo.valid && f->memo.t0 == t0 && f->memo.cl == cl && f->memo.texa == texa && f->memo.gen == gen
      && (f->memo.ti < 0 || f->tkey[f->memo.ti] != key || f->memo.xt.minalpha != k.minalpha)) f->memo_bad++;
  GerTex t; memset(&t, 0, sizeof t);
  const TcTex *tt = k.tp; uint32_t size = k.size;   /* sb9: the description and tc_texture_size, as tk_get_um gives them */
  t.kind = 1; t.psm = (uint8_t)tt->psm; t.repeat = (uint8_t)tt->repeat; t.minalpha = (uint8_t)k.minalpha;
  t.tw = (uint16_t)tt->tw; t.th = (uint16_t)tt->th; t.bw = (uint16_t)tt->bw; t.rows = (uint16_t)tt->rows; t.size = size; t.npal = (uint32_t)k.npal;
  int i = add_tex(f, key, &t, tt->u0, tt->v0, k.data, k.pal, size);
  if (i < 0) { if (me) { if (mchk) { f->m51_n[GM51_CHK]++; f->m51_n[GM51_BAD]++; } me->pic = 0; } f->memo.valid = 0; return -1; }   /* (gl51) */
  xt->index = i; xt->kind = 1; xt->tw = tt->tw; xt->th = tt->th; xt->u0 = tt->u0; xt->v0 = tt->v0; xt->minalpha = k.minalpha;
  if (me) {   /* gl51 M51 bit 1: the check mode's compare, then this look-up's record (a found texture and palette only) */
    if (mchk) { f->m51_n[GM51_CHK]++;
      if (kept || k.conv || k.pal_conv || k.ent != me->k.i || (me->k.ok == 1 && (k.pal_ent != me->k.j || k.pal_id != me->k.pid)) || k.id != me->k.tid
          || i != me->ti || xt->tw != me->tw || xt->th != me->th || xt->u0 != me->u0 || xt->v0 != me->v0
          || xt->minalpha != (me->k.ok == 1 ? tk_m51_ma(f->tk, me->k.i) : 0)) f->m51_n[GM51_BAD]++; }
    if (!kept && tk_m51_rec(f->tk, &k, t0, mgen, &me->k)) {
      me->t0 = t0; me->cl = cl; me->texa = texa; me->pic = f->pic; me->ti = (int16_t)i; me->kind = 1;
      me->tw = (uint16_t)tt->tw; me->th = (uint16_t)tt->th; me->u0 = (int16_t)tt->u0; me->v0 = (int16_t)tt->v0; f->m51_n[GM51_REC]++;
    } else me->pic = 0;
  }
  if (f->memo_on) { f->memo.t0 = t0; f->memo.cl = cl; f->memo.texa = texa; f->memo.gen = gen; f->memo.ti = i; f->memo.xt = *xt; f->memo.valid = 1; }
  return i;
}
/* gl52 N52 (gelive.h GlN52; ge/xlate.h xl_n52_group): gl_tex for a native people group's pass while CLUT loads may wait (xlate.c
   xl_n52_clut): the memo in today's count of loads (gen_of + xl_n52_gofs); the picture's answer by record when the cache's record holds
   (tk_n52_ok when both the record and this look-up read the rows of the buffer's last load with their CLUT fields, xl_n52_cov; else
   tk_m51_ok with the rows, after the waiting loads); else the waiting loads made and gl_tex's look-up, recorded (gl51's tk_m51_rec) */
static __attribute__((noinline)) int gl_tex52(GlFrame *f, const uint64_t *gr, int ctxt, XcTex *xt, int cov)
{
  uint64_t t0 = gr[0x06 + ctxt], cl = gr[0x08 + ctxt], texa = gr[0x3b];
  int psm = (int)(t0 >> 20 & 63); uint32_t tbp = (uint32_t)(t0 & 0x3fff), fbp = (uint32_t)(gr[0x4c + ctxt] & 0x1ff) * 32;
  f->n.tex_asks++;
  memset(xt, 0, sizeof *xt); xt->index = -1;
  if (psm == GS_CT32 || psm == GS_CT24) {
    if (tbp != 0 && tbp != 0x1000) { f->n.tex_unsup++; return -1; }
    GerTex t; memset(&t, 0, sizeof t); t.kind = 2; t.psm = tbp != fbp; t.tw = t.th = 512; t.bw = 512; t.rows = 272;
    int i = add_tex(f, 0xfb00000000000000ull | t.psm, &t, 0, 0, 0, 0, 0);
    if (i < 0) return -1;
    f->n.tex_fb++;
    xt->index = i; xt->kind = 2; xt->tw = xt->th = 512; xt->minalpha = 0;
    return i;
  }
  long gen = f->memo_on ? gen_of(f->map) + xl_n52_gofs : 0;
  if (f->memo_on && f->memo.valid && f->memo.t0 == t0 && f->memo.cl == cl && f->memo.texa == texa && f->memo.gen == gen) {
    f->n.tex_memo++; xl_n52_n[N52_TMEMO]++; *xt = f->memo.xt; return f->memo.ti; }
  const uint64_t tc = (t0 >> 55 & 1) ? gr[0x1c] & 0x3fffff : 0;
  GlN52 *e = f->n52t ? &f->n52t[((uint32_t)t0 * 0x9e3779b1u ^ (uint32_t)(t0 >> 32) * 0x85ebca77u ^ (uint32_t)cl * 0xc2b2ae3du ^ (uint32_t)(cl >> 32)
                                  ^ (uint32_t)texa ^ (uint32_t)tc * 0x27d4eb2fu) >> 24 & (GL_N52_N - 1)] : 0;
  int why = 0;
  if (e && e->pic == f->pic && e->t0 == t0 && e->cl == cl && e->texa == texa && e->tc == tc
      && (cov && e->cov ? tk_n52_ok(f->tk, &e->k) : (xl_n52_clut(), tk_m51_ok(f->tk, &e->k, t0, &why)))) {   /* (the rows: as gl51's) */
    tk_m51_again(f->tk, &e->k); xl_n52_n[cov && e->cov ? N52_THIT : N52_THITR]++;
    const int i = e->ti;
    xt->index = i; xt->kind = 1; xt->tw = e->tw; xt->th = e->th; xt->u0 = e->u0; xt->v0 = e->v0; xt->minalpha = e->k.ok == 1 ? tk_m51_ma(f->tk, e->k.i) : e->ma;
    if (f->memo_on) { f->memo.t0 = t0; f->memo.cl = cl; f->memo.texa = texa; f->memo.gen = gen; f->memo.ti = i; f->memo.xt = *xt; f->memo.valid = 1; }
    return i;
  }
  xl_n52_clut(); xl_n52_n[N52_TLOOK]++;   /* the CLUT buffer as today's path has it now (gen in today's count does not move) */
  const uint32_t mgen = tk_m51_gen(f->tk);
  TkTex k; const int kind = tk_get_um(f->tk, gr, ctxt, cl, &k);
  if (kind != TK_TEX) {
    if (kind == TK_RT) f->n.tex_rt++; else if (kind == TK_LOST) f->n.tex_lost++; else f->n.tex_unsup++;
    f->memo.valid = 0; return -1;
  }
  uint64_t key = (k.id ^ (k.pal_id * 0xff51afd7ed558ccdull)) & ~0xff00000000000000ull;
  GerTex t; memset(&t, 0, sizeof t);
  const TcTex *tt = k.tp; uint32_t size = k.size;
  t.kind = 1; t.psm = (uint8_t)tt->psm; t.repeat = (uint8_t)tt->repeat; t.minalpha = (uint8_t)k.minalpha;
  t.tw = (uint16_t)tt->tw; t.th = (uint16_t)tt->th; t.bw = (uint16_t)tt->bw; t.rows = (uint16_t)tt->rows; t.size = size; t.npal = (uint32_t)k.npal;
  int i = add_tex(f, key, &t, tt->u0, tt->v0, k.data, k.pal, size);
  if (i < 0) { f->memo.valid = 0; return -1; }
  xt->index = i; xt->kind = 1; xt->tw = tt->tw; xt->th = tt->th; xt->u0 = tt->u0; xt->v0 = tt->v0; xt->minalpha = k.minalpha;
  if (e && tk_m51_rec(f->tk, &k, t0, mgen, &e->k)) {
    e->t0 = t0; e->cl = cl; e->texa = texa; e->tc = tc; e->pic = f->pic; e->ti = (int16_t)i; e->ma = (uint8_t)k.minalpha; e->cov = (uint8_t)cov;
    e->tw = (uint16_t)tt->tw; e->th = (uint16_t)tt->th; e->u0 = (int16_t)tt->u0; e->v0 = (int16_t)tt->v0; xl_n52_n[N52_TREC]++;
  }
  if (f->memo_on) { f->memo.t0 = t0; f->memo.cl = cl; f->memo.texa = texa; f->memo.gen = gen; f->memo.ti = i; f->memo.xt = *xt; f->memo.valid = 1; }
  return i;
}
static inline int gl_tex_d(GlFrame *f, const uint64_t *gr, int ctxt, uint32_t fbp, XcTex *xt, const uint64_t *clp)   /* gl51 */
{ return (f->m51 & M51_TEX) ? gl_tex51(f, gr, ctxt, fbp, xt, clp) : gl_tex(f, gr, ctxt, fbp, xt, clp); }
int gl_tex_cb(void *ctx, const uint64_t *gr, int ctxt, XcTex *t)   /* task #149: was static xtex_cb (gelive.h) */
{
  GlFrame *f = ctx;
#ifndef __psp__
  { extern int xl_p51_in; extern void xm_p51_tex(uint64_t k, uint32_t x, const uint64_t *gr, int ctxt, const void *d, uint32_t ds, const void *pl, uint32_t np);   /* gl51 probe (ge/xlme.c) */
    const long rt0 = f->n.tex_rt, lo0 = f->n.tex_lost; const int i = gl_tex_d(f, gr, ctxt, (uint32_t)(gr[0x4c + ctxt] & 0x1ff) * 32, t, 0);
    if (xl_p51_in) xm_p51_tex(i >= 0 ? f->tkey[i] : (uint64_t)(int64_t)(f->n.tex_rt != rt0 ? -2 : f->n.tex_lost != lo0 ? -3 : -1),
                              (uint32_t)t->minalpha | (uint32_t)t->kind << 8, gr, ctxt,
                              i >= 0 ? f->tdata[i] : 0, i >= 0 ? f->tsize[i] : 0, i >= 0 ? f->tpal[i] : 0, i >= 0 ? f->o.t[i].npal : 0);
    return i >= 0; }
#else
  return gl_tex_d(f, gr, ctxt, (uint32_t)(gr[0x4c + ctxt] & 0x1ff) * 32, t, 0) >= 0;
#endif
}

int gl_init(GlFrame *f, TkCache *tk, GuMap *map, double zk, int max_tex)
{
  memset(f, 0, sizeof *f);
  if (zk <= 0) { f->zraw = 1; zk = 1; }
  if (gb_init(&f->o, zk, max_tex)) return -1;
  f->o.zraw = f->zraw;
  f->o.live = 1; f->max_tex = max_tex; f->tk = tk; f->map = map;
  f->tdata = calloc((size_t)max_tex, sizeof *f->tdata); f->tpal = calloc((size_t)max_tex, sizeof *f->tpal);
  f->tkey = calloc((size_t)max_tex, sizeof *f->tkey); f->tsize = calloc((size_t)max_tex, sizeof *f->tsize);
  f->held = aligned_alloc(64, GL_HOLD * sizeof *f->held); f->hold_max = GL_HOLD;   /* sb4: step c's records (64-byte lines: XcHeld.img) */
  if (f->held) memset(f->held, 0, GL_HOLD * sizeof *f->held);
  if (!f->tdata || !f->tpal || !f->tkey || !f->tsize || !f->held) return -1;
  f->mt = calloc(GL_M51_N, sizeof *f->mt);   /* gl51 M51 bit 1 (none: the lever stays off) */
  f->n52t = calloc(GL_N52_N, sizeof *f->n52t);   /* gl52 N52 (none: no answers by record) */
  f->h.tex = gl_tex_cb; f->h.ctx = f; f->h.zk = f->o.zk; f->h.zkf = f->o.zkf; f->h.noidx = 1; f->h.zr = &f->zr;
  f->h.cut = 1;   /* df0 calls wholly off the scissor are left out (ge/xconv.h XcHost.cut); the host may turn it off */
  f->h.clipfast = 1;   /* sb3: the effects' clip positions without needless clamps (XcHost.clipfast); the host may turn it off */
  if (f->zraw) { f->h.zlo = 1; f->h.zhi = 0; } else { f->h.zlo = 0; f->h.zhi = (float)(65535.0 / zk); }   /* raw: no window before a
                                                 frame has a range (every crossing effect triangle as the PS2's polygon) */
  f->map_lo = 1; f->map_hi = 0;
  f->memo_on = 1;
  gl_begin(f);
  return 0;
}
static int bd_sheet_i, bd_sheet_last = 4;   /* gl38 (gl_bd_near_call): this frame's sheet calls so far in a frame of BD_RAIN; the last such frame's */
void gl_begin(GlFrame *f)
{
  f->pic++;   /* gl51 (GlM51.pic) */
#ifndef __psp__
  if (f->map && f->tk) { extern void xm_p51_pic(long, long, long, long, long, long, long, long, long);   /* gl51 probe (ge/xlme.c) */
    const GuStats *u = gu_stats(f->map); const TkStats *k = tk_stats(f->tk);
    xm_p51_pic(u->xfers, u->xfer_local, u->drawn, u->loads, k->evicted, k->misses, k->pal_misses, f->n.tex_rt, k->uses); }
#endif
#ifndef __psp__
  rp_begin();   /* gl36 probe */
#endif
  xl_nr_pic();   /* gl37: the reuse's rule, by picture (ge/xlate.c) */
  xl_keep_bits = 0;   /* gl36: the keep bits start again with each picture (gl35's left the last fast group's standing: a turn with no fast group
                         kept the texture keeps of the turn before) */
  gb_reset(&f->o); memset(f->hash, 0xff, sizeof f->hash); memset(&f->n, 0, sizeof f->n); f->memo.valid = 0; f->lit_ok = 0;
  f->o.dropped = 0; xc_zr_begin(&f->zr); f->tlo = 3.0e38f; f->thi = -1; f->tz0 = f->tztop = 0;
  f->nheld = 0; f->held_cur = -1; f->held_gone = 0; f->pend = 0; xc_hold7_reset();   /* sb4 (sb10 T2: and the P07 calls' copies) */
  f->ft_done = 0; f->h.nthin = 0;   /* task #114 */
  f->ft_n = 0; f->ft_nd = 0;       /* task #149, #180 */
  f->bd_n = 0;                     /* gl38 */
  if (bd_sheet_i) { bd_sheet_last = bd_sheet_i; bd_sheet_i = 0; }   /* gl38 (gl_bd_near_call) */
}
/* ---- gl38, the bound turns (ge/bound.h): the calls a frame's mask leaves out ---- */
int gl_bd_chi = -1, gl_bd_near; long gl_bd_n[GL_BD_N];
void gl_bd_ranges(GlFrame *f, const FxBd *r, int n)
{
  if (n > FX_RANGES) n = FX_RANGES;
  for (int i = 0; i < n; i++) f->bd_r[i] = r[i];
  f->bd_n = n < 0 ? 0 : n;
}
/* MGS2_GL_RAIN_NEAR (gl_bd_near): which of the drop sheets' calls a frame of BD_RAIN keeps.  The sheets (d_splash_camera.c: 4 calls a
   picture, 64 vertices each) are in the sorted chain, which sends them far to near: the twin's probe (MGS2_BD_PROBE, attic/gl38) found
   the calls' mean distance from the camera falling in call order in 24 of 25 sampled pictures, the last call the nearest in 24.  A call's
   place in the sheets' block is not a distance (a place is far in one picture and near in another).  So the near calls are the last n
   of the frame's sheet calls: call i (from 0) is kept when i >= the sheet calls of the last frame that had any (4 on the route) - n.
   0: every sheet call kept */
static int gl_bd_near_call(void)
{
  const int i = bd_sheet_i++;
  return gl_bd_near <= 0 || i >= bd_sheet_last - gl_bd_near;
}
/* 1: the call is left out (BD_RAIN: a rain owner's effect call but the near sheets; BD_SORT: chain 6's other calls) */
static __attribute__((noinline)) int gl_bd_out(GlFrame *f, const XlCall *c)
{
  if (c->entry == XL_FX || c->entry == XL_FX2)
    for (int i = 0; i < f->bd_n; i++) { const FxBd *r = &f->bd_r[i];
      if (c->src - r->lo >= r->hi - r->lo) continue;
      gl_bd_n[GL_BD_RAIN]++; if (!r->kind) gl_bd_n[GL_BD_SHEET]++;
      if (!(f->bd & BD_RAIN)) return 0;
      if (!r->kind && gl_bd_near_call()) { gl_bd_n[GL_BD_NEAR_KEPT]++; return 0; }
      gl_bd_n[GL_BD_RAIN_OUT]++; return 1; }
  if ((f->bd & BD_SORT) && gl_bd_chi == BD_CHI_SORT) { gl_bd_n[GL_BD_SORT_OUT]++; return 1; }
  return 0;
}
void gl_thin(GlFrame *f, const XcThin *r, int n, int keep3, const void *d, int nd)   /* task #149, #180 */
{
  _Static_assert(FX_RANGES == 16 && FX_DROPS == 512, "GlFrame.ft_r, ft_d");
  if (n > 16) n = 16;
  for (int i = 0; i < n; i++) f->ft_r[i] = r[i];
  f->ft_n = n < 0 ? 0 : n;
  if (nd > 512) nd = 512;
  if (nd > 0) memcpy(f->ft_d, d, (size_t)nd * sizeof f->ft_d[0]);
  f->ft_nd = nd < 0 ? 0 : nd; f->ft_keep3 = keep3;
}
#ifdef MGS2_ME_SAFE
static int gl_drop_in(const GlFrame *f, uint32_t src)   /* task #180: fx_drop_has on the frame's blocks */
{
  int lo = 0, hi = f->ft_nd - 1;
  while (lo <= hi) { const int m = (lo + hi) >> 1;
    if (src < f->ft_d[m].lo) hi = m - 1; else if (src >= f->ft_d[m].hi) lo = m + 1; else return 1; }
  return 0;
}
#endif
/* zchk: what the frame's map leaves outside the GE's range (x86 checks; float, as the GE) */
static float zc_depth(const GerXform *x, const float *p, float *w)   /* GE depth before the map (Z24 x zk) of a position, its w */
{
  float e[3];
  for (int j = 0; j < 3; j++) e[j] = p[0] * x->world[j] + p[1] * x->world[3 + j] + p[2] * x->world[6 + j] + x->world[9 + j];
  *w = e[2];
  return e[2] > 0 ? x->vs[2] * (x->proj[10] * e[2] + x->proj[14]) / e[2] + x->vo[2] : 0;
}
static void gl_zchk(GlFrame *f)
{
  float zs, zo; gx_depth_map(f->map_lo, f->map_hi, f->o.zkf, &zs, &zo);   /* (task #149: (float)zk, made at init) */
  for (int i = 0; i < f->o.nb; i++) {
    const GerBatch *b = &f->o.b[i]; const GerXform *x = (const GerXform *)(f->o.d + b->first);
    if (b->kind == GERK_XFORM) {
      const VcVert *v = nge_xv(x); const uint16_t *runs = nge_xr(x);   /* (native step 1: the accessors) */
      int wr = (b->flags & GERF_ZWRITE) && b->ztst >= 2;
      for (uint32_t s = 0; s < x->nst; s++)
        for (uint32_t k = runs[2 * s] + 2u; k < (uint32_t)runs[2 * s] + runs[2 * s + 1]; k++) {
          int out = 0;
          for (uint32_t j = k - 2; j <= k; j++) {
            float p[3] = { v[j].x / 32768.0f, v[j].y / 32768.0f, v[j].z / 32768.0f }, w, g = zc_depth(x, p, &w) * zs + zo;
            if (w > 0 && (g < 0 || g > 65535)) out = 1;
          }
          if (out) { if (wr) f->n.out_w++; else f->n.out_o++; }
        }
    } else if (b->kind == GERK_LIT) {   /* each call once: its pass 1 (the passes draw the same positions) */
      const GerLit *p = (const GerLit *)(f->o.d + b->first);
      if ((p->pass & 15) != 1) continue;
      const GerXform *lx = (const GerXform *)((const uint8_t *)p + p->xf);
      if (p->pass & GERL_C1) {   /* sb11 C1: the positions skinned by the call's bones, as the GE does (a float sum: the check's) */
        const GerC1 *g = (const GerC1 *)((const uint8_t *)p + p->vtx); const uint8_t *v = (const uint8_t *)g + g->voff[0];
        const uint16_t *runs = (const uint16_t *)((const uint8_t *)p + p->run); const int nw = (int)g->nw, w2 = (nw + 1) & ~1;
        int wr = (b->flags & GERF_ZWRITE) && b->ztst >= 2;
        for (uint32_t s = 0; s < p->nst; s++)
          for (uint32_t k = runs[2 * s] + 2u; k < (uint32_t)runs[2 * s] + runs[2 * s + 1]; k++) {
            int out = 0;
            for (uint32_t j = k - 2; j <= k; j++) {
              const uint8_t *q = v + j * p->stride; int16_t h[3]; memcpy(h, q + w2 + 10, 6);
              float pp[3] = { 0, 0, 0 }, w;
              for (int e = 0; e < nw; e++) {
                if (!q[e]) continue;
                const float a = q[e] / 128.0f, *m = g->bone[e];
                for (int r = 0; r < 3; r++) pp[r] += a * (m[r] * (h[0] / 32768.0f) + m[3 + r] * (h[1] / 32768.0f) + m[6 + r] * (h[2] / 32768.0f) + m[9 + r]);
              }
              float gz = zc_depth(lx, pp, &w) * zs + zo;
              if (w > 0 && (gz < 0 || gz > 65535)) out = 1;
            }
            if (out) { if (wr) f->n.out_w++; else f->n.out_o++; }
          }
        continue;
      }
      if (p->pass & GERL_C2) {   /* sb12 C2: 16-bit positions; skinned, blended by the two 16-bit weights over bone 0 (32768 I) and the
                                    call's bone 1, as the GE does (a float sum: the check's) */
        static const float B0[12] = { 32768.0f, 0, 0, 0, 32768.0f, 0, 0, 0, 32768.0f, 0, 0, 0 };
        const GerC2 *g = (const GerC2 *)((const uint8_t *)p + p->vtx); const uint8_t *v = nge_c2v(p->pass, g, GERC2_SIZE(g->skin), g->voff[0]);   /* (native step 2: N-ref) */
        const uint16_t *runs = (const uint16_t *)((const uint8_t *)p + p->run); const int sk = g->skin != 0;
        const float *bm[2] = { B0, g->bone1 };
        int wr = (b->flags & GERF_ZWRITE) && b->ztst >= 2;
        for (uint32_t s = 0; s < p->nst; s++)
          for (uint32_t k = runs[2 * s] + 2u; k < (uint32_t)runs[2 * s] + runs[2 * s + 1]; k++) {
            int out = 0;
            for (uint32_t j = k - 2; j <= k; j++) {
              const uint8_t *q = v + j * p->stride; int16_t h[3]; memcpy(h, q + (sk ? 18 : 14), 6);
              float pp[3] = { h[0] / 32768.0f, h[1] / 32768.0f, h[2] / 32768.0f }, w;
              if (sk) {
                uint16_t wt[2]; memcpy(wt, q, 4); const float hp[3] = { pp[0], pp[1], pp[2] };
                pp[0] = pp[1] = pp[2] = 0;
                for (int e = 0; e < 2; e++) {
                  const float a = wt[e] / 32768.0f, *m = bm[e];
                  for (int r = 0; r < 3; r++) pp[r] += a * (m[r] * hp[0] + m[3 + r] * hp[1] + m[6 + r] * hp[2] + m[9 + r]);
                }
              }
              float gz = zc_depth(lx, pp, &w) * zs + zo;
              if (w > 0 && (gz < 0 || gz > 65535)) out = 1;
            }
            if (out) { if (wr) f->n.out_w++; else f->n.out_o++; }
          }
        continue;
      }
      const uint8_t *v = (const uint8_t *)p + p->vtx; const uint16_t *runs = (const uint16_t *)((const uint8_t *)p + p->run);
      int wr = (b->flags & GERF_ZWRITE) && b->ztst >= 2, fl = (p->vtype & 0x180) == 0x180, at = (p->vtype & 3) == 3 ? 12 : 8;
      for (uint32_t s = 0; s < p->nst; s++)
        for (uint32_t k = runs[2 * s] + 2u; k < (uint32_t)runs[2 * s] + runs[2 * s + 1]; k++) {
          int out = 0;
          for (uint32_t j = k - 2; j <= k; j++) {
            const uint8_t *q = v + j * p->stride; float pp[3], w;
            if (fl) memcpy(pp, q + at, 12); else { int16_t h[3]; memcpy(h, q + at, 6); for (int i = 0; i < 3; i++) pp[i] = h[i] / 32768.0f; }
            float g = zc_depth(lx, pp, &w) * zs + zo;
            if (w > 0 && (g < 0 || g > 65535)) out = 1;
          }
          if (out) { if (wr) f->n.out_w++; else f->n.out_o++; }
        }
    } else if (b->kind == GERK_XFORMF && b->prim != 6 && b->prim != 2) {   /* (sb15: the sprites' and streaks' batches carry no classes) */
      const VcVertF *v = (const VcVertF *)(x + 1); const uint8_t *cls = (const uint8_t *)(v + x->nv + x->nfv);
      for (uint32_t k = 2; k < x->nv; k++) {
        if (cls[k] != 3) continue;
        int out = 0;
        for (uint32_t j = k - 2; j <= k; j++) { float p[3] = { v[j].x, v[j].y, v[j].z }, w, g = zc_depth(x, p, &w) * zs + zo; if (g < 0 || g > 65535) out = 1; }
        f->n.bent += out;
      }
    }
  }
}
void gl_end(GlFrame *f)
{
  GlCount *n = &f->n; long *a = (long *)&f->all, *m = (long *)&f->max, *c = (long *)n;
  if (f->nheld) { f->hflush[3]++; gl_flush(f); }   /* sb4: (each transfer's end runs them: none expected here) */
  /* the frame's depth range: the df0 calls' and the GS draws'; the map keeps the last frame's when it has none */
  xc_zr_end(&f->zr);
  float lo = f->zr.lo, hi = f->zr.hi;
  if (f->tlo <= f->thi) { if (lo > hi) { lo = f->tlo; hi = f->thi; } else { if (f->tlo < lo) lo = f->tlo; if (f->thi > hi) hi = f->thi; } }
  f->zlo = lo; f->zhi = hi;
  if (lo <= hi) { f->map_lo = lo; f->map_hi = hi; }
  n->zr_calls = f->zr.calls; n->zr_always = f->zr.always;
  if (f->zchk && f->zraw) gl_zchk(f);
  if (f->zraw && lo <= hi) { f->h.zlo = lo; f->h.zhi = hi; }   /* the next frame's class 3 window: this frame's range, unmargined */
  n->frames = 1; n->batches = f->o.nb; n->verts = f->o.nv; n->dbytes = f->o.nd; n->ntex = f->o.nt; n->dropped = f->o.dropped;
  for (int i = 0; i < f->o.nb; i++) n->xbatches += f->o.b[i].kind != GERK_THROUGH;
  for (size_t i = 0; i < sizeof *n / sizeof (long); i++) { a[i] += c[i]; if (c[i] > m[i]) m[i] = c[i]; }
  f->all_dbytes += n->dbytes; f->all_tbytes += n->tbytes;
}

/* one axis of a DIRECT primitive's texels, a .. c (vertex texel coordinates), with the GS's wrap mode wm (MIN, MAX for the region modes)
   over size: the texels it can read, one more each side for bilinear taps, as a region lo .. hi that holds every texel the GS gives it
   there: CLAMP and REGION_CLAMP clamp into the region; REPEAT only when no tap wraps (a >= 0.5 and c < size - 0.5: a bilinear tap is
   floor(u - 0.5) and the next, a nearest one floor(u)).  The region is then taken out to whole GS blocks of g texels, inside MIN .. MAX
   (or the texture), when that stays within the GE's 512: every tap is still inside it and clamps where the GS's does, and a draw whose
   box moves a little from frame to frame (the codec's overlays read 115-141 x 176-198 texels of one unchanging image) gets a few regions
   the texture cache keeps instead of a new one each frame.  0, or -1 when the axis stays as it is */
static int prim_axis(int wm, int mn, int mx, int size, float a, float c, int g, int *lo, int *hi)
{
  int l = (int)floorf(a) - 1, h = (int)ceilf(c) + 1;
  if (wm == 0) { if (!(a >= 0.5f && c < (float)size - 0.5f)) return -1; mn = 0; mx = size - 1; }
  else if (wm == 1) { mn = 0; mx = size - 1; }
  else if (wm != 2 || mn > mx) return -1;
  *lo = l < mn ? mn : l > mx ? mx : l; *hi = h < mn ? mn : h > mx ? mx : h;
  if (*hi - *lo + 1 > 512) return -1;
  int bl = *lo / g * g, bh = *hi / g * g + g - 1;
  if (bl < mn) bl = mn;
  if (bh > mx) bh = mx;
  if (bh - bl + 1 <= 512) { *lo = bl; *hi = bh; }
  return 0;
}
/* a DIRECT primitive's texture as the region it reads (task #83): a 16-bit texture (the codec's overlays, 512 x 512 repeated, read
   127 x 180 of it) or one over the GE's 512 on an axis (its glow, 1024 x 1024 clamped, read 35 x 35) becomes a REGION_CLAMP CLAMP over
   the texels it can read, on each axis where prim_axis allows it.  1 with *cl, or 0: the texture as it is */
static int prim_clamp(const GfDraw *d, const GfVtx *const *v, int n, uint64_t cl0, uint64_t *cl)
{
  int tw = 1 << d->tw, th = 1 << d->th, lo[2], hi[2];
  if (!(d->tpsm == GS_CT16 || d->tpsm == GS_CT16S || tw > 512 || th > 512) || d->mxl) return 0;
  float a = 1e30f, b = 1e30f, c = -1e30f, e = -1e30f;
  for (int i = 0; i < n; i++) {
    float s, t;
    if (d->fst) { s = v[i]->u / 16.0f; t = v[i]->v / 16.0f; }
    else { if (!(v[i]->q > 0)) return 0; s = v[i]->s / v[i]->q * (float)tw; t = v[i]->t / v[i]->q * (float)th; }
    if (!(s > -4096 && s < 4096 && t > -4096 && t < 4096)) return 0;
    if (s < a) a = s;
    if (s > c) c = s;
    if (t < b) b = t;
    if (t > e) e = t;
  }
  /* a GS block's texels: 16 x 8 in CT16 / CT16S, 16 x 16 in T8, 32 x 16 in T4, 8 x 8 in the CT32 layout (CT32, CT24, T8H, T4HL, T4HH) */
  int p = d->tpsm, gu = p == GS_CT16 || p == GS_CT16S || p == GS_T8 ? 16 : p == GS_T4 ? 32 : 8, gv = p == GS_T8 || p == GS_T4 ? 16 : 8;
  int ru = !prim_axis(d->wms, d->minu, d->maxu, tw, a, c, gu, &lo[0], &hi[0]), rv = !prim_axis(d->wmt, d->minv, d->maxv, th, b, e, gv, &lo[1], &hi[1]);
  if (!ru && !rv) return 0;
  *cl = cl0;
  if (ru) *cl = (*cl & ~(3ull | 0xfffffull << 4)) | 2 | (uint64_t)lo[0] << 4 | (uint64_t)hi[0] << 14;
  if (rv) *cl = (*cl & ~(3ull << 2 | 0xfffffull << 24)) | 2 << 2 | (uint64_t)lo[1] << 24 | (uint64_t)hi[1] << 34;
  return 1;
}
void gl_prim(GlFrame *f, const GfGs *g, const GfDraw *d, const GfVtx *const *v, int n)
{
  if (g->path != 2 && g->path != 3) { f->n.path1++; return; }
  if (g->unk_used) { f->n.uncertain++; return; }
  if (__builtin_expect(f->bd & BD_SORT, 0) && gl_bd_chi == BD_CHI_SORT) { gl_bd_n[GL_BD_PRIM_OUT]++; return; }   /* gl38: chain 6's GS primitives */
  int ti = -1;
  if (d->tme) { XcTex xt; uint64_t cl; ti = gl_tex_d(f, g->gr, d->ctxt, d->fbp, &xt, tk_t16_on(f->tk) && prim_clamp(d, v, n, g->gr[0x08 + d->ctxt], &cl) ? &cl : 0); f->n.prims_tex++; }
  GerBatch b; int u = gb_state(d, ti, 0, &b);
  for (int k = 0; k < 4; k++) if (u >> k & 1) f->n.unrep[k]++;
  if (gb_prim(&f->o, &b, d, v, n)) return;
  f->n.prims++;
  if ((b.flags & GERF_ZWRITE) && b.ztst >= 2) {   /* a depth-tested depth writer (GERF_ZWRITE has the test on): the frame's range */
    uint32_t top = d->zpsm == 0x31 ? 0xffffffu : (d->zpsm & 2) ? 0xffffu : 0xffffffffu;
    for (int i = 0; i < n; i++) {
      uint32_t z = v[i]->z < top ? v[i]->z : top;
      if (!z) f->tz0++; else if (z == top) f->tztop++; else { float q = (float)z; if (q < f->tlo) f->tlo = q; if (q > f->thi) f->thi = q; }
    }
  }
  if ((d->zpsm == 0x32 || d->zpsm == 0x3a) && (b.flags & GERF_ZTEST)) f->n.z16++;
}
int gl_need, gl_need_chk; long gl_need_n, gl_need_diff;   /* sb1 (gelive.h) */
/* task #158 (Ffm 2026-11-03 13:27, "remove the rain"): MGS2_GL_STREAKS=0 leaves a streak call whose data lies in one of the rain's ranges
   out whole, as C4 off leaves out every streak call (before its decode); the other streak calls (spark.c, usp.c, the opening's without a
   block) are drawn.  MGS2_GL_STREAK_CALLS=N (fxthin.h) leaves out the calls whose block's place in the range is not a multiple of N */
static int gl_line_none(const XcHost *h, uint32_t src)
{
  for (int k = 0; k < h->nthin; k++) { const XcThin *r = &h->thin[k];
    if (r->line && src - r->lo < r->hi - r->lo && (!r->keep || (r->kcall > 1 && (src - r->lo) / FX_STREAK_BLOCK % (uint32_t)r->kcall))) return 1; }
  return 0;
}
#ifndef __psp__
/* ---- cull study (x86 census, MGS2_CULL_CEN=<file>): every converter call by 100-vblank window, chain (gl_cen_chi: the transfer's
   place in the frame's chain list, as psp/xl_psp.c ns_chain finds it; NS_CH_OTHER: not in it), kind and outcome (xconv.c xc_cen_why);
   the effects' calls also by owner (fxthin.c fx_who_name).  Reads only: nothing here changes what is drawn ---- */
#include <stdio.h>
extern int xc_cen_why, xc_cen_n, xc_cen_plane;
int gl_cen_chi = NS_CH_OTHER; long gl_cen_vb;
enum { CEN_W = 380, CEN_C = NS_CH_N, CEN_K = 9, CEN_Y = 11, CEN_O = 48, CEN_FK = 5 };
static int cen_on = -1; static const char *cen_path;
static int (*cen_t)[CEN_C][CEN_K][CEN_Y]; static long (*cen_v)[CEN_C][CEN_K][CEN_Y];
static int (*cen_o)[CEN_O][CEN_FK][CEN_Y]; static long (*cen_ov)[CEN_O][CEN_FK][CEN_Y]; static int cen_pl[CEN_W][CEN_O][64];
static char cen_on_[CEN_O][40]; static int cen_no, cen_over;
static int cen_kind(uint32_t e)
{
  return e == 0x1991d8u ? 0 : e == 0x19a9f0u ? 1 : e == 0x19ac78u ? 2 : e == VC_P07 ? 4 : e == 0x19bb50u ? 5 : e == 0x19be50u ? 6 : e == 0x19af68u ? 7 :
         gl_conv_entry(e) ? 3 : 8;
}
static void cen_print(void)
{
  FILE *fp = fopen(cen_path, "w"); if (!fp) return;
  static const char *K[CEN_K] = { "df0", "fx25f0", "fx2870", "p06", "p07", "spr", "quad", "line", "other" };
  fprintf(fp, "# cull census: win vb0 chain kind why calls verts (why: 0 drawn 1 fpos-one-point 2 fpos-all-off-one-plane 3 fpos-each-triangle-off 4 df0-cut 5 empty-other 6 bad 7 c4-none 8 left-before 9 held 10 fpos-empty-other)\n");
  for (int w = 0; w < CEN_W; w++) for (int c = 0; c < CEN_C; c++) for (int k = 0; k < CEN_K; k++) for (int y = 0; y < CEN_Y; y++)
    if (cen_t[w][c][k][y]) fprintf(fp, "c %d %d %s %d %d %ld\n", w * 100, c, K[k], y, cen_t[w][c][k][y], cen_v[w][c][k][y]);
  static const char *FK[CEN_FK] = { "fx25f0", "fx2870", "spr", "quad", "line" };
  for (int w = 0; w < CEN_W; w++) for (int o = 0; o < cen_no; o++) for (int k = 0; k < CEN_FK; k++) for (int y = 0; y < CEN_Y; y++)
    if (cen_o[w][o][k][y]) fprintf(fp, "o %d %s %s %d %d %ld\n", w * 100, cen_on_[o], FK[k], y, cen_o[w][o][k][y], cen_ov[w][o][k][y]);
  for (int w = 0; w < CEN_W; w++) for (int o = 0; o < cen_no; o++) for (int b = 1; b < 64; b++)
    if (cen_pl[w][o][b]) fprintf(fp, "p %d %s %02x %d\n", w * 100, cen_on_[o], b, cen_pl[w][o][b]);
  fprintf(fp, "# owners %d, over %d\n", cen_no, cen_over);
  fclose(fp);
}
static void gl_cen(GlFrame *f, const XlCall *c, int why, int n)
{
  if (cen_on < 0) { cen_path = getenv("MGS2_CULL_CEN"); cen_on = cen_path && *cen_path;
    if (cen_on) { cen_t = calloc(CEN_W, sizeof *cen_t); cen_v = calloc(CEN_W, sizeof *cen_v); cen_o = calloc(CEN_W, sizeof *cen_o); cen_ov = calloc(CEN_W, sizeof *cen_ov);
      if (!cen_t || !cen_v || !cen_o || !cen_ov) cen_on = 0; else atexit(cen_print); } }
  if (!cen_on) return;
  int w = (int)(gl_cen_vb / 100); if (w < 0 || w >= CEN_W) return;
  int ch = gl_cen_chi < 0 || gl_cen_chi >= CEN_C ? NS_CH_OTHER : gl_cen_chi, k = cen_kind(c->entry), y = why < 0 || why >= CEN_Y ? 5 : why;
  cen_t[w][ch][k][y]++; cen_v[w][ch][k][y] += n > 0 ? n : 0;
  int fk = k == 1 ? 0 : k == 2 ? 1 : k == 5 ? 2 : k == 6 ? 3 : k == 7 ? 4 : -1;
  if (fk < 0 || !f->ram) return;
  char nm[40]; int o;
  if (fx_who_name(f->ram, c->src, nm, sizeof nm)) snprintf(nm, sizeof nm, "(none)");
  for (o = 0; o < cen_no && strcmp(cen_on_[o], nm); o++) ;
  if (o == cen_no) { if (cen_no == CEN_O) { cen_over++; return; } snprintf(cen_on_[o], sizeof cen_on_[o], "%s", nm); cen_no++; }
  for (char *q = cen_on_[o]; *q; q++) if (*q == ' ') *q = '_';
  cen_o[w][o][fk][y]++; cen_ov[w][o][fk][y] += n > 0 ? n : 0;
  if (y == 2) cen_pl[w][o][xc_cen_plane & 63]++;
}
#define GL_CEN(why, n) gl_cen(f, c, why, n)
#else
#define GL_CEN(why, n) ((void)0)
#endif
#ifndef __psp__
/* gl38 probe (x86, MGS2_BD_PROBE=<every>): each rain owner's effect call of the frames at vblanks that are multiples of <every>: its
   kind, its data's place in its block, its vertices and their distance from the camera (clip w: the smallest, the mean, the largest) */
static void bd_probe(const GlFrame *f, const XlCall *c, int r, const GerBatch *b, const uint8_t *blob)
{
  static long every = -1; extern long gl_cen_vb;
  if (every < 0) every = getenv("MGS2_BD_PROBE") ? atol(getenv("MGS2_BD_PROBE")) : 0;
  if (!every || (c->entry != XL_FX && c->entry != XL_FX2) || gl_cen_vb % every > 1) return;
  for (int i = 0; i < f->bd_n; i++) { const FxBd *q = &f->bd_r[i];
    if (c->src - q->lo >= q->hi - q->lo) continue;
    double lo = 1e30, hi = -1e30, sum = 0; uint32_t nv = 0;
    if (r > 0 && b->kind == GERK_XFORMF) { const GerXform *x = (const GerXform *)(const void *)(blob); const VcVertF *v = (const VcVertF *)(const void *)(x + 1);
      nv = x->nv;
      for (uint32_t k = 0; k < nv; k++) { double p[3], w;
        for (int j = 0; j < 3; j++) p[j] = v[k].x * x->world[j] + v[k].y * x->world[3 + j] + v[k].z * x->world[6 + j] + x->world[9 + j];
        w = p[0] * x->proj[3] + p[1] * x->proj[7] + p[2] * x->proj[11] + x->proj[15];
        if (w < lo) lo = w; if (w > hi) hi = w; sum += w; } }
    fprintf(stderr, "bdprobe: vb %ld kind %u block %08x size %x place %x entry %06x r %d nv %u w %.1f %.1f %.1f chain %d\n", gl_cen_vb, (unsigned)q->kind,
            (unsigned)q->lo, (unsigned)(q->hi - q->lo), (unsigned)(c->src - q->lo), (unsigned)c->entry, r, (unsigned)nv, nv ? lo : 0, nv ? sum / nv : 0, nv ? hi : 0, gl_bd_chi);
    return; }
}
#endif
void gl_call(GlFrame *f, const XlCall *c)
{
  f->lit_ok = 0; f->held_cur = -1; f->held_gone = 0;
  if ((!gl_conv_entry(c->entry) && !(f->h.c4 && gl_c4_entry(c->entry))) || c->cont) { f->n.other++; return; }   /* (sb15: step 4's) */
  f->n.calls++;
#ifndef __psp__
  { extern void xc_face_cen(const XlCall *, long, int); if (c->entry == VC_P07) xc_face_cen(c, gl_cen_vb, gl_cen_chi); }   /* gl39: MGS2_FACE_CEN */
  fx_who_note(f->ram, c->entry, c->src);   /* sb15 x86 census (MGS2_FX_WHO=1) */
#endif
#ifdef MGS2_ME_SAFE
  /* task #149 / #180: the ranges and the rain's sprite blocks the host's scan found (gl_thin), taken where the scan ran without
     -DMGS2_ME_SAFE; the calls left out counted on the frame */
  if (f->ft_on && !f->ft_done && (c->entry == XL_FX || c->entry == XL_FX2 || c->entry == VC_LINE || (c->entry == VC_SPR && !f->ft_keep3))) {
    f->ft_done = 1; f->h.nthin = f->ft_n; f->h.thin = f->ft_r; }
  if (c->entry == VC_LINE && f->h.nthin && gl_line_none(&f->h, c->src)) { f->n.calls--; f->n.other++; f->line_none++; return; }   /* task #158 */
  if (c->entry == VC_SPR && f->ft_on && f->ft_done && f->ft_nd && gl_drop_in(f, c->src)) { f->n.calls--; f->n.other++; f->spr_none++; return; }   /* task #161 */
#else
  if (f->ft && !f->ft_done && (c->entry == XL_FX || c->entry == XL_FX2 || c->entry == VC_LINE || (c->entry == VC_SPR && !f->ft->keep[3]))) {   /* task #114: the frame's thinned
                                                                     effects, as they are now (task #154: the streaks too, C4 on) */
    f->ft_done = 1; f->h.nthin = fx_thin_scan(f->ft, f->ram, f->h.c4); f->h.thin = f->ft->r;
    if (f->ft->all) gl_bd_ranges(f, f->ft->b, f->ft->nb); }   /* gl38 */
  if (c->entry == VC_LINE && f->h.nthin && gl_line_none(&f->h, c->src)) { GL_CEN(8, -1); f->n.calls--; f->n.other++; f->ft->line_none++; return; }   /* task #158 */
  if (c->entry == VC_SPR && f->ft && f->ft->nd && fx_drop_has(f->ft, c->src)) { GL_CEN(8, -1); f->n.calls--; f->n.other++; f->ft->spr_none++; return; }   /* task #161 */
#endif
  if (__builtin_expect(f->bd & (BD_SORT | BD_RAIN), 0) && gl_bd_out(f, c)) { f->n.calls--; f->n.other++; return; }   /* gl38 */
  /* sb4, step c (renderer_notes 11.29): a call xc_hold_test takes is held when the frame has a record, its batch slots and data room
     beyond what the held calls may take (pend); the rest run here, after the held calls when the room they need is not certain */
  uint32_t bound; int npd;
  if (c->rec && (c->rec->lane == 4 ? f->stepc7 : f->stepc) && xc_hold_test(c, &bound, &npd)) {   /* (sb10 T2: lane 4 by its own switch) */
    if (f->h.c1 && c->rec->lane == 4) bound = xc_c1_hold_bound(c, bound);   /* sb11 C1: the room a C1 call may take */
    if (f->h.c2 && c->rec->lane == 2) bound = xc_c2_hold_bound(c, bound);   /* sb12 C2: the room a C2 call may take */
    if (f->nheld >= f->hold_max) { f->hflush[2]++; gl_flush(f); }
    if (c->rec->lane == 4 && !xc_hold7_room()) { f->hflush_log++; gl_flush(f); }   /* sb10 T2: the room for the call's copies */
    uint32_t left = gb_left(&f->o), need = (bound + 63) & ~63u;
    if (left >= f->pend && left - f->pend >= need && (!f->o.fixed || f->o.nb + 1 + npd <= f->o.cap_b)) {
      XcHeld *r = &f->held[f->nheld];
      xc_hold(c, &f->h, r);
      r->slot = gb_slot(&f->o);
      f->pend += need; f->held_cur = f->nheld++; f->held_n++; f->held7_n += c->rec->lane == 4;
      f->n.conv++; f->n.lit_calls++;   /* (xc_hold_test: the call converts and has a strip) */
      if (g_ns.tbo) { g_ns.ph_i = f->held_cur; g_ns.ph_bank = g_ns.tbo; NS_MARK(NS_P_HOLD); }   /* (gl50: and its bank) */   /* gl38: the people split (the held call timed again at its flush) */
      GL_CEN(9, -1);
      return;
    }
  }
  if (f->nheld) { uint32_t l0 = gb_left(&f->o); if (l0 < f->pend || l0 - f->pend < GL_XCAP) { f->hflush[1]++; gl_flush(f); } }
  uint32_t left = gb_left(&f->o), cap = left < GL_XCAP ? left : GL_XCAP;
  /* the converter reads the call's input in the VU memory model: every quadword decoded (sb1: a lane's P04+df0 call reads its streams
     from the game's data, the rest the translator decoded; gl_need: only the quadwords the converter reads, xl_vm_need) */
#ifndef __psp__
  if (gl_need && gl_need_chk) {   /* sb1 check: the call converted from the memory xl_vm_need leaves, then from every quadword decoded */
    static uint8_t va[16384] __attribute__((aligned(64))), d1[GL_XCAP] __attribute__((aligned(64))), d2[GL_XCAP] __attribute__((aligned(64)));
    xl_vm_need(c); memcpy(va, c->vm, sizeof va);
    xl_vm_sync();
    XlCall c2 = *c; c2.vm = va; GerBatch b1, b2; uint32_t s1 = 0, s2 = 0; memset(&b1, 0, sizeof b1); memset(&b2, 0, sizeof b2);
    int r1 = xc_call(&c2, &f->h, &b1, d1, cap, &s1), r2 = xc_call(c, &f->h, &b2, d2, cap, &s2);
    gl_need_n++;
    if (r1 != r2 || s1 != s2 || memcmp(&b1, &b2, sizeof b1) || (r1 > 0 && memcmp(d1, d2, s1))) gl_need_diff++;
  } else
#endif
  if (gl_need) { if (!(c->rec && c->rec->nf)) xl_vm_need(c); }   /* gl34: a fast native group's converter reads only what its call decoded (xlate.h XlRec nf) */
  else if (!c->rec) xl_vm_sync();
  uint8_t *blob = gb_room(&f->o, cap);
  if (!blob) { f->n.conv_full++; return; }
  GerBatch b; uint32_t size = 0;
  int r = xc_call(c, &f->h, &b, blob, cap, &size);
#ifndef __psp__
  rp_call(f, c, r, &b, blob, size);   /* gl36 probe */
  bd_probe(f, c, r, &b, blob);       /* gl38 probe */
  GL_CEN(gl_conv_entry(c->entry) || gl_c4_entry(c->entry) ? xc_cen_why : 5, xc_cen_n);
#endif
  if (r == -5) { f->n.conv_full++; return; }
  if (r < 0) { f->n.conv_bad++; return; }
  if (!r) { f->n.conv_empty++; return; }
  if (gb_xform_in(&f->o, &b, size)) { f->n.conv_full++; return; }
  f->n.conv++;
  NS_MARK(NS_LIST);
  if (b.kind == GERK_LIT) { f->lit_ok = 1; f->lit_base = f->o.room; f->n.lit_calls++; }
}
void gl_pass(GlFrame *f, const XlCall *c, int pass)
{
  if (f->held_gone) { f->held_late++; return; }   /* sb4: a pass of a held call that has run (none expected) */
  if (f->held_cur >= 0) {   /* sb4: a held call's pass: its look-up now, its batch slot where gb_xform_at would put it */
    XcHeld *r = &f->held[f->held_cur];
    if (!xc_hold_pass(c, pass, &f->h, r)) { f->n.lit_nopass++; return; }
    r->pslot[r->np - 1] = gb_slot(&f->o);
    f->n.lit_passes++;
    return;
  }
  if (!f->lit_ok) return;   /* the call's pass 1 is not in the frame */
  GerBatch b;
  if (!xc_pass(c, pass, &f->h, &b, f->o.d + f->lit_base)) { f->n.lit_nopass++; return; }
  if (gb_xform_at(&f->o, &b, f->lit_base)) { f->n.conv_full++; return; }
  f->n.lit_passes++;
}

/* gl52 N52 (gelive.h; ge/xlate.h XlN52Fn): XL_N52_PRE gl_call's test for holding the call (no side effect: 1 held, 0 not), XL_N52_HOLD
   gl_call's hold (xc_hold's work by xc_n52_hold, gl_tex52, xl_n52_img), XL_N52_PASS gl_pass's for a held call, XL_N52_END the memo
   back in the count of the CLUT loads made */
int gl_n52(GlFrame *f, int op, const XlCall *c, XlN52 *o)
{
  if (op == XL_N52_END) { f->memo.gen -= xl_n52_gofs; return 0; }
  if (op == XL_N52_PRE) {
    if ((!gl_conv_entry(c->entry)) || c->cont || !f->stepc || f->memo_check || f->m51chk || (xl_keep_bits & 12)) return 0;
    if ((f->bd & BD_SORT) && gl_bd_chi == BD_CHI_SORT) return 0;
    if (f->nheld >= f->hold_max || !xc_n52_test(c, o->hdr, f->h.c2, &o->bound, &o->npd)) return 0;
    const uint32_t left = gb_left(&f->o), need = (o->bound + 63) & ~63u;
    if (!(left >= f->pend && left - f->pend >= need && (!f->o.fixed || f->o.nb + 1 + o->npd <= f->o.cap_b))) return 0;
    o->need = need; return 1;
  }
  if (op == XL_N52_HOLD) {
    f->lit_ok = 0; f->held_cur = -1; f->held_gone = 0; f->n.calls++;
    XcHeld *r = &f->held[f->nheld]; int sk, p3;
    xc_n52_hold(c, o->hy, r, &sk, &p3);
    if (r->d.tme) (void)gl_tex52(f, c->gr, r->d.ctxt, &r->t, xl_n52_cov(o, 1, c->gr, r->d.ctxt));
    NS_PMARK(NS_P_TEX);
    xl_n52_img(o, r->img, sk, p3);
    r->slot = gb_slot(&f->o);
    f->pend += o->need; f->held_cur = f->nheld++; f->held_n++; f->n.conv++; f->n.lit_calls++;
    if (g_ns.tbo) { g_ns.ph_i = f->held_cur; g_ns.ph_bank = g_ns.tbo; NS_MARK(NS_P_HOLD); }
    return 1;
  }
  if (f->held_gone) { f->held_late++; return 0; }
  if (f->held_cur < 0) return 0;
  XcHeld *r = &f->held[f->held_cur];
  const int k = xc_n52_pass(c, (int)o->k, r);
  if (k < 0) { f->n.lit_nopass++; return 0; }
  if (r->pd[k].tme) (void)gl_tex52(f, c->gr, r->pd[k].ctxt, &r->pt[k], xl_n52_cov(o, (int)o->k, c->gr, r->pd[k].ctxt));
  r->pslot[k] = gb_slot(&f->o);
  f->n.lit_passes++;
  return 1;
}
void gl_flush(GlFrame *f)
{
  if (!f->nheld) return;
  xc_held_begin();
  uint32_t (*const ns_c)(void) = g_ns.tbo ? g_ns.clk : 0;   /* gl38: a flush inside a timed people group is not that group's time */
  const int ns_tb = g_ns.tbo;   /* gl50: the timed group's bank (NS_PN, or NS_B6W for an np6 group) */
  if (ns_c) { g_ns.clk = 0; g_ns.tbo = 0; }
  for (int i = 0; i < f->nheld; i++) {
    const XcHeld *r = &f->held[i];
    const int ps = i == g_ns.ph_i && g_ns.pclk != 0;   /* gl38 (ge/natsplit.h): the picked people call's conversion timed by stage */
    const int p6 = ps && g_ns.ph_bank == NS_B6W;   /* gl50: an np6 group's call: the scratch bank, added to its path's at the end */
    if (ps) { g_ns.clk = g_ns.pclk; g_ns.tbo = p6 ? NS_B6S : NS_PN; g_ns.p6k = 0; g_ns.last = NS_CLK(); }
    uint32_t left = gb_left(&f->o), cap = left < GL_XCAP ? left : GL_XCAP, size = 0;
    uint8_t *blob = gb_room(&f->o, cap);
    GerBatch b;
    if (!blob || xc_held_run(r, &f->h, &b, blob, cap, &size) != 1 || gb_fill_in(&f->o, r->slot, &b, size)) { f->held_bad++;
      if (ps) { g_ns.clk = 0; g_ns.tbo = 0; if (p6) { for (int k = 0; k < NS_PN; k++) g_ns.t[NS_B6S + k] = 0; g_ns.p6bad++; } } continue; }
    NS_PMARK(NS_P_FILL);
    uint32_t base = f->o.room;
    for (int k = 0; k < r->np; k++) { GerBatch pb; xc_held_pass(r, k, &pb, f->o.d + base); if (gb_fill_at(&f->o, r->pslot[k], &pb, base)) f->held_bad++; }
    if (ps) { NS_MARK(NS_P_PFILL); g_ns.clk = 0; g_ns.tbo = 0;
      if (p6) { const int kd = (unsigned)g_ns.p6k < 3u ? g_ns.p6k : 0; uint64_t *d = g_ns.t + NS_B6F + kd * NS_PN;   /* gl50 */
        for (int k = 0; k < NS_PN; k++) { d[k] += g_ns.t[NS_B6S + k]; g_ns.t[NS_B6S + k] = 0; } g_ns.p6f[kd]++; }
      else g_ns.phn++; }
  }
  g_ns.ph_i = -1;
  if (ns_c) { g_ns.clk = ns_c; g_ns.tbo = ns_tb; g_ns.last = NS_CLK(); }
  xc_held_end();
  f->nheld = 0; f->pend = 0;
  if (f->held_cur >= 0) { f->held_cur = -1; f->held_gone = 1; }
}

int gl_write(const GlFrame *f, FILE *fp, uint32_t vb)
{
  const GbOut *o = &f->o; static const uint8_t zero[64];
  GerTex *t = malloc((size_t)(o->nt ? o->nt : 1) * sizeof *t); if (!t) return -1;
  uint32_t at = (o->nd + 63) & ~63u;   /* the textures' texels and palettes after the frame's own data */
  for (int i = 0; i < o->nt; i++) {
    t[i] = o->t[i];
    if (t[i].kind != 1) continue;
    t[i].data = at; at = (at + t[i].size + 63) & ~63u;
    t[i].pal = at; at = (at + t[i].npal * 4 + 63) & ~63u;
  }
  GerHeader hd = { GER_MAGIC, vb, (uint32_t)o->nb, (uint32_t)o->nv, (uint32_t)o->nt, at, 0, 0, 0, 0, 480, 272, (float)o->zk,
                   f->zraw ? f->map_lo : 0, f->zraw ? f->map_hi : 0 };
  hd.off_batch = 64; hd.off_vert = (hd.off_batch + o->nb * (uint32_t)sizeof(GerBatch) + 63) & ~63u;
  hd.off_tex = (hd.off_vert + o->nv * (uint32_t)sizeof(GerVert) + 63) & ~63u;
  hd.off_data = (hd.off_tex + o->nt * (uint32_t)sizeof(GerTex) + 63) & ~63u;
  fwrite(&hd, sizeof hd, 1, fp); fwrite(zero, 64 - sizeof hd, 1, fp);
  fwrite(o->b, sizeof(GerBatch), (size_t)o->nb, fp); fwrite(zero, hd.off_vert - hd.off_batch - o->nb * sizeof(GerBatch), 1, fp);
  fwrite(o->v, sizeof(GerVert), (size_t)o->nv, fp); fwrite(zero, hd.off_tex - hd.off_vert - o->nv * sizeof(GerVert), 1, fp);
  fwrite(t, sizeof(GerTex), (size_t)o->nt, fp); fwrite(zero, hd.off_data - hd.off_tex - o->nt * sizeof(GerTex), 1, fp);
  fwrite(o->d, 1, o->nd, fp);
  uint32_t pos = o->nd;
  for (int i = 0; i < o->nt; i++) {
    if (t[i].kind != 1) continue;
    fwrite(zero, t[i].data - pos, 1, fp); fwrite(f->tdata[i], 1, t[i].size, fp); pos = t[i].data + t[i].size;
    fwrite(zero, t[i].pal - pos, 1, fp); if (t[i].npal) fwrite(f->tpal[i], 4, t[i].npal, fp); pos = t[i].pal + t[i].npal * 4;
  }
  fwrite(zero, at - pos, 1, fp);
  free(t);
  return ferror(fp) ? -1 : 0;
}

static uint64_t hw(uint64_t h, const void *p, uint32_t n)   /* n bytes as 32-bit words, the last ones a byte at a time */
{
  const uint8_t *b = p; uint32_t i = 0, w;
  for (; i + 4 <= n; i += 4) { memcpy(&w, b + i, 4); h ^= w; h *= 0x100000001b3ull; }
  for (; i < n; i++) { h ^= b[i]; h *= 0x100000001b3ull; }
  return h;
}
/* gl41: on the PSP too (psp/xl_psp.c prints it with each digest picture); x86 code unchanged */
uint64_t gl_digest_c(const GlFrame *f)
{
  const GbOut *o = &f->o; uint64_t h = 0xcbf29ce484222325ull;
  uint32_t n[3] = { (uint32_t)o->nb, (uint32_t)o->nv, (uint32_t)o->nt };
  h = hw(h, n, sizeof n);
  for (int i = 0; i < o->nb; i++) {
    GerBatch b = o->b[i];
    if (b.kind == GERK_THROUGH) { h = hw(h, &b, sizeof b); continue; }   /* (first: its vertices' index, not the data's offset) */
    const uint8_t *p = o->d + b.first; b.first = 0; h = hw(h, &b, sizeof b);
    if (b.kind == GERK_LIT) {
      const GerLit *l = (const GerLit *)p;
      if (l->pass & GERL_NGE) {   /* native step 2, N-ref: hashed as today's batch (its GerLit's pass and offsets today's: NgeC2Tail) */
        const GerC2 *g = (const GerC2 *)(p + l->vtx); const NgeC2Tail *tl = (const NgeC2Tail *)(const void *)((const uint8_t *)g + GERC2_SIZE(g->skin));
        GerLit e = *l; const int32_t at = -l->xf; e.pass &= ~GERL_NGE; e.vtx = (int32_t)tl->og - at; e.run = (int32_t)tl->orun - at;
        h = hw(h, &e, sizeof e);
      } else h = hw(h, l, sizeof *l);
      h = hw(h, p + l->xf, sizeof(GerXform));
      if (l->pass & GERL_C1) {   /* sb11 C1: its GerC1, then the pass's vertices */
        const GerC1 *g = (const GerC1 *)(p + l->vtx);
        h = hw(h, g, GERC1_SIZE(g->nw)); h = hw(h, (const uint8_t *)g + g->voff[(l->pass & 15) - 1], l->nv * l->stride);
      } else if (l->pass & GERL_C2) {   /* sb12 C2: its GerC2, then the pass's vertices */
        const GerC2 *g = (const GerC2 *)(p + l->vtx);
        h = hw(h, g, GERC2_SIZE(g->skin));
        h = hw(h, nge_c2v(l->pass, g, GERC2_SIZE(g->skin), g->voff[(l->pass & 15) - 1]), l->nv * l->stride);   /* (native step 2: N-ref, the arena's) */
      } else h = hw(h, p + l->vtx, l->nv * l->stride);
      h = hw(h, p + l->run, l->nst * 4);
    } else if (b.kind == GERK_XFORM && ((const GerXform *)p)->pad == NGE_MAGIC) {   /* native step 1: as today's batch would be (pad 0,
                                                                                      its vertices and strips after it, no indices: noidx) */
      GerXform x = *(const GerXform *)p; x.pad = 0;
      h = hw(h, &x, sizeof x); h = hw(h, nge_xv((const GerXform *)p), x.nv * (uint32_t)sizeof(VcVert));
      h = hw(h, nge_xr((const GerXform *)p), x.nst * 4);
    } else {
      const GerXform *x = (const GerXform *)p;
      uint32_t sz = b.kind == GERK_XFORM ? (uint32_t)sizeof *x + x->nv * (uint32_t)sizeof(VcVert) + x->nst * 4 + x->nidx * 2 :
                    (uint32_t)sizeof *x + (x->nv + x->nfv) * (uint32_t)sizeof(VcVertF) + ((x->nv + 3) & ~3u) + x->nfan * 4;
      h = hw(h, p, sz);
    }
  }
  h = hw(h, o->v, (uint32_t)o->nv * (uint32_t)sizeof *o->v);
  for (int i = 0; i < o->nt; i++) {
    h = hw(h, &o->t[i], sizeof o->t[i]);
    if (o->t[i].kind != 1) continue;
    if (f->tdata[i]) h = hw(h, f->tdata[i], f->tsize[i]);
    if (f->tpal[i]) h = hw(h, f->tpal[i], o->t[i].npal * 4);
  }
  float z[4] = { f->zlo, f->zhi, f->map_lo, f->map_hi }; h = hw(h, z, sizeof z);
  return h;
}
uint64_t gl_digest(const GlFrame *f, const GxList *l)
{
  const GbOut *o = &f->o; uint64_t h = 0xcbf29ce484222325ull;
  uint32_t n[5] = { (uint32_t)o->nb, (uint32_t)o->nv, o->nd, l->naux, (uint32_t)o->nt };
  h = hw(h, &l->dig, 8); h = hw(h, n, sizeof n);
  h = hw(h, o->b, n[0] * (uint32_t)sizeof *o->b); h = hw(h, o->v, n[1] * (uint32_t)sizeof *o->v); h = hw(h, o->d, o->nd);
  h = hw(h, l->aux + l->alow, l->naux);   /* (aux is taken from the top down: gelist.h) */
  for (int i = 0; i < o->nt; i++) {
    h = hw(h, &o->t[i], sizeof o->t[i]);
    if (o->t[i].kind != 1) continue;
    if (f->tdata[i]) h = hw(h, f->tdata[i], f->tsize[i]);
    if (f->tpal[i]) h = hw(h, f->tpal[i], o->t[i].npal * 4);
  }
  for (int i = 0; i < o->nb; i++) {   /* native step 1: the cooked vertices and strips a native batch draws */
    const GerXform *x = (const GerXform *)(o->d + o->b[i].first);
    if (o->b[i].kind != GERK_XFORM || x->pad != NGE_MAGIC) continue;
    h = hw(h, nge_xv(x), x->nv * (uint32_t)sizeof(VcVert)); h = hw(h, nge_xr(x), x->nst * 4);
  }
  return h;
}
