/* xlme.c: the picture's loop on the Media Engine, the parts between the records and the translator (task #149; xlme.h).  The late walk
   is me13 b's (boot/xlive_chk_g.c lw_walk, lw_run, lw_seen, lw_q, lw_dma; me_step1_notes.md 2) moved here with its counts in the XmPic;
   the switches are psp/xl_psp.c xlive_chk_dma's, the callbacks its on_call, on_pass, on_flush and on_prim without the host's timing,
   the frame's end, list and start its xl_psp_frame and gl_list without the GE and the display (those stay on the main CPU). */
#include <string.h>
#include "xlme.h"
#include "hot39.h"   /* gl39 */
#include "me_rt.h"                      /* -DMGS2_ME_SAFE: ME_CALLP and the C library's calls on the ME */
#include "../runtime/host_time.h"       /* OPT_* and OPT2_* (only the bits: the switches come with each record, never from g_opt) */
#include "xlview.h"                     /* task #180: a transfer's copy (step 4b) */
#include "nge.h"                        /* native step 1 (MGS2_NGE) */

long xm_lw7_miss[8] H39, xm_lw3_miss[8] H39;
#ifndef __psp__
long xm_lw_ncmd[256];
#endif

/* ---- the late walk with the lanes ---- */
typedef struct { uint32_t left, cmd, cl, wl; } LwLoc;   /* runtime/ee_io.h VifLoc: the walk's state a lane leaves */
static const uint8_t *lw_mem, *lw_spr; static uint32_t lw_size;   /* the bytes the lanes read (lw_lanes.h lw_ptr) */
static XmView *lw_view;                 /* task #180: the walk's view of the transfer's copy, or 0 (lw_lanes.h lw_ptr, lw_tp) */
static inline const uint32_t *lw_tp(uint32_t a)   /* a lane's next slot or prim (lw_lanes.h, after tools/dev/me18/lw_view.py) */
{ return lw_view ? xv_q(lw_view, a) : (const uint32_t *)((a & 0x80000000u) ? lw_spr + (a & 0x3ff0) : lw_mem + (a & (lw_size - 1) & ~15u)); }
/* native step 1: the next native group's key (RAM offset) while a transfer with groups is walked, else none: lanes 3 and 4, which take
   runs of prims and slots, stop before it (lw_lanes.h), so the walk comes to the tag where the group is merged */
static uint32_t lw_stop = 0xffffffffu; static long lw_stop_hit;
#define LW_STOP(a) (!((a) & 0x80000000u) && ((a) & (lw_size - 1) & ~15u) >= lw_stop && (lw_stop_hit++, 1))
#define lw_ncmd xm_lw_ncmd
#define lw7_miss xm_lw7_miss
#define lw3_miss xm_lw3_miss
#include "lw_lanes.h"
#undef lw_ncmd
#undef lw7_miss
#undef lw3_miss
/* ---- native step 1: ship-mesh groups from records (xlme.h XmPic; ge/natp04.h the front end) ---- */
static long lw_nat_in, lw_nat_out, lw_nat_part;
NatSplit g_ns = { .ph_i = -1 };   /* gl34 (ge/natsplit.h); gl38: no held call picked */
/* n quadwords at guest address a in one piece, as lw_ptr, the view's reads counted apart: whole in the copy, or whole outside it */
static inline __attribute__((always_inline)) const uint32_t *lw_nptr(uint32_t a, uint32_t n)
{
  uint32_t k; XmView *v = lw_view; int i;
  if (!(a & 0x80000000u)) { k = a & (lw_size - 1) & ~15u; if (k + 16 * n > lw_size) return 0; if (!v) return (const uint32_t *)(lw_mem + k); }
  else { uint32_t o = a & 0x3ff0; if (o + 16 * n > 0x4000u) return 0; if (!v) return (const uint32_t *)(lw_spr + o); k = XV_SPR + o; }
  i = xv_find(v, k);
  if (i >= 0) { if (v->x[i].a1 - k < 16 * n) { lw_nat_part++; return 0; } lw_nat_in++; return (const uint32_t *)(v->arena + v->x[i].off + (k - v->x[i].a0)); }
  i = -i - 1;
  if (i < v->n && v->x[i].a0 - k < 16 * n) { lw_nat_part++; return 0; }
  lw_nat_out++;
  return (const uint32_t *)(k >= XV_SPR ? v->spr + (k - XV_SPR) : v->mem + k);
}
/* gl34 (the fast front end's groups, NATG_FAST): lw_nptr with a hint of its own for each kind of pointer (the block, the material and the
   three streams lie apart, so the view's one hint misses at nearly every pointer and the look-up searches the extents).  The same answer
   as lw_nptr whatever the hints hold: a hint only says where the search starts (an index out of range: the whole list), and the view's
   own hint is not touched.  lw_nh_chk > 0 (the host's switch MGS2_NAT_HCHK): each answer against lw_nptr's, lw_nh_n[1] the differing */
static int lw_nh[5]; long lw_nh_n[3]; int lw_nh_chk;
static inline __attribute__((always_inline)) const uint32_t *lw_nptr_h1(uint32_t a, uint32_t n, int s, long *cnt)
{
  uint32_t k; XmView *v = lw_view; const XvExt *x; int i, lo, hi, vn;
  if (!(a & 0x80000000u)) { k = a & (lw_size - 1) & ~15u; if (k + 16 * n > lw_size) return 0; if (!v) return (const uint32_t *)(lw_mem + k); }
  else { uint32_t o = a & 0x3ff0; if (o + 16 * n > 0x4000u) return 0; if (!v) return (const uint32_t *)(lw_spr + o); k = XV_SPR + o; }
  x = v->x; vn = v->n; i = lw_nh[s]; lo = 0; hi = vn;
  if ((unsigned)i < (unsigned)vn) {
    if (x[i].a0 <= k) {
      if (k < x[i].a1) goto in;
      if (i + 1 == vn || k < x[i + 1].a0) { i++; goto out; }   /* between the hint's extent and the next: i the first above k */
      lo = i + 1; }
    else hi = i;
  }
  while (lo < hi) { int m = (lo + hi) >> 1; if (x[m].a1 <= k) lo = m + 1; else hi = m; }
  i = lo;                                                       /* the first extent ending above k (vn: none) */
  if (i < vn && x[i].a0 <= k) { lw_nh[s] = i; goto in; }
  lw_nh[s] = i - 1;
out:
  if (i < vn && x[i].a0 - k < 16 * n) { cnt[2]++; return 0; }
  cnt[1]++;
  return (const uint32_t *)(k >= XV_SPR ? v->spr + (k - XV_SPR) : v->mem + k);
in:
  if (x[i].a1 - k < 16 * n) { cnt[2]++; return 0; }
  cnt[0]++;
  return (const uint32_t *)(v->arena + x[i].off + (k - x[i].a0));
}
static inline __attribute__((always_inline)) const uint32_t *lw_nptr_h(uint32_t a, uint32_t n, int s)
{
  long c[3] = { 0, 0, 0 }; const uint32_t *p = lw_nptr_h1(a, n, s, c);
  lw_nh_n[0]++;
  if (lw_nh_chk > 0) { const uint32_t *q = lw_nptr(a, n); lw_nh_n[2]++; if (p != q) lw_nh_n[1]++; return q; }   /* (lw_nptr counted the read) */
  lw_nat_in += c[0]; lw_nat_out += c[1]; lw_nat_part += c[2];
  return p;
}
#define NATP_PTR(a, n) lw_nptr((a), (n))
#define NATP_PTRH(a, n, s) lw_nptr_h((a), (n), (s))
#define NATP_SPAN(p, nw, a) xl_vif1_span((p), (nw), (a))
#include "natp04.h"
#include "natp06.h"   /* native step 2: the people's front end (nat_p06_group) */
#ifndef __psp__
/* ---- gl51 memo probe (x86 twin only; MGS2_P51=<from>:<to>[:<page scan 0/1>]): for every native group (ship: lw_nat, people: lw_nat6)
   in vblanks from..to, hashes of its inputs by kind, and whether the same hash was seen in the previous picture (a memo keyed by those
   inputs, kept one picture, would have hit).  Levels: 0 FULL (record without key / packet pointer, the VU memory the converter reads, the
   streams, VU abs 2..5, the incoming GS registers, the A+D words kicked, the texture identities used), 1 STATE (incoming GS registers,
   A+D words, texture identities, header y, entry, the template's PRIM), 2 STATE without the texture identities, 3 TEX (the texture
   identities alone), 4 GEOM (record, VU memory, streams, abs 2..5), 5 STATE without the incoming GS registers.  One line a 100 vblanks.
   Reads only: nothing here changes what the walk, the translator or the converters do (no counted pointer, no VU decode) */
#include <stdio.h>
#include <stdlib.h>
extern int xl_p51_in; extern uint64_t xl_p51_ad; extern uint32_t xl_p51_top; extern long xl_p51_nad;
extern long gl_cen_vb; extern const uint32_t *xl_vm_peek(uint32_t qa);
static int p51_on = -1, p51_pg; static long p51_from, p51_to;
static uint64_t p51_th; static int p51_tn, p51_tbad; static uint64_t p51_tk[8];
#define P51_L 7
#define P51_HS 8192
static uint64_t p51_set[2][P51_L][2][P51_HS];   /* [kind][level][cur / prev][slot] */
static int p51_cur;
static long p51_n[2], p51_hit[2][P51_L], p51_tex[2], p51_rt[2], p51_dist[2][P51_L];   /* per 100-vblank window */
static long p51_inv[9], p51_inv0[9], p51_pics, p51_win = -1; static int p51_haveinv;
static long p51_tot_n[2], p51_tot_hit[2][P51_L];
static long p51_pgsw, p51_pgn, p51_pgpics;
static long p51_r_n[2], p51_r_found[2], p51_r_cl[2], p51_r_new[2], p51_r_conf[2], p51_r_bad[2], p51_r_nopg[2], p51_r_ov[2], p51_r_shown;
static long p51_c_n[2], p51_c_new[2], p51_c_st[2], p51_c_sc[2], p51_c_over;   /* (tw4) the cooked-state check */
static void p51_mix(uint64_t *h, uint64_t w) { *h = (*h ^ w) * 0x100000001b3ull; *h ^= *h >> 29; }
static void p51_mixb(uint64_t *h, const void *p, uint32_t n) { const uint32_t *w = p; for (uint32_t i = 0; i < n / 4; i++) p51_mix(h, w[i]); }
static int p51_put(uint64_t *t, uint64_t h)   /* 1: newly put (a distinct hash in this picture) */
{
  if (!h) h = 1;
  uint32_t i = (uint32_t)(h >> 40) & (P51_HS - 1);
  for (int k = 0; k < P51_HS; k++, i = (i + 1) & (P51_HS - 1)) { if (t[i] == h) return 0; if (!t[i]) { t[i] = h; return 1; } }
  return 0;
}
static int p51_has(const uint64_t *t, uint64_t h)
{
  if (!h) h = 1;
  uint32_t i = (uint32_t)(h >> 40) & (P51_HS - 1);
  for (int k = 0; k < P51_HS; k++, i = (i + 1) & (P51_HS - 1)) { if (t[i] == h) return 1; if (!t[i]) return 0; }
  return 0;
}
static void p51_setup(void)
{
  const char *e = getenv("MGS2_P51"); p51_on = 0;
  if (e && sscanf(e, "%ld:%ld:%d", &p51_from, &p51_to, &p51_pg) >= 2) { p51_on = 1; fprintf(stderr, "p51: memo probe vb %ld-%ld, page scan %d\n", p51_from, p51_to, p51_pg); }
}
static int p51_now(void) { if (p51_on < 0) p51_setup(); return p51_on && gl_cen_vb >= p51_from && gl_cen_vb <= p51_to; }
static void p51_line(long w)
{
  for (int k = 0; k < 2; k++) {
    if (!p51_n[k]) continue;
    fprintf(stderr, "p51 vb %ld-%ld %s: groups %ld pics %ld; hit full %.4f state %.4f state-tex %.4f tex %.4f geom %.4f state-gsin %.4f state-noframe %.4f; distinct a picture"
            " full %.1f state %.1f state-tex %.1f tex %.1f; tex asks %ld, none/rt/lost %ld\n", w * 100, w * 100 + 99, k ? "people" : "ship",
            p51_n[k], p51_pics, (double)p51_hit[k][0] / p51_n[k], (double)p51_hit[k][1] / p51_n[k], (double)p51_hit[k][2] / p51_n[k],
            (double)p51_hit[k][3] / p51_n[k], (double)p51_hit[k][4] / p51_n[k], (double)p51_hit[k][5] / p51_n[k], (double)p51_hit[k][6] / p51_n[k],
            p51_pics ? (double)p51_dist[k][0] / p51_pics : 0, p51_pics ? (double)p51_dist[k][1] / p51_pics : 0, p51_pics ? (double)p51_dist[k][2] / p51_pics : 0,
            p51_pics ? (double)p51_dist[k][3] / p51_pics : 0, p51_tex[k], p51_rt[k]);
    p51_tot_n[k] += p51_n[k]; for (int l = 0; l < P51_L; l++) p51_tot_hit[k][l] += p51_hit[k][l];
  }
  if (p51_pics && p51_haveinv) {
    fprintf(stderr, "p51 vb %ld-%ld inval a picture: uploads %.1f local copies %.1f drawn areas %.1f clut loads %.1f tk evicted %.2f tk misses %.2f pal misses %.2f"
            " tex rt %.2f tk uses %.1f; page clut swaps (+0x344) %.2f of %.1f pages\n", w * 100, w * 100 + 99,
            (double)(p51_inv[0] - p51_inv0[0]) / p51_pics, (double)(p51_inv[1] - p51_inv0[1]) / p51_pics, (double)(p51_inv[2] - p51_inv0[2]) / p51_pics,
            (double)(p51_inv[3] - p51_inv0[3]) / p51_pics, (double)(p51_inv[4] - p51_inv0[4]) / p51_pics, (double)(p51_inv[5] - p51_inv0[5]) / p51_pics,
            (double)(p51_inv[6] - p51_inv0[6]) / p51_pics, (double)(p51_inv[7] - p51_inv0[7]) / p51_pics, (double)(p51_inv[8] - p51_inv0[8]) / p51_pics,
            p51_pgpics ? (double)p51_pgsw / p51_pgpics : 0, p51_pgpics ? (double)p51_pgn / p51_pgpics : 0);
  }
  for (int k = 0; k < 2; k++) if (p51_c_n[k]) {
    fprintf(stderr, "p51 vb %ld-%ld cook %s: GS states %ld, keys new %ld, STATE CHANGED %ld, screen/fog changed %ld (table full %ld)\n", w * 100, w * 100 + 99,
            k ? "people" : "ship", p51_c_n[k], p51_c_new[k], p51_c_st[k], p51_c_sc[k], p51_c_over);
    p51_c_n[k] = p51_c_new[k] = p51_c_st[k] = p51_c_sc[k] = 0; }
  for (int k = 0; k < 2; k++) if (p51_r_n[k])
    fprintf(stderr, "p51 vb %ld-%ld rec %s: look-ups %ld, TEX0 = a record's %ld (CLAMP too %ld), keys new %ld, CONFLICTS %ld, no page %ld, page with a CLUT override %ld,"
            " not a record's TEX0 %ld\n", w * 100, w * 100 + 99, k ? "people" : "ship", p51_r_n[k], p51_r_found[k], p51_r_cl[k], p51_r_new[k], p51_r_conf[k],
            p51_r_nopg[k], p51_r_ov[k], p51_r_bad[k]);
  memset(p51_r_n, 0, sizeof p51_r_n); memset(p51_r_found, 0, sizeof p51_r_found); memset(p51_r_cl, 0, sizeof p51_r_cl); memset(p51_r_new, 0, sizeof p51_r_new);
  memset(p51_r_conf, 0, sizeof p51_r_conf); memset(p51_r_nopg, 0, sizeof p51_r_nopg); memset(p51_r_ov, 0, sizeof p51_r_ov); memset(p51_r_bad, 0, sizeof p51_r_bad);
  memset(p51_n, 0, sizeof p51_n); memset(p51_hit, 0, sizeof p51_hit); memset(p51_tex, 0, sizeof p51_tex); memset(p51_rt, 0, sizeof p51_rt);
  memset(p51_dist, 0, sizeof p51_dist); p51_pics = 0; memcpy(p51_inv0, p51_inv, sizeof p51_inv); p51_pgsw = p51_pgn = p51_pgpics = 0;
}
static int p51_pgdue;
void xm_p51_pic(long a, long b, long c, long d, long e, long f, long g, long h, long i)   /* a picture begins (ge/gelive.c gl_begin) */
{
  if (p51_on < 0) p51_setup();
  if (!p51_on) return;
  const long v[9] = { a, b, c, d, e, f, g, h, i };
  long w = gl_cen_vb / 100;
  if (w != p51_win) { if (p51_win >= 0) p51_line(p51_win); p51_win = w; }
  memcpy(p51_inv, v, sizeof v); if (!p51_haveinv) { memcpy(p51_inv0, v, sizeof v); p51_haveinv = 1; }
  if (gl_cen_vb < p51_from || gl_cen_vb > p51_to) return;
  p51_pics++; p51_pgdue = p51_pg;
  p51_cur ^= 1;
  for (int k = 0; k < 2; k++) for (int l = 0; l < P51_L; l++) memset(p51_set[k][l][p51_cur], 0, sizeof p51_set[k][l][p51_cur]);
}
static uint64_t p51_lt0[8], p51_lcl[8]; static uint32_t p51_lx[8]; static const void *p51_ld[8], *p51_lp[8]; static uint32_t p51_lds[8], p51_lnp[8];
void xm_p51_tex(uint64_t k, uint32_t x, const uint64_t *gr, int ctxt, const void *d, uint32_t ds, const void *pl, uint32_t np)   /* a texture look-up inside a probed group (ge/gelive.c gl_tex_cb) */
{
  p51_mix(&p51_th, k); p51_mix(&p51_th, x);
  if (p51_tn < 8) { p51_tk[p51_tn] = k; p51_lt0[p51_tn] = gr[0x06 + ctxt]; p51_lcl[p51_tn] = gr[0x08 + ctxt]; p51_lx[p51_tn] = x; p51_ld[p51_tn] = d; p51_lds[p51_tn] = ds; p51_lp[p51_tn] = pl; p51_lnp[p51_tn] = np; } p51_tn++;
  if ((int64_t)k < 0) p51_tbad++;
}
/* gl51, texture identity from the libdg record (the reference reading A): a mesh packet's material pointer (desc+0x14 .. 0x1c, the REF
   address of the record's GS block) gives TEX0 / CLAMP as data words of its A+D list; the archive (page) by the record's code at -0x0c
   (page +0x328), its CLUT override +0x344, texels +0x33c, CLUT +0x340.  Per look-up: the group's effective record (the half's last sent,
   by the call's T) whose TEX0 is the GS's at the look-up; the key (record, the page's three pointers) mapped to the cache's texture key
   over the whole probe: a key met again with another texture key is a conflict */
static uint32_t p51_eff[1024][3];             /* the material pointer last sent to VU address T + 0xe8 + 8 j */
static uint32_t p51_pcode[64], p51_ppg[64], p51_pov[64], p51_ptx[64], p51_pcl[64]; static int p51_pn;
#define P51_RK (1 << 17)
static uint64_t p51_rk[P51_RK], p51_rv[P51_RK], p51_rt0v[P51_RK], p51_rch[P51_RK]; static long p51_rvb[P51_RK], p51_r_csame, p51_r_t0same;
static uint64_t p51_chash(int i)   /* (tw3) the look-up's texture content: texels, palette, sizes */
{ uint64_t h = 0xcbf29ce484222325ull ^ p51_lds[i] ^ (uint64_t)p51_lnp[i] << 40; const uint8_t *b = p51_ld[i];
  if (b) for (uint32_t k = 0; k < p51_lds[i]; k++) h = (h ^ b[k]) * 0x100000001b3ull;
  b = p51_lp[i]; if (b) for (uint32_t k = 0; k < 4 * p51_lnp[i]; k++) h = (h ^ b[k]) * 0x100000001b3ull;
  return h; }
static int p51_rec_ad(uint32_t m, int reg, uint64_t *v)   /* the A+D list at guest m: the data written to reg (1), else 0 */
{
  if (!lw_mem || (m & 0x1ffffffu) + 0x90 > lw_size) return 0;
  const uint32_t *q = (const uint32_t *)(lw_mem + (m & 0x1ffffffu)); const uint32_t nreg = q[1] >> 28 ? q[1] >> 28 : 16, nl = (q[0] & 0x7fff) * nreg;
  if (nl < 1 || nl > 7) return 0;
  for (uint32_t k = 1; k <= nl; k++) { const uint32_t *d = q + 4 * k;
    { const uint32_t ri = (k - 1) % nreg; if (((ri < 8 ? q[2] >> (4 * ri) : q[3] >> (4 * (ri - 8))) & 0xf) != 0xe) continue; }
    if ((int)(d[2] & 0xff) == reg) { *v = d[0] | (uint64_t)d[1] << 32; return 1; } }
  return 0;
}
static void p51_rec_check(int kind)
{
  const uint32_t T = xl_p51_top & 1023;
  for (int i = 0; i < p51_tn && i < 8; i++) {
    p51_r_n[kind]++;
    uint32_t r = 0;
    for (int j = 0; j < 3 && !r; j++) { uint64_t t0; const uint32_t m = p51_eff[T][j];
      if (m && (p51_rec_ad(m, 0x06, &t0) || p51_rec_ad(m, 0x07, &t0)) && t0 == p51_lt0[i]) r = m; }
    if (!r) { p51_r_bad[kind]++; if (p51_r_shown < 6) { p51_r_shown++; fprintf(stderr, "p51 rec: vb %ld kind %d look-up %d TEX0 %016llx not in the records %08x %08x %08x (T %03x)\n",
              gl_cen_vb, kind, i, (unsigned long long)p51_lt0[i], p51_eff[T][0], p51_eff[T][1], p51_eff[T][2], T); } continue; }
    p51_r_found[kind]++;
    { uint64_t cl; if ((p51_rec_ad(r, 0x08, &cl) || p51_rec_ad(r, 0x09, &cl)) && cl == p51_lcl[i]) p51_r_cl[kind]++; }
    const uint32_t code = (r & 0x1ffffffu) >= 0x10 ? *(const uint32_t *)(lw_mem + (r & 0x1ffffffu) - 0x0c) : 0;
    int pi = -1; for (int k = 0; k < p51_pn; k++) if (p51_pcode[k] == code) { pi = k; break; }
    if (pi < 0) p51_r_nopg[kind]++;
    else if (p51_pov[pi]) p51_r_ov[kind]++;
    uint64_t key = (uint64_t)r << 32 ^ (pi < 0 ? 0xffffffffu : p51_pov[pi]) ^ (pi < 0 ? 0 : (uint64_t)p51_ptx[pi] * 0x9e3779b1u) ^ (pi < 0 ? 0 : (uint64_t)p51_pcl[pi] << 7);
    key ^= (uint64_t)(p51_lx[i] & 0xff) << 56;   /* (the look-up's lowest alpha is the texture's: kept with it) */
    uint32_t h = (uint32_t)((key * 0x9e3779b97f4a7c15ull) >> 47);
    for (int n = 0; n < P51_RK; n++, h = (h + 1) & (P51_RK - 1)) {
      if (!p51_rk[h]) { p51_rk[h] = key | 1; p51_rv[h] = p51_tk[i]; p51_rt0v[h] = p51_lt0[i]; p51_rch[h] = p51_chash(i); p51_rvb[h] = gl_cen_vb; p51_r_new[kind]++; break; }
      if (p51_rk[h] == (key | 1)) { if (p51_rv[h] != p51_tk[i]) { p51_r_conf[kind]++; const uint64_t ch = p51_chash(i);
          if (ch == p51_rch[h]) p51_r_csame++; if (p51_lt0[i] == p51_rt0v[h]) p51_r_t0same++;
          if (p51_r_shown < 24) { p51_r_shown++; fprintf(stderr, "p51 rec: vb %ld kind %d record %08x code %08x page %d: texture key changed %016llx -> %016llx,"
            " TEX0 %016llx -> %016llx, content %s, last seen vb %ld, look-up %d minalpha/kind %03x\n", gl_cen_vb, kind, r, code, pi,
            (unsigned long long)p51_rv[h], (unsigned long long)p51_tk[i], (unsigned long long)p51_rt0v[h], (unsigned long long)p51_lt0[i],
            ch == p51_rch[h] ? "same" : "DIFFERS", p51_rvb[h], i, p51_lx[i]); }
          p51_rv[h] = p51_tk[i]; p51_rt0v[h] = p51_lt0[i]; p51_rch[h] = ch; }
        p51_rvb[h] = gl_cen_vb; break; }
    }
  }
}
/* gl51 (tw4): is each GS state of the group (xconv.c xc_gs, in order) a function of the group's records and its ordinal?  key (kind,
   records, ordinal) -> the state without the screen's fields; the screen's fields (offset, scissor, FOGCOL) counted apart */
extern uint64_t xc_p51_st[8], xc_p51_sc[8]; extern int xc_p51_n;
#define P51_CK (1 << 16)
static uint64_t p51_ck[P51_CK], p51_cst[P51_CK], p51_csc[P51_CK];
static int p51_c_shown;
static void p51_cook_check(int kind, uint32_t T_)
{
  for (int k = 0; k < xc_p51_n && k < 8; k++) {
    p51_c_n[kind]++;
    uint64_t key = 0x9e37 + (uint64_t)kind; for (int j = 0; j < 3; j++) key = (key ^ p51_eff[T_][j]) * 0x100000001b3ull;
    key = (key ^ (uint64_t)k) * 0x100000001b3ull;
    uint32_t h = (uint32_t)((key * 0x9e3779b97f4a7c15ull) >> 48);
    int n = 0;
    for (; n < P51_CK; n++, h = (h + 1) & (P51_CK - 1)) {
      if (!p51_ck[h]) { p51_ck[h] = key | 1; p51_cst[h] = xc_p51_st[k]; p51_csc[h] = xc_p51_sc[k]; p51_c_new[kind]++; break; }
      if (p51_ck[h] == (key | 1)) {
        if (p51_cst[h] != xc_p51_st[k]) { p51_c_st[kind]++; p51_cst[h] = xc_p51_st[k];
          if (p51_c_shown < 12) { p51_c_shown++; fprintf(stderr, "p51 cook: vb %ld kind %d records %08x %08x %08x ordinal %d: state changed\n", gl_cen_vb, kind,
                                                       p51_eff[T_][0], p51_eff[T_][1], p51_eff[T_][2], k); } }
        if (p51_csc[h] != xc_p51_sc[k]) { p51_c_sc[kind]++; p51_csc[h] = xc_p51_sc[k]; }
        break; }
    }
    if (n == P51_CK) p51_c_over++;
  }
}
static const uint8_t P51_GSR[] = { 0x00, 0x06, 0x07, 0x08, 0x09, 0x14, 0x15, 0x16, 0x17, 0x18, 0x19, 0x1a, 0x1b, 0x1c, 0x1d, 0x3b, 0x3d, 0x3f,
                                   0x40, 0x41, 0x42, 0x43, 0x44, 0x45, 0x46, 0x47, 0x48, 0x49, 0x4a, 0x4b, 0x4c, 0x4d, 0x4e, 0x4f };
static uint64_t p51_gsin, p51_gsnf;
static void p51_begin(void)
{
  const uint64_t *gr = xl_gs(); p51_gsin = 0x51;
  for (unsigned i = 0; i < sizeof P51_GSR; i++) p51_mix(&p51_gsin, gr[P51_GSR[i]]);
  p51_gsnf = 0x52; for (unsigned i = 0; i < sizeof P51_GSR; i++) if (P51_GSR[i] != 0x4c && P51_GSR[i] != 0x4d) p51_mix(&p51_gsnf, gr[P51_GSR[i]]);
  xl_p51_ad = 0xad; xl_p51_nad = 0; p51_th = 0x7e; p51_tn = 0; p51_tbad = 0; xl_p51_in = 1; xc_p51_n = 0;
}
static const uint32_t *p51_ptr(uint32_t a, uint32_t n)   /* lw_nptr without its counts */
{
  const long i0 = lw_nat_in, o0 = lw_nat_out, p0 = lw_nat_part; const uint32_t *p = lw_nptr(a, n);
  lw_nat_in = i0; lw_nat_out = o0; lw_nat_part = p0; return p;
}
static void p51_page_scan(void)   /* the page list (re/dg_objects.md 4): pages with a CLUT swap (+0x344) this picture */
{
  p51_pgdue = 0;
  if (!lw_mem || lw_size < 0x2000000u) return;
  uint32_t n = *(const uint32_t *)(lw_mem + 0x18e8f0); if (n > 64) return;
  static int shown; long sw = 0;
  for (uint32_t i = 0; i < n; i++) {
    uint32_t pg = *(const uint32_t *)(lw_mem + 0x1e6820 + 4 * i) & 0x1ffffffu;
    if (!shown && i < 4) fprintf(stderr, "p51 page list: count %u, entry %u = %08x\n", n, i, pg);
    if (pg < 0x100000u || pg + 0x360 > lw_size) continue;
    if (*(const uint32_t *)(lw_mem + pg + 0x344)) sw++;
    if (i < 64) { p51_pcode[i] = *(const uint32_t *)(lw_mem + pg + 0x328); p51_ppg[i] = pg; p51_pov[i] = *(const uint32_t *)(lw_mem + pg + 0x344);
      p51_ptx[i] = *(const uint32_t *)(lw_mem + pg + 0x33c); p51_pcl[i] = *(const uint32_t *)(lw_mem + pg + 0x340); }
  }
  p51_pn = n < 64 ? (int)n : 64;
  shown = 1; p51_pgsw += sw; p51_pgn += n; p51_pgpics++;
}
/* the group just drawn (kind 0 ship: g a NatGrp; 1 people: a NatP6) */
static void p51_end(int kind, const void *gp)
{
  xl_p51_in = 0;
  if (p51_pgdue) p51_page_scan();
  uint64_t rec = 0x11, blk = 0x22, str = 0x33, vu = 0x44, hy = 0x55;
  const uint32_t T = xl_p51_top;
  if (kind) {
    const NatP6 *g = gp;
    p51_mixb(&rec, g->mat, sizeof g->mat); p51_mixb(&rec, g->s, sizeof g->s); p51_mixb(&rec, g->n, 8); p51_mixb(&rec, g->hdr, sizeof g->hdr); p51_mix(&rec, g->mscal);
    for (uint32_t k = 0; k <= 0x15; k++) p51_mixb(&blk, xl_vm_peek(T + k), 16);
    for (int k = 0; k < 6; k++) if (g->s[k] && g->n[k] && g->n[k] <= 128) { const uint32_t *d = p51_ptr(g->s[k] & 0xfffffff0u, g->n[k]); if (d) p51_mixb(&str, d, 16u * g->n[k]); else p51_mix(&str, 0xbad); }
    p51_mix(&hy, xl_vm_peek(T + 0x14)[1] & 0x710); p51_mix(&hy, g->mscal); p51_mixb(&hy, xl_vm_peek(T + 0x15), 16);
  } else {
    const NatGrp *g = gp;
    p51_mix(&rec, g->mat); p51_mixb(&rec, g->s, sizeof g->s); p51_mixb(&rec, g->n, 4); p51_mixb(&rec, g->hdr, sizeof g->hdr); p51_mix(&rec, g->mscal);
    for (uint32_t k = 0; k < 4; k++) p51_mixb(&blk, xl_vm_peek(T + k), 16);
    p51_mixb(&blk, xl_vm_peek(T + 0x14), 16); p51_mixb(&blk, xl_vm_peek(T + 0x15), 16);
    for (int k = 0; k < 3; k++) if (g->s[k] && g->n[k] && g->n[k] <= 128) { const uint32_t *d = p51_ptr(g->s[k] & 0xfffffff0u, g->n[k]); if (d) p51_mixb(&str, d, 16u * g->n[k]); else p51_mix(&str, 0xbad); }
    p51_mix(&hy, g->mscal); p51_mixb(&hy, xl_vm_peek(T + 0x15), 16);
  }
  { const uint32_t T_ = T & 1023;   /* gl51: the records the half now holds, then the look-ups' records */
    if (kind) { const NatP6 *g = gp; for (int j = 0; j < 3; j++) if (g->mat[j]) p51_eff[T_][j] = g->mat[j]; }
    else { const NatGrp *g = gp; p51_eff[T_][0] = g->mat; p51_eff[T_][1] = p51_eff[T_][2] = 0; }
    p51_rec_check(kind);
    p51_cook_check(kind, T_); }
  for (uint32_t k = 2; k < 6; k++) p51_mixb(&vu, xl_vm_peek(k), 16);
  uint64_t L[P51_L];
  L[3] = p51_th ^ 0x3333;
  L[2] = p51_gsin; p51_mix(&L[2], xl_p51_ad); p51_mix(&L[2], hy);
  L[1] = L[2]; p51_mix(&L[1], p51_th);
  L[5] = xl_p51_ad ^ 0x5555; p51_mix(&L[5], hy); p51_mix(&L[5], p51_th);
  L[4] = rec; p51_mix(&L[4], blk); p51_mix(&L[4], str); p51_mix(&L[4], vu);
  L[0] = L[4]; p51_mix(&L[0], L[1]);
  L[6] = p51_gsnf; p51_mix(&L[6], xl_p51_ad); p51_mix(&L[6], hy); p51_mix(&L[6], p51_th);
  p51_n[kind]++; p51_tex[kind] += p51_tn; p51_rt[kind] += p51_tbad;
  for (int l = 0; l < P51_L; l++) {
    if (l == 3 && !p51_tn) { p51_hit[kind][l]++; continue; }   /* (no texture: nothing to look up) */
    p51_hit[kind][l] += p51_has(p51_set[kind][l][p51_cur ^ 1], L[l]);
    p51_dist[kind][l] += p51_put(p51_set[kind][l][p51_cur], L[l]);
  }
}
#define P51_ON() (p51_on != 0 && p51_now())
#else
#define P51_ON() 0
#define p51_begin() ((void)0)
#define p51_end(k, g) ((void)0)
#endif
/* the groups of buffer b from *cur whose key is at or below RAM offset a (all of them: a = 0xffffffff), in order, to the translator.
   Returns the quadwords of the packet to step over (x86 shadow: the last group's own packet lies at a), else 0 */
static inline __attribute__((always_inline)) uint32_t lw_nat(XmPic *x, int b, int *cur, uint32_t a)
{
  const NatGrp *g = x->nat_g[b]; int n = x->nat_n[b], i = *cur, i0 = i; uint32_t skip = 0, c0 = 0; const int ns = x->ns_on && x->nat_clk;
  if (i >= n || (g[i].key & (lw_size - 1) & ~15u) > a) return 0;
  lw_nh_chk = x->nh_chk;
  if (x->nat_clk) c0 = ME_CALLP(x->nat_clk)();
  if (ns) { uint32_t c1 = ME_CALLP(x->nat_clk)(); g_ns.cal_t += (uint32_t)(c1 - c0); g_ns.cal_n++; c0 = c1; }   /* gl34: a pair of reads */
  int nr = 0, nrt = 0, f1 = 0; long bad0 = 0;   /* gl36 (xlate.h xl_nr_*): the run's reuse, when its picture has the switch; gl38: F1 (xl_f1_*) */
  if (x->nat_ru[b] & 3) { int e = i + 1; while (e < n && (g[e].key & (lw_size - 1) & ~15u) <= a) e++;
    if ((x->nat_ru[b] & 1) && xl_nr_cap) nr = xl_nr_begin(g + i, e - i, x->nat_i0[b] + i);
    if ((x->nat_ru[b] & 2) && nr != 1) { f1 = xl_f1_begin(g + i, e - i); bad0 = x->nat_bad; } }
  do {
    if (ns && --g_ns.cd <= 0) { g_ns.cd = 24 + (int)((g_ns.n * 5) & 15); g_ns.n++; g_ns.clk = x->nat_clk; g_ns.last = ME_CALLP(x->nat_clk)(); }   /* gl34: this group timed by stage */
    if (nr) xl_nr_group(i - i0);
    xl_f1_j = i - i0;
    const int p51 = P51_ON(); if (p51) p51_begin();   /* gl51 probe (x86) */
    nge_walk_r(b, x->nat_rf[b], x->nat_i0[b], i); int rc = nat_p04_group(&g[i]); nge_walk_end();
    if (p51) p51_end(0, &g[i]);   /* native step 1: the group's reference (ge/nge.h),
                                                     by its index in the whole array: g starts at the pending groups (nat_i0) */
    if (g_ns.clk) { NS_MARK(NS_END); g_ns.clk = 0; }
    if (rc == NATP_CORE) { x->nat_core++; nrt++; } else if (rc == NATP_FED) x->nat_fed++; else x->nat_bad++;
    skip = (g[i].flags & NATG_PKT) && (g[i].key & (lw_size - 1) & ~15u) == a ? 7u + (g[i].flags & NATG_FULL) : 0;
    i++;
  } while (i < n && (g[i].key & (lw_size - 1) & ~15u) <= a);
  if (nr) xl_nr_end(nrt);
  if (f1) xl_f1_end(x->nat_bad == bad0);
  if (x->nat_clk) { uint32_t d = ME_CALLP(x->nat_clk)() - c0; x->nat_t += d;
    if (ns) { g_ns.seen += i - i0; g_ns.ch_nat[g_ns.ch_cur] += d; g_ns.ch_grp[g_ns.ch_cur] += i - i0; } }
  x->nat_runs++; *cur = i;
  return skip;
}
/* native step 2: the people's groups of buffer b from *cur whose key is at or below lim, in order, to the translator (lane 2), each with
   its reference (ge/nge.h nge_walk6r: np6_r[b][i], taken with the groups) */
#define LW_K6(g) ((g).key & (lw_size - 1) & ~15u)
static void lw_nat6(XmPic *x, int b, int *cur, uint32_t lim)
{
  const NatP6 *g = x->np6_g[b]; const int n = x->np6_n[b]; int i = *cur;
  if (i >= n || LW_K6(g[i]) > lim) return;
  const int ns = x->ns_on && x->nat_clk;   /* gl50 (ge/natsplit.h NS_B6W): one np6 group in about NS_P_EVERY timed by stage */
  const int n52 = (xl_m51 & 8) != 0;   /* gl52 N52 (ge/xlate.h xl_n52_group): the run ends with the call (xl_n52_end) */
  do {
    const int ps = ns && --g_ns.p6cd <= 0;
    if (ps) { g_ns.clk = g_ns.pclk = x->nat_clk; g_ns.tbo = NS_B6W; g_ns.last = ME_CALLP(x->nat_clk)(); }
    const int p51 = P51_ON(); if (p51) p51_begin();   /* gl51 probe (x86) */
    nge_walk6r(x->np6_r[b], i); const int rc = n52 ? nat_n52_group(&g[i]) : nat_p06_group(&g[i]); nge_walk6_end();   /* (gl52 N52) */
    if (p51) p51_end(1, &g[i]);
    if (ps) { NS_MARK(NS_END); g_ns.p6n++; g_ns.p6cd = NS_P_EVERY - 3 + (int)((g_ns.p6n * 3) & 7); g_ns.clk = 0; g_ns.tbo = 0; }
    if (ns) g_ns.p6seen++;
    if (rc == NATP_CORE) x->np6_core++; else if (rc == NATP_FED) x->np6_fed++; else x->np6_bad++;
    i++;
  } while (i < n && LW_K6(g[i]) <= lim);
  if (n52) { uint32_t c0 = 0; if (ns) c0 = ME_CALLP(x->nat_clk)();
    xl_n52_end(); if (ns) { g_ns.n52e += (uint32_t)(ME_CALLP(x->nat_clk)() - c0); g_ns.n52en++; } }   /* (gl52: the run's end, timed apart) */
  x->np6_runs++; *cur = i;
}
static void lw_nat_end(XmPic *x, int b, int cur, int pcur, int plan)   /* the walk ends: a planned transfer's groups the tags did not reach, drawn now */
{
  lw_stop = 0xffffffffu;
  if (b >= 0 && plan && cur < x->nat_n[b]) { x->nat_late += x->nat_n[b] - cur; (void)lw_nat(x, b, &cur, 0xffffffffu); }
  if (b >= 0 && plan && pcur < x->np6_n[b]) { x->np6_late += x->np6_n[b] - pcur; lw_nat6(x, b, &pcur, 0xffffffffu); }   /* step 2 */
  x->np6_b = b; x->np6_used = b >= 0 ? pcur : 0;
  x->nat_b = b; x->nat_used = cur;
  x->nat_in += lw_nat_in; x->nat_out += lw_nat_out; x->nat_part += lw_nat_part; lw_nat_in = lw_nat_out = lw_nat_part = 0;
  x->nat_stop += lw_stop_hit; lw_stop_hit = 0;
}
static inline const uint32_t *lw_q(const XlvMem *m, uint32_t a)
{ if (m->view) return xv_q(m->view, a);   /* task #180 */
  return (const uint32_t *)((a & 0x80000000u) ? m->spr + (a & 0x3ff0) : m->mem + (a & (m->mem_size - 1) & ~15u)); }
static void lw_run(XlvMem *m, uint32_t a, uint32_t n, uint32_t chcr)   /* ge/xlive.c run(): VIF1, spans */
{
  while (n) {
    uint32_t spr = a & 0x80000000u, o = spr ? (a & 0x3ff0) : (a & (m->mem_size - 1) & ~15u), k = ((spr ? 0x4000 : m->mem_size) - o) / 16;
    const uint8_t *p;
    if (k > n) k = n;
    if (m->view) { uint32_t lim = 16 * k; p = xv_at(m->view, (spr ? XV_SPR : 0) + o, &lim, XV_SPAN); if (lim < 16 * k) { m->view->part[XV_SPAN]++; k = lim / 16; } }   /* task #180 */
    else p = (const uint8_t *)lw_q(m, a);
    if (m->seen) for (uint32_t i = 0; i < k; i++) ME_CALLP(m->seen)(m->ctx, 1, a + 16 * i, p + 16 * i, 0, chcr);
    m->qw += k;
    xl_vif1_span((const uint32_t *)p, 4 * k, a);
    a += 16 * k; n -= k;
  }
}
static void lw_seen(XmPic *x, uint32_t chcr, uint32_t tadr, uint32_t nx, int nt)   /* a lane's group: its nt tags (CNT, REF) and data */
{
  XlvMem *m = x->m;
  for (int i = 0; i < nt; i++) {
    const uint8_t *t = (const uint8_t *)lw_q(m, tadr); uint64_t tag; uint32_t n, id, addr, data, next;
    memcpy(&tag, t, 8); n = tag & 0xffff; id = (tag >> 28) & 7; addr = (uint32_t)(tag >> 32) & 0xfffffff0u;
    m->tags++; if (m->seen) ME_CALLP(m->seen)(m->ctx, 1, tadr, t, 1, chcr);
    if (id == 1) { data = tadr + 16; next = data + 16 * n; } else if (id == 3) { data = addr; next = tadr + 16; } else { x->lw_bad++; return; }
    if (m->seen) for (uint32_t j = 0; j < n; j++) ME_CALLP(m->seen)(m->ctx, 1, data + 16 * j, (const uint8_t *)lw_q(m, data + 16 * j), 0, chcr);
    m->qw += n; tadr = next;
  }
  if (tadr != nx) x->lw_bad++;
}
/* gl34 (ge/natsplit.h): the walk's time by chain.  lw_ch_to: the clock read, the time and the converter calls since the last read
   to the slot that ends; i: the slot that begins (-1: the transfer's end) */
static void lw_ch_to(XmPic *x, int i)
{
  NatSplit *s = &g_ns; uint32_t t = ME_CALLP(x->nat_clk)(); int c = s->ch_cur;
  s->ch_t[c] += (uint32_t)(t - s->ch_last); s->ch_calls[c] += x->calls - s->ch_c0; s->ch_n[c]++;
  s->ch_last = t; s->ch_c0 = x->calls;
  if (i >= 0) s->ch_cur = i;
}
/* gl50 lever R (XmPic.r50; ge/xlate.h xl_r50_item): at the first item of the stage program met at the walk's tag (when no run is open),
   the run of items from there (STCYCL 1 1 + STROW tags among them, done as they are) is read ahead, at most R50_MAX entries; from its
   end back, an item whose 2q is at or below a later item's of the same TOPS half is marked: its quadwords are all written again before
   the run ends, and nothing in between reads them (the items' call reads VU address 9 only; the converter does not convert entry
   0x202008).  The walk then passes a marked item's three tags with xl_r50_item and walks every other tag as before.  r50_k: bit 0 the
   half, bit 1 marked; r50_q 0 for a STROW tag */
#define R50_MAX 512
static uint32_t r50_a[R50_MAX], r50_d[R50_MAX]; static uint8_t r50_q[R50_MAX], r50_k[R50_MAX]; static int r50_n, r50_i;
static void r50_seen(XlvMem *m, uint32_t a, uint32_t chcr, uint32_t q)   /* (the twin's capture) a passed item's seen calls, in the walk's order */
{
  for (int j = 0; j < 3; j++, a += 16) {
    const uint32_t *t = lw_q(m, a), d = t[1] & 0x7ffffff0u, n = j == 0 ? 1 : j == 1 ? q : 0;
    ME_CALLP(m->seen)(m->ctx, 1, a, (const uint8_t *)t, 1, chcr);
    for (uint32_t i = 0; i < n; i++) ME_CALLP(m->seen)(m->ctx, 1, d + 16 * i, (const uint8_t *)lw_q(m, d + 16 * i), 0, chcr);
  }
}
static void r50_scan(XmPic *x, const XlvMem *m, uint32_t a)
{
  uint32_t T[2]; int n = 0, par = 0, ni = 0, ns = 0, mx[2] = { -1, -1 };
  r50_n = r50_i = 0;
  if (!xl_r50_form(T)) { x->r50_n[5]++; return; }
  while (n < R50_MAX) {
    const uint32_t *ta = lw_q(m, a);
    if (ta[0] == 0x30000001u && ta[2] == 0x05000000u && ta[3] == 0x6c018000u && !(ta[1] & 0x80000000u)) {
      const uint32_t *tb = lw_q(m, a + 16), *tc = lw_q(m, a + 32), q = tb[0] & 0xffff;
      if ((tb[0] & 0xffff0000u) != 0x30000000u || q < 1 || q > 127 || tb[2] != 0x05000001u || tb[3] != (0x6d008001u | q << 17) ||
          (tb[1] & 0x80000000u) || tc[0] != 0x10000000u || tc[2] != 0x10000000u || tc[3] != 0x14000012u || T[par] + 2 * q >= 1024) break;
      r50_a[n] = a; r50_d[n] = tb[1] & 0x7ffffff0u; r50_q[n] = (uint8_t)q; r50_k[n] = (uint8_t)par; par ^= 1; n++; ni++; a += 48; continue;
    }
    if (ta[0] == 0x10000001u && ta[2] == 0x01000101u && ta[3] == 0x30000000u) { r50_a[n] = a; r50_q[n] = 0; r50_k[n] = 0; n++; ns++; a += 32; continue; }
    break;
  }
  int nk = 0;
  for (int i = n - 1; i >= 0; i--) {
    if (!r50_q[i]) continue;
    const int h = r50_k[i] & 1, w = 2 * (int)r50_q[i];
    if (w <= mx[h]) { r50_k[i] |= 2; nk++; } else mx[h] = w;
  }
  x->r50_n[0]++; x->r50_n[1] += ni; x->r50_n[3] += ns;
  if (!nk) x->r50_n[4]++;
  r50_n = n;   /* (with no item marked too: its entries are passed one by one, so the run is not read again from each of them) */
}
static void lw_walk(XmPic *x, uint32_t chcr, uint32_t madr, uint32_t qwc, uint32_t tadr, int lanes, uint32_t opt)   /* ge/xlive.c walk(), VIF1 */
{
  XlvMem *m = x->m; uint32_t asp[2], nasp = 0, guard = 0;
  int nb = x->nat_b >= 0 ? x->nat_b : x->np6_b, ncur = 0, pcur = 0, nplan = nb >= 0;   /* native step 1; step 2: the people's (pcur) */
  const int non = (x->nat_n[0] | x->nat_n[1] | x->np6_n[0] | x->np6_n[1]) != 0 && (chcr & 0x40);
  m->transfers++; x->lw_tr++; lw_mem = m->mem; lw_spr = m->spr; lw_size = m->mem_size; lw_view = m->view;
  r50_n = r50_i = 0;   /* gl50 lever R: a run never spans walks */
  if (((chcr >> 2) & 3) == 0) { lw_run(m, madr & ~0x80000000u, qwc, chcr); if (non) lw_nat_end(x, nb, 0, 0, nplan); return; }   /* normal mode: RAM only */
  if (qwc) {
    uint32_t id = (chcr >> 28) & 7;
    lw_run(m, madr, qwc, chcr);
    if (id == 0 || id == 7 || ((chcr & 0x80) && (chcr >> 31))) { if (non) lw_nat_end(x, nb, 0, 0, nplan); return; }
  }
  for (;;) {
    const uint32_t *t = lw_q(m, tadr); uint64_t tag; uint32_t n, id, addr, data, next; int end = 0;
    ME_BEAT();
    if (non && !nasp && !(tadr & 0x80000000u)) {   /* native step 1: a top-level tag in packet memory: the groups at or below it first */
      uint32_t a = tadr & (lw_size - 1) & ~15u;
      if (a >= NAT_PKT0 && a < NAT_PKT1) {
        int b = NAT_BUF(a);
        if (nb < 0 && (x->nat_n[b] > 0 || x->np6_n[b] > 0)) nb = b;   /* (a walk with no plan: bound as xc_walk binds it) */
        if (b == nb) {   /* step 2: the people at or below both the tag and the next ship group first, then the ship's, then the
                            people interleaved (boot/nat_x86.c's order) */
          const uint32_t ks = ncur < x->nat_n[b] ? x->nat_g[b][ncur].key & (lw_size - 1) & ~15u : 0xffffffffu;
          lw_nat6(x, b, &pcur, a < ks ? a : ks);
          uint32_t sk = lw_nat(x, b, &ncur, a);
          lw_nat6(x, b, &pcur, a);
          lw_stop = ncur < x->nat_n[b] ? x->nat_g[b][ncur].key & (lw_size - 1) & ~15u : 0xffffffffu;
          if (pcur < x->np6_n[b] && LW_K6(x->np6_g[b][pcur]) < lw_stop) lw_stop = LW_K6(x->np6_g[b][pcur]);
          if (sk) { tadr += 16 * sk; guard += sk; continue; } } } }
    if (x->r50 && !non && (chcr & 0x40)) {   /* gl50 lever R (r50_scan) */
      if (r50_i >= r50_n && t[0] == 0x30000001u && t[2] == 0x05000000u && t[3] == 0x6c018000u) r50_scan(x, m, tadr);
      if (r50_i < r50_n && tadr == r50_a[r50_i]) {
        const int k = r50_i++;
        if (r50_k[k] & 2) {   /* the item's three tags as lw_seen / lw_run would count them; its data not read */
          const uint32_t q = r50_q[k];
          if (m->seen) r50_seen(m, tadr, chcr, q);
          xl_r50_item(q, r50_d[k]); m->tags += 3; m->qw += 1u + q; x->r50_n[2]++;
          tadr += 48; guard += 3; continue; } } }
    if ((chcr & 0x40) && (t[2] & 0xffffff00u) == 0x01000100u) {   /* vif1_chain_fast's lane block */
      uint32_t nx, cl = t[2] & 0xff; int nt = 0, ln = 0; LwLoc s; memset(&s, 0, sizeof s);
      if (cl == 1) {
        int l = lanes;
        if (opt & OPT_LANE_MATCH) {
          uint32_t room = (tadr & 0x80000000u) ? 0x4000u - (tadr & 0x3ff0) : lw_size - (tadr & (lw_size - 1) & ~15u), u;
          if (room < 112u) l = 0;
          else { u = t[t[3] == 0x6c188000u ? 10 : 6]; l &= u == 0x01000103u ? 1 : u == 0x01000101u ? 2 : 0; } }
        if (l & 1) { nt = lw_p04(t, tadr, &s, &nx); ln = 1; }
        if (!nt && (l & 2)) {
          const int ps = x->ns_on && x->nat_clk && --g_ns.pcd <= 0;   /* gl38 (ge/natsplit.h): this P06 group timed by stage */
          if (ps) { g_ns.clk = g_ns.pclk = x->nat_clk; g_ns.tbo = NS_PN; g_ns.last = ME_CALLP(x->nat_clk)(); }
          nt = lw_p06(t, tadr, &s, &nx); ln = 2;
          if (ps) { if (nt) { NS_MARK(NS_END); g_ns.pn++; g_ns.pcd = NS_P_EVERY - 3 + (int)((g_ns.pn * 3) & 7); } else g_ns.pcd = 1;
            g_ns.clk = 0; g_ns.tbo = 0; }
          if (nt && x->ns_on && x->nat_clk) g_ns.pseen++; } }
      else if (cl == 7) { if (lanes & 8) { nt = lw_p07(t, tadr, &s, &nx); ln = 4; } }
      else if ((cl == 3 || cl == 6 || cl == 12) && (lanes & 4) && (t[3] & 0xff00ffffu) == 0x6c008100u) { nt = lw_fx(t, tadr, &s, &nx); ln = 3; }
      if (nt) { x->lw_grp[ln]++; x->lw_tags[ln] += nt; lw_seen(x, chcr, tadr, nx, nt); tadr = nx; guard += (uint32_t)nt; continue; } }
    memcpy(&tag, t, 8); n = tag & 0xffff; id = (tag >> 28) & 7; addr = (uint32_t)(tag >> 32) & 0x7ffffff0u; addr |= (uint32_t)(tag >> 32) & 0x80000000u;
    m->tags++;
    if (m->seen) ME_CALLP(m->seen)(m->ctx, 1, tadr, (const uint8_t *)t, 1, chcr);
    if (chcr & 0x40) xl_vif1_span(t + 2, 2, tadr + 8);   /* TTE */
    switch (id) {   /* (no jump table: -fno-jump-tables) */
    case 0: data = addr; next = 0; end = 1; break;                    /* refe */
    case 1: data = tadr + 16; next = data + 16 * n; break;              /* cnt */
    case 2: data = tadr + 16; next = addr; break;                       /* next */
    case 3: case 4: data = addr; next = tadr + 16; break;               /* ref, refs */
    case 5: data = tadr + 16; if (nasp < 2) asp[nasp++] = data + 16 * n; next = addr; break;   /* call */
    case 6: data = tadr + 16; if (nasp) next = asp[--nasp]; else { next = 0; end = 1; } break;   /* ret */
    default: data = tadr + 16; next = 0; end = 1; break;                /* end */
    }
    lw_run(m, data, n, chcr);
    if (end || ((chcr & 0x80) && (tag >> 31) & 1)) break;
    tadr = next;
    if (++guard > 1000000) { m->guard_stops++; break; }
  }
  if (non) lw_nat_end(x, nb, ncur, pcur, nplan);
}
/* one transfer of a record: the late walk for one the runtime's walk would have fed to the translator (lanes: the lanes it would have
   run), as xlv_dma does it otherwise (its xl_flush included) */
void xm_walk(XmPic *p, int ch, uint32_t chcr, uint32_t madr, uint32_t qwc, uint32_t tadr, int lanes, uint32_t opt)
{
  const int ns = p->ns_on && p->nat_clk;   /* gl34: the walk's time by chain (ge/natsplit.h) */
  if (ns) { NatSplit *s = &g_ns; s->ch_last = ME_CALLP(p->nat_clk)(); s->ch_c0 = p->calls; s->ch_cur = ch == 1 && (unsigned)p->ch_i < NS_CH ? p->ch_i : NS_CH_OTHER; }
  if (p->lw_on && ch == 1 && lanes && p->m->fast) { lw_walk(p, chcr, madr, qwc, tadr, lanes, opt); if (ns) lw_ch_to(p, NS_CH_FLUSH); xl_flush(); }
  else xlv_dma(p->m, ch, chcr, madr, qwc, tadr);
  if (ns) lw_ch_to(p, -1);
}

/* ---- task #180 (step 4b): a transfer's copy (xlme.h xm_copy) ---- */
static int xc_merge(XmCopy *c, XcR *r, int n)   /* r sorted by k0 and joined where ranges meet or overlap; c->tmp: n entries of scratch */
{
  int w, i, m, ok = 1; XcR *s = r, *d = c->tmp; const int pp = c->xp & XP_PP;
  for (i = 1; i < n && ok; i++) ok = r[i - 1].k0 <= r[i].k0;
  for (w = 1; !ok && w < n; w *= 2) {   /* bottom-up merge sort */
    for (i = 0; i < n; i += 2 * w) {
      int a = i, am = i + w < n ? i + w : n, b = am, bm = i + 2 * w < n ? i + 2 * w : n, o = i;
      while (a < am && b < bm) d[o++] = s[b].k0 < s[a].k0 ? s[b++] : s[a++];
      while (a < am) d[o++] = s[a++];
      while (b < bm) d[o++] = s[b++];
    }
    c->xp_moves += n;
    if (pp) { XcR *x = s; s = d; d = x; }   /* gl40 XP_PP: the next pass reads what this one wrote */
    else { memcpy(r, d, (size_t)n * sizeof *r); c->xp_cpy += n; }   /* gl39's: the pass's result copied back */
  }
  for (i = 0, m = 0; i < n; i++)   /* (XP_PP: the join reads the pass's last result, s, wherever it lies, and writes r) */
    if (m && s[i].k0 <= r[m - 1].k1) { if (s[i].k1 > r[m - 1].k1) r[m - 1].k1 = s[i].k1; }
    else r[m++] = s[i];
  return m;
}
static void xc_add(XmCopy *c, int b, uint32_t k0, uint32_t k1)
{
  XcR *r = b ? c->rb : c->ra; int *n = b ? &c->nb : &c->na, cap = b ? c->cap : XC_CAPS(c);   /* (step 4d-3: ra's room) */
  c->xp_adds++;   /* gl40 probe */
  if (*n && k0 <= r[*n - 1].k1 && k1 >= r[*n - 1].k0) {   /* meets the last: joined (the walk goes on mostly in order) */
    if (k0 < r[*n - 1].k0) r[*n - 1].k0 = k0;
    if (k1 > r[*n - 1].k1) r[*n - 1].k1 = k1;
    return; }
  if (c->xp & XP_LOOK)   /* gl40 XP_LOOK: the XP_K - 1 entries before the last, newest first; the first one it meets is widened (the union kept) */
    for (int j = *n - 2, e = *n - XP_K; j >= 0 && j >= e; j--)
      if (k0 <= r[j].k1 && k1 >= r[j].k0) { if (k0 < r[j].k0) r[j].k0 = k0; if (k1 > r[j].k1) r[j].k1 = k1; return; }
  if (*n == cap) { *n = xc_merge(c, r, *n); if (*n == cap) { c->over = 1; return; } }
  r[*n].k0 = k0; r[*n].k1 = k1; (*n)++;
}
static void xc_run(XmCopy *c, int b, uint32_t a, uint32_t n)   /* n quadwords from guest address a, in ge/xlive.c run()'s pieces */
{
  while (n) {
    uint32_t spr = a & 0x80000000u, o = spr ? (a & 0x3ff0) : (a & (c->mem_size - 1) & ~15u), k = ((spr ? 0x4000 : c->mem_size) - o) / 16;
    if (k > n) k = n;
    xc_add(c, b && !spr, (spr ? XV_SPR : 0) + o, (spr ? XV_SPR : 0) + o + 16 * k);   /* (no image marks in the scratchpad) */
    a += 16 * k; n -= k;
  }
}
static void xc_tag(XmCopy *c, uint32_t a)   /* a tag and the margin after it, to the end of RAM or the scratchpad (where the lanes stop) */
{
  uint32_t spr = a & 0x80000000u, o = spr ? (a & 0x3ff0) : (a & (c->mem_size - 1) & ~15u), e = spr ? 0x4000 : c->mem_size, k1 = o + 16 + (c->rd_only ? 0 : XC_MARGIN);
  if (k1 > e) k1 = e;
  xc_add(c, 0, (spr ? XV_SPR : 0) + o, (spr ? XV_SPR : 0) + k1);
}
/* native step 1: a group the walk will draw from its record: its data kept, as the REF tags of its packet would have kept it (the
   front end's caps and ranges, ge/natp04.h: a group it drops adds nothing) */
static void xc_nat(XmCopy *c, const NatGrp *g)
{
  if (g->n[0] > 128u || g->n[1] > 128u || g->n[2] > 64u) return;
  if (g->flags & NATG_FULL) { xc_run(c, 1, g->blk & 0xfffffff0u, 24); c->nat_qw += 24; }
  xc_run(c, 1, g->mat & 0xfffffff0u, 8); c->nat_qw += 8;
  if (g->flags & NATG_INPL) return;   /* gl33: a static group's three streams stay in RAM (ge/natsnap.h NATG_INPL): the walk reads them
                                         there (lw_nptr's "outside the copy" path) */
  for (int k = 0; k < 3; k++) if (g->s[k] && g->n[k]) { xc_run(c, 1, g->s[k] & 0xfffffff0u, g->n[k]); c->nat_qw += g->n[k]; }
}
/* native step 2: a people group the walk will draw from its record: its data kept as its packet's REF tags would have kept it (the
   constant block, the materials sent, the six streams; nat_p06_group's caps: a group it drops adds nothing) */
static void xc_nat6(XmCopy *c, const NatP6 *g)
{
  for (int j = 0; j < 6; j++) if (g->n[j] > 128u) return;
  if (g->n[2] > 64u || g->n[3] > 64u || g->n[4] > 64u) return;
  if (g->flags & NP6G_FULL) { xc_run(c, 1, g->blk & 0xfffffff0u, 24); c->nat_qw += 24; }
  for (int j = 0; j < 3; j++) if (g->mat[j]) { xc_run(c, 1, g->mat[j] & 0xfffffff0u, 8); c->nat_qw += 8; }
  for (int k = 0; k < 6; k++) if (g->s[k] && g->n[k]) { xc_run(c, 1, g->s[k] & 0xfffffff0u, g->n[k]); c->nat_qw += g->n[k]; }
}
static int xc_walk(XmCopy *c, uint32_t chcr, uint32_t madr, uint32_t qwc, uint32_t tadr)   /* ge/xlive.c walk()'s chain rules */
{
  uint32_t asp[2], nasp = 0, guard = 0; int non = (c->nat_n[0] | c->nat_n[1] | c->np6_n[0] | c->np6_n[1]) != 0 && (chcr & 0x40);
  c->nat_b = -1; c->nat_cur = 0; c->np6_b = -1; c->np6_cur = 0;   /* (step 2: the people bound with the ship's buffer) */
  if (((chcr >> 2) & 3) == 0) { xc_run(c, 1, madr & ~0x80000000u, qwc); return 0; }   /* normal mode: RAM only */
  if (qwc) {
    uint32_t id = (chcr >> 28) & 7;
    xc_run(c, id == 0 || id == 3 || id == 4, madr, qwc);
    if (id == 0 || id == 7 || ((chcr & 0x80) && (chcr >> 31))) return 0;
  }
  for (;;) {
    const uint8_t *t = (tadr & 0x80000000u) ? c->spr + (tadr & 0x3ff0) : c->mem + (tadr & (c->mem_size - 1) & ~15u);
    uint64_t tag; uint32_t n, id, addr, data, next; int end = 0;
    memcpy(&tag, t, 8); n = tag & 0xffff; id = (tag >> 28) & 7; addr = (uint32_t)(tag >> 32) & 0x7ffffff0u; addr |= (uint32_t)(tag >> 32) & 0x80000000u;
    if (non && !nasp && !(tadr & 0x80000000u)) {   /* native step 1: the walk's rule (lw_walk) */
      uint32_t a = tadr & (c->mem_size - 1) & ~15u;
      if (a >= NAT_PKT0 && a < NAT_PKT1) {
        int b = NAT_BUF(a);
        if (c->nat_b < 0 && (c->nat_n[b] > 0 || c->np6_n[b] > 0)) c->nat_b = c->np6_b = b;
        if (b == c->nat_b) { const NatGrp *g = c->nat_g[b]; const NatP6 *q = c->np6_g[b];
          while (c->nat_cur < c->nat_n[b] && (g[c->nat_cur].key & (c->mem_size - 1) & ~15u) <= a) { xc_nat(c, &g[c->nat_cur]); c->nat_cur++; c->nat_grp++; }
          while (c->np6_cur < c->np6_n[b] && (q[c->np6_cur].key & (c->mem_size - 1) & ~15u) <= a) { xc_nat6(c, &q[c->np6_cur]); c->np6_cur++; c->np6_grp++; } } } }
    xc_tag(c, tadr);
    switch (id) {   /* (no jump table: -fno-jump-tables) */
    case 0: data = addr; next = 0; end = 1; break;
    case 1: data = tadr + 16; next = data + 16 * n; break;
    case 2: data = tadr + 16; next = addr; break;
    case 3: case 4: data = addr; next = tadr + 16; break;
    case 5: data = tadr + 16; if (nasp < 2) asp[nasp++] = data + 16 * n; next = addr; break;
    case 6: data = tadr + 16; if (nasp) next = asp[--nasp]; else { next = 0; end = 1; } break;
    default: data = tadr + 16; next = 0; end = 1; break;
    }
    xc_run(c, id == 0 || id == 3 || id == 4, data, n);
    if (end || ((chcr & 0x80) && (tag >> 31) & 1)) break;
    tadr = next;
    if (++guard > 1000000) return 4;
  }
  return 0;
}
static const uint32_t xc_keep[2][2] = { { 0x12c0000u, 0x1430000u }, { 0x1ed0000u, 0x1ee0000u } };   /* the texture sources the game rewrites */
/* gl40: xm_plan in two parts.  xc_ranges: the walk, the sorts and joins, the marks taken out, ra and rb joined into rb[0 .. *m): 0, or
   1 / 4 (as xm_plan's).  The probe's clock (c->clk) read at its start, after the walk and after the sorts of ra and rb. */
#define XC_CLK(c) ((c)->clk ? ME_CALLP((c)->clk)() : 0u)
static int xc_ranges(XmCopy *c, uint32_t chcr, uint32_t madr, uint32_t qwc, uint32_t tadr, int *mo, uint32_t *t2)
{
  int r, na, nb, nk = 0, i, j, m; uint32_t t0 = XC_CLK(c), t1;
  c->na = c->nb = 0; c->over = 0; c->xp_plans++;
  r = xc_walk(c, chcr, madr, qwc, tadr); t1 = XC_CLK(c); c->xp_tw += t1 - t0;
  if (r || (c->over && (r = 1))) { c->fails[r]++; *t2 = t1; return r; }
  if (c->na > c->na_max) c->na_max = c->na;
  if (c->nb > c->nb_max) c->nb_max = c->nb;
  if (c->nmk > c->nmk_max) c->nmk_max = c->nmk;
  c->xp_ra += c->na; c->xp_rb += c->nb; c->xp_mk += c->mk_full ? 0 : c->nmk;
  na = xc_merge(c, c->ra, c->na); nb = xc_merge(c, c->rb, c->nb);
  *t2 = XC_CLK(c); c->xp_ts += *t2 - t1;
  if (!c->mk_full && c->nmk) {   /* the marks outside the two ranges (tmp), then back in mk */
    int n0 = xc_merge(c, c->mk, c->nmk);
    for (i = 0; i < n0; i++) {
      uint32_t s = c->mk[i].k0, e = c->mk[i].k1;
      for (j = 0; j < 2 && s < e; j++) {
        if (xc_keep[j][1] <= s || xc_keep[j][0] >= e) continue;
        if (xc_keep[j][0] > s) { if (nk == XC_CAPS(c)) break; c->tmp[nk].k0 = s; c->tmp[nk].k1 = xc_keep[j][0]; nk++; }   /* (4d-3: mk's room) */
        s = xc_keep[j][1];
      }
      if (s < e && nk < XC_CAPS(c)) { c->tmp[nk].k0 = s; c->tmp[nk].k1 = e; nk++; }
    }
    memcpy(c->mk, c->tmp, (size_t)nk * sizeof *c->mk);
  }
  for (i = 0, j = 0, m = 0; i < nb; i++) {   /* rb less the marks, into tmp */
    uint32_t s = c->rb[i].k0, e = c->rb[i].k1; int jj;
    while (j < nk && c->mk[j].k1 <= s) j++;
    for (jj = j; s < e; ) {
      if (jj < nk && c->mk[jj].k0 < e) {
        if (c->mk[jj].k0 > s) { if (m == c->cap) { c->fails[1]++; return 1; } c->tmp[m].k0 = s; c->tmp[m].k1 = c->mk[jj].k0; m++; }
        c->marked += (c->mk[jj].k1 < e ? c->mk[jj].k1 : e) - (c->mk[jj].k0 > s ? c->mk[jj].k0 : s);
        if (c->mk[jj].k1 > s) s = c->mk[jj].k1;
        jj++; c->rb_cut++;
      } else { if (m == c->cap) { c->fails[1]++; return 1; } c->tmp[m].k0 = s; c->tmp[m].k1 = e; m++; s = e; }
    }
  }
  nb = m;
  for (i = 0, j = 0, m = 0; i < na || j < nb; ) {   /* ra and tmp joined, into rb */
    XcR x = j >= nb || (i < na && c->ra[i].k0 <= c->tmp[j].k0) ? c->ra[i++] : c->tmp[j++];
    if (m && x.k0 <= c->rb[m - 1].k1) { if (x.k1 > c->rb[m - 1].k1) c->rb[m - 1].k1 = x.k1; }
    else { if (m == c->cap) { c->fails[1]++; return 1; } c->rb[m++] = x; }
  }
  *mo = m;
  return 0;
}
static int xc_plan(XmCopy *c, uint32_t chcr, uint32_t madr, uint32_t qwc, uint32_t tadr, int *x0, int *nx)   /* gl39's xm_plan */
{
  int r, i, m = 0; uint32_t tot = 0, t2 = 0;
  r = xc_ranges(c, chcr, madr, qwc, tadr, &m, &t2);
  if (r) { if (c->clk) c->xp_tr += XC_CLK(c) - t2; return r; }
  for (i = 0; i < m; i++) tot += c->rb[i].k1 - c->rb[i].k0;
  if (c->next + m > c->ext_cap) { c->fails[2]++; r = 2; }
  else if (c->used + tot > c->arena_n) { c->fails[3]++; r = 3; }
  else {
    *x0 = c->next; *nx = m;
    for (i = 0; i < m; i++) {
      XvExt *x = &c->ext[c->next++]; uint32_t k0 = c->rb[i].k0, n = c->rb[i].k1 - k0;
      x->a0 = k0; x->a1 = c->rb[i].k1; x->off = c->used; c->used += n;
    }
    c->copies++; c->exts += m; c->bytes += tot; if (m > c->nx_max) c->nx_max = m;
  }
  if (c->clk) c->xp_tr += XC_CLK(c) - t2;
  return r;
}
/* gl40 XP_CHK: the plan as asked (c->xp's other bits; its result kept), then gl39's ranges made again from the same transfer (xp 0) and
   compared: the same result, and on 0 the same ranges as the plan's extents, in order.  The second walk's counts and outputs are put back
   (the native groups taken, nat_b and nat_cur, are the first plan's).  The image marks (mk, the host's) are joined in place by the first
   plan, as gl39's own plans again after a full half or arena (psp/xl_psp.c mq_chk_end): the second plan's marks are the same set.  A
   plan that failed for the extents' or the arena's room (2, 3) is compared by the second walk's result only (xp_room); the host plans it
   again once there is room, and that plan is compared in full. */
int xm_plan(XmCopy *c, uint32_t chcr, uint32_t madr, uint32_t qwc, uint32_t tadr, int *x0, int *nx)   /* step 4b-2: xm_copy's first part */
{
  const int xp = c->xp; int r, r0, m0 = 0, i, bad; uint32_t t2;
  if (!(xp & XP_CHK)) return xc_plan(c, chcr, madr, qwc, tadr, x0, nx);
  r = xc_plan(c, chcr, madr, qwc, tadr, x0, nx);
  {
    const int na = c->na, nb = c->nb, over = c->over, nab = c->nat_b, nac = c->nat_cur, nam = c->na_max, nbm = c->nb_max, nkm = c->nmk_max;
    const int pb = c->np6_b, pc = c->np6_cur; const long pg = c->np6_grp;   /* step 2 */
    const long ng = c->nat_grp, rc = c->rb_cut, pl = c->xp_plans, ad = c->xp_adds, mv = c->xp_moves, cp = c->xp_cpy, ra = c->xp_ra, rb = c->xp_rb, mk = c->xp_mk;
    const uint64_t nq = c->nat_qw, mr = c->marked, tw = c->xp_tw, ts = c->xp_ts; long fl[5];
    uint32_t (*const ck)(void) = c->clk;
    for (i = 0; i < 5; i++) fl[i] = c->fails[i];
    c->xp = 0; c->clk = 0;
    r0 = xc_ranges(c, chcr, madr, qwc, tadr, &m0, &t2);
    c->xp = xp; c->clk = ck;
    if (r == 2 || r == 3) { bad = r0 != 0; c->xp_room++; }
    else if (r) bad = r0 != r;
    else { bad = r0 != 0 || m0 != *nx;
      for (i = 0; !bad && i < m0; i++) bad = c->rb[i].k0 != c->ext[*x0 + i].a0 || c->rb[i].k1 != c->ext[*x0 + i].a1; }
    c->xp_chk++;
    if (bad && !c->xp_dif++) { c->xp_dif_w[0] = (uint32_t)r | (uint32_t)r0 << 8; c->xp_dif_w[1] = (uint32_t)(r ? 0 : *nx); c->xp_dif_w[2] = (uint32_t)m0; c->xp_dif_vb = -1; }
    c->na = na; c->nb = nb; c->over = over; c->nat_b = nab; c->nat_cur = nac; c->na_max = nam; c->nb_max = nbm; c->nmk_max = nkm;
    c->np6_b = pb; c->np6_cur = pc; c->np6_grp = pg;
    c->nat_grp = ng; c->rb_cut = rc; c->nat_qw = nq; c->marked = mr; c->xp_plans = pl; c->xp_adds = ad; c->xp_moves = mv; c->xp_cpy = cp;
    c->xp_ra = ra; c->xp_rb = rb; c->xp_mk = mk; c->xp_tw = tw; c->xp_ts = ts;
    for (i = 0; i < 5; i++) c->fails[i] = fl[i];
  }
  return r;
}
int xm_nat_room(XmCopy *c, uint32_t n, uint32_t *off)   /* native step 1 (xlme.h) */
{
  n = (n + 15u) & ~15u;
  if (c->used + n > c->arena_n) return 3;
  *off = c->used; c->used += n;
  return 0;
}
void xm_lay(XmCopy *c, int x0, int nx, int t, const XmLogE *log, int nlog)   /* step 4c: xm_fill's log part (an early copy's, at the FILL) */
{
  const XvExt *x = c->ext + x0; int i;
  for (i = nlog - 1; i >= 0 && log[i].t >= t; i--) {   /* the entries made since the transfer started, the newest first */
    uint32_t a = log[i].l << 6, e = a + 64; int lo = 0, hi = nx, k, in = 0;
    while (lo < hi) { int md = (lo + hi) >> 1; if (x[md].a1 <= a) lo = md + 1; else hi = md; }   /* the first extent that ends after a */
    for (k = lo; k < nx && x[k].a0 < e; k++) {   /* (RAM keys: the scratchpad's extents, keyed from XV_SPR, are never met) */
      uint32_t s = x[k].a0 > a ? x[k].a0 : a, f = x[k].a1 < e ? x[k].a1 : e;
      memcpy(c->arena + x[k].off + (s - x[k].a0), log[i].old + (s - a), f - s); c->laid_b += f - s; in = 1; }
    c->laid++; c->laid_lines += in;
  }
}
void xm_fill(XmCopy *c, int x0, int nx, int t, const XmLogE *log, int nlog)   /* step 4b-2: xm_copy's second part, at the deadline */
{
  const XvExt *x = c->ext + x0; int i;
  for (i = 0; i < nx; i++)
    memcpy(c->arena + x[i].off, x[i].a0 >= XV_SPR ? c->spr + (x[i].a0 - XV_SPR) : c->mem + x[i].a0, x[i].a1 - x[i].a0);
  c->fills++;
  xm_lay(c, x0, nx, t, log, nlog);
}
int xm_copy(XmCopy *c, uint32_t chcr, uint32_t madr, uint32_t qwc, uint32_t tadr, int *x0, int *nx)
{
  int r = xm_plan(c, chcr, madr, qwc, tadr, x0, nx);
  if (!r) xm_fill(c, *x0, *nx, 0, 0, 0);
  return r;
}

/* ---- the switches a record carries ---- */
void xm_init(XmPic *p)
{
  static const int start[XS_N] = { 1, 1, 1, 1, 0, 0, 1, 1, 1, 1, 1, 1, 1 };   /* xlate.c, gsup2.c and texcache.c start them so (xl_psp.c's) */
  for (int i = 0; i < XS_N; i++) p->sw[i] = start[i];
  p->now = 0; p->calls = p->prims = p->lists = p->list_fail = 0; p->dig_frame = 0;
  p->lw_tr = p->lw_bad = 0; for (int i = 0; i < 5; i++) p->lw_tags[i] = p->lw_grp[i] = 0;
}
void xm_objects(XmPic *p, GuMap *map, TkCache *tk)
{
  p->map = map; p->tk = tk;
  p->sw[XS_GUMEMO] = p->sw[XS_GUCLUT] = p->sw[XS_LDID] = -1;
  p->sw[XS_TKBLK] = p->sw[XS_TKFLAGS] = p->sw[XS_UMEMO] = p->sw[XS_UFRONT] = -1;
}
void xm_switch(XmPic *p, uint32_t opt, uint32_t opt2)
{
  int *s = p->sw, v;
  p->r50 = (opt2 & OPT2_R50) != 0;   /* gl50 lever R (lw_walk) */
  if (p->follow & XM_F_REST) {
    if ((v = (opt & OPT_XL_VMUD) != 0) != s[XS_VMUD]) { xl_vm_mode(v); s[XS_VMUD] = v; }
    if ((v = (opt & OPT_XL_V48) != 0) != s[XS_V48]) { xl_ud_v48(v); s[XS_V48] = v; } }
  if (p->follow & XM_F_LANES) {
    if ((v = (opt & OPT_XL_EAGER) != 0) != s[XS_EAGER]) { xl_ud_eager(v); s[XS_EAGER] = v; }
    if ((v = (opt & OPT_XL_MARK) != 0) != s[XS_MARK]) { xl_ud_mark(v); s[XS_MARK] = v; }
    v = p->lanes & (((opt & OPT_XL_LANE) ? 1 : 0) | ((opt & OPT_XL_LANE2) ? 2 : 0) | ((opt & OPT_XL_LANE3) ? 4 : 0) | ((opt & OPT_XL_LANE4) ? 8 : 0));
    if (v != s[XS_LANE]) { xl_lane(v != 0); s[XS_LANE] = v; } }
  if (p->follow & XM_F_REST) {
#ifdef SB_NEED
    if ((v = (opt & OPT_XL_NEED) != 0) != s[XS_NEED]) { xl_need(v); gl_need = v; s[XS_NEED] = v; }
#endif
    if (p->map && (v = (opt & OPT_GU_MEMO) != 0) != s[XS_GUMEMO]) { gu_area_memo(p->map, v); s[XS_GUMEMO] = v; }
    if (p->map && (v = (opt & OPT_GU_CLUT) != 0) != s[XS_GUCLUT]) { gu_clut_memo(p->map, v); s[XS_GUCLUT] = v; } }
  if (p->follow & XM_F_STEP0) {
    if (p->map && (v = (opt2 & OPT2_GU_LDID) ? 1 + p->chk_li : 0) != s[XS_LDID]) { gu_ld_ident(p->map, v); s[XS_LDID] = v; } }
  if (p->follow & XM_F_REST) {
    if (p->tk && (v = (opt & OPT_TK_BLK) != 0) != s[XS_TKBLK]) { tk_blk(p->tk, v); s[XS_TKBLK] = v; }
    if (p->tk && (v = (opt & OPT_TK_FLAGS) != 0) != s[XS_TKFLAGS]) { tk_flags(p->tk, v); s[XS_TKFLAGS] = v; } }
  if (p->follow & XM_F_STEP0) {
    if (p->tk && (v = (opt2 & OPT2_TX_UMEMO) ? 1 + p->chk_um : 0) != s[XS_UMEMO]) { tk_umemo(p->tk, v); s[XS_UMEMO] = v; }
    if (p->tk && (v = (opt2 & OPT2_TX_FRONT) ? 1 + p->chk_uf : 0) != s[XS_UFRONT]) { tk_ufront(p->tk, v); s[XS_UFRONT] = v; } }
}

/* ---- the translator's callbacks ---- */
/* gl26: the walk's split (xlme.h xm_tsplit).  ts_d: a callback inside a timed one is not timed again (none is expected) */
static uint32_t (*ts_clk)(void) H39; static uint64_t *ts_t H39; static long *ts_n H39; static int ts_d H39;
void xm_tsplit(uint32_t (*clk)(void), uint64_t *t, long *n) { ts_clk = clk; ts_t = t; ts_n = n; ts_d = 0; }
static inline int ts_on(uint32_t *c0) { if (!ts_clk || ts_d++) return 0; *c0 = ME_CALLP(ts_clk)(); return 1; }   /* 0: not timed (gl26b: the
                                                                                   start exact, no mark in the clock's value) */
static inline void ts_off(int on, uint32_t c0, int b) { if (on) { ts_t[b] += ME_CALLP(ts_clk)() - c0; ts_n[b]++; ts_d = 0; } else if (ts_d) ts_d--; }
static inline long ts_hf(const GlFrame *f) { return f->hflush[1] + f->hflush[2] + f->hflush_log; }   /* gl26b: gl_call's flushes */
void xm_call(XmPic *p, const XlCall *c) { p->calls++; if (p->now) { uint32_t c0 = 0; int on = ts_on(&c0); long h0 = on ? ts_hf(p->glf) : 0;
    gl_call(p->glf, c); ts_off(on, c0, on && ts_hf(p->glf) != h0 ? XM_TS_CFL : c->lane >= 1 && c->lane <= 4 ? c->lane : XM_TS_L0); } }
void xm_pass(XmPic *p, const XlCall *c, int pass) { if (p->now) { uint32_t c0 = 0; int on = ts_on(&c0); gl_pass(p->glf, c, pass); ts_off(on, c0, XM_TS_PASS); } }
void xm_flush(XmPic *p) { GlFrame *f = p->glf; if (f->nheld) { uint32_t c0 = 0; int on = ts_on(&c0); f->hflush[0]++; gl_flush(f); ts_off(on, c0, XM_TS_FLUSH); } }   /* sb4: a transfer's end */
void xm_prim(XmPic *p, const GfGs *g, const GfDraw *d, const GfVtx *const *v, int n) { p->prims++; if (p->now) { uint32_t c0 = 0; int on = ts_on(&c0); gl_prim(p->glf, g, d, v, n); ts_off(on, c0, XM_TS_PRIM); } }
void xm_on_call(void *ctx, const XlCall *c) { xm_call((XmPic *)ctx, c); }
void xm_on_pass(void *ctx, const XlCall *c, int pass) { xm_pass((XmPic *)ctx, c, pass); }
void xm_on_flush(void *ctx) { xm_flush((XmPic *)ctx); }
void xm_on_prim(void *ctx, const GfGs *g, const GfDraw *d, const GfVtx *const *v, int n) { xm_prim((XmPic *)ctx, g, d, v, n); }
/* gl52 N52 (ge/xlate.h XlN52Fn): the frame's part of a native people group, as xm_call / xm_pass give a call to it (p->now) */
static int xm_on_n52(void *ctx, int op, const XlCall *c, XlN52 *o)
{
  XmPic *p = ctx;
  if (op == XL_N52_PRE) return p->now ? gl_n52(p->glf, op, c, o) : 2;
  if (op == XL_N52_HOLD) { p->calls++; if (o->hr == 1) (void)gl_n52(p->glf, op, c, o); return 1; }
  return gl_n52(p->glf, op, c, o);
}
void xm_install(XmPic *p) { xl_on_call(xm_on_call, p); xl_on_pass(xm_on_pass, p); xl_on_flush(xm_on_flush, p); xl_on_prim(xm_on_prim, p); xl_on_n52(xm_on_n52, p); }
/* task #180: the GS map's n bytes at RAM key k (k + n within RAM) through a transfer's copy: in the copy, in RAM, or the pieces put
   together in one of four buffers (the map reads each at once) */
const uint8_t *xv_ram(XmView *v, uint32_t k, uint32_t n)
{
  uint32_t lim = n, done = 0; const uint8_t *p; uint8_t *d; int b;
  if (!n) return v->mem + k;
  p = xv_at(v, k, &lim, XV_RAM);
  if (lim >= n) return p;
  v->part[XV_RAM]++; b = v->tmp_i = (v->tmp_i + 1) & 3;
  if (n <= v->fix_n) { d = v->fix[b]; v->n_fix++; }   /* step 4d-2 */
  else {
    if (v->tmp_n[b] < n) { uint8_t *q = (uint8_t *)realloc(v->tmp[b], n); if (!q) return 0; v->tmp[b] = q; v->tmp_n[b] = n; }
    d = v->tmp[b]; v->n_tmp++; }
  while (done < n) { uint32_t l = n - done; const uint8_t *s = xv_at(v, k + done, &l, XV_RAM); memcpy(d + done, s, l); done += l; }
  return d;
}
const uint8_t *xm_ram(void *ctx, uint32_t ee, uint32_t n)
{
  const XlvMem *m = ((const XmPic *)ctx)->m;
  ee &= m->mem_size - 1;
  if (!m->mem || ee + n > m->mem_size) return 0;
  return m->view ? xv_ram(m->view, ee, n) : m->mem + ee;   /* task #180 */
}

/* ---- a frame's end, its list, a frame's start ---- */
void xm_end(XmPic *p) { gl_end(p->glf); p->now = 0; }
int xm_list(XmPic *p, int buf, int dig)
{
  GlFrame *f = p->glf; GxFrame *F = &p->gxf; int r;
  F->b = f->o.b; F->nb = (uint32_t)f->o.nb; F->v = f->o.v; F->nv = (uint32_t)f->o.nv; F->d = f->o.d;
  F->t = f->o.t; F->nt = (uint32_t)f->o.nt; F->tdata = f->tdata; F->tpal = f->tpal;
  gx_depth_map(f->map_lo, f->map_hi, 1.0f, &F->zs, &F->zo);
  p->gxl->dig_on = dig;
  r = gx_frame(p->gxl, p->gxh, F, buf);
  p->lists++; if (r) p->list_fail++;
  if (dig) { GxList *l = p->gxl; const uint32_t c = l->clk ? ME_CALLP(l->clk)() : 0;   /* gl38: the frame's digest timed apart */
    p->dig_frame = gl_digest(f, l);
#ifdef __psp__
    p->dig_c = gl_digest_c(f);   /* gl41: the content digest (the twin prints it from its own frame) */
#endif
    if (l->clk) l->t_k[GX_T_DIG] += ME_CALLP(l->clk)() - c; }
  return r;
}
void xm_begin(XmPic *p, uint32_t opt, uint32_t opt2)
{
  GlFrame *f = p->glf;
  if (p->follow & XM_F_CUT) f->h.cut = (opt & OPT_GL_CUT) != 0;
  f->h.clipfast = (opt & OPT_CLIP_FAST) != 0;
  f->stepc = (opt & OPT_XL_STEPC) != 0;        /* sb4: step c (renderer_notes 11.29) */
  f->stepc7 = (opt2 & OPT2_C7) != 0;           /* sb10 T2: and lane 4's P07 calls */
  f->h.c1 = (opt2 & OPT2_C1) != 0;             /* sb11 C1: the faces skinned and lit by the GE */
  f->h.c2 = (opt2 & OPT2_C2) != 0;             /* sb12 C2: the people skinned and lit by the GE */
  f->h.c3v = (opt2 & OPT2_C3V) != 0;           /* sb14 3v: df0 in two passes */
  f->h.c3z = (opt2 & OPT2_C3Z) != 0;           /* sb14 3z: df0's depth range by the box */
  f->h.c3w = (opt2 & OPT2_C3W) != 0;           /* sb14 3w: two-pass df0 vertices straight into the frame */
  f->h.c4 = (opt2 & OPT2_C4) != 0;             /* sb15 step 4: the sprites, quads and streaks drawn (task #180: as psp/xl_psp.c) */
  f->h.c4x = (opt2 & OPT2_C4X) != 0;           /* sb15 4x: the effect strips from their clip positions */
  gl_begin(f); p->now = 1;
}
