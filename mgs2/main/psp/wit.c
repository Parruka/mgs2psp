/* psp/wit.c - gl46 (2026-11-28; attic/gl46/state.md): the main CPU's side of the ME witness (psp/wit_core.h has the design).
   - wit_setup (main(), after mgs2.cfg): MGS2_WIT=1 turns it on (off when the key is missing or anything but 1); the block's lines
     dropped from the cache, then reached only uncached.
   - the self-test (psp/xl_psp.c mq_me_start, around hle_me_start): wit_st_pre writes the 4 probes into VRAM (column 480 of rows 0 and
     127 of both frame buffers: never shown, never drawn) and asks for the test; the ME runs it in xme_me_main BEFORE its state 1, so a
     fault or a hang there is hle_me_start's "heartbeat DEAD" (the ME held in reset, the main CPU makes the picture); wit_st_post checks
     the ME's answers and its test glyphs ("OK", scale 1, rows 2-8, columns 484-495 of FB0) against this file's own copy of the font,
     logs the result, clears the test words.  The witness paints only after a PASS.  With no ME (the emulator, or an ME that did not
     start) the loop's thread is the stand-in: the same self-test runs here on the main CPU with the main CPU's VRAM base, and the
     thread's waits (xl_psp.c mq_wait_thr) make the checks.  On the PSP that stand-in cannot see a stop of the main CPU (it IS the main
     CPU): the log says so.
   - the tick thread (wit_go, at the first window, beside the black box's): priority 0x0f, 4 KB stack, every 250 ms: the game's vblank,
     the phase tag, the loop's place word and the shown buffer into the block, then the tick; the block's on = 1 after the first tick.
   - wit_end (main_psp.c finish, before anything else): on = 2, the witness disarmed (the end screen, HOME, a stop of the machine).
   - MGS2_WIT_FAKE=<vb> (DEV ONLY, never in a delivered cfg; honoured only with the thread stand-in, i.e. no real ME): at that vblank's
     hook the ticks stop and the game thread sleeps for good (a stop of the main CPU's work with its system alive); a dump thread waits
     for the witness's second painting, writes wit_fake_fb0.bmp, wit_fake_fb1.bmp and wit_fake.txt (the block's words) next to the
     EBOOT, then sleeps.  The run never ends by itself: the emulator's script stops it.
   User mode; no register write; the only new system calls are thread and file calls the harness already imports.
   gl47 (2026-11-28; attic/gl47/state.md, vram_research.md): the ME's self-test tries wit_core.h's list of views (safest first) and
   records every read in w_log; wit_st_post logs one short line a view.  If the ME's start fails with an exception recorded while it
   was reading a view (st_at), that view is left out and the ME is started again (hle_me_start's own path, the same steps as the
   first start; at most WIT_STARTS starts; MGS2_WIT_RETRY=0: never); with no exception (no answer) it is not started again and the
   main CPU makes the picture, as gl46.  MGS2_WIT_SKIP=<hex mask> leaves views out from the start.  The stand-in (no ME) tries its
   own list: a main-RAM decoy (must read "no"), the main CPU's cached VRAM, its uncached VRAM.  MGS2_WIT_FAKE_FAULT=<view> (DEV,
   honoured on the emulator only): the first failed start is taken as an exception at that view, so the start-again path and the mask
   run there. */
#include <pspkernel.h>
#include <pspiofilemgr.h>
#include <stdint.h>
#include <string.h>
#include <stdio.h>
#include <stdlib.h>
#define WIT_SYNC() __asm__ volatile("sync" ::: "memory")   /* gl47: (before wit_core.h) its's cache steps on the main CPU (the stand-in) */
#define WIT_DINV(a, n) sceKernelDcacheWritebackInvalidateRange((void *)((uintptr_t)(a) & ~63u), 64u)   /* (no new import: a clean
                                           line written back is just dropped) */
#define WIT_DWBALL() sceKernelDcacheWritebackInvalidateAll()
/* gl47: wit_core.h's static functions get other names in this object: tools/me_call_chk.py keys functions by name, and this copy of
   wit_paint calls the kernel's cache call (WIT_DWBALL), which the ME's copy must never be taken to reach */
#define wit_band wm_band
#define wit_cached wm_cached
#define wit_check wm_check
#define wit_dec wm_dec
#define wit_hex wm_hex
#define wit_idx wm_idx
#define wit_lit wm_lit
#define wit_probe wm_probe
#define wit_rd wm_rd
#define wit_selftest wm_selftest
#define wit_str wm_str
#define wit_tagc wm_tagc
#define wit_paint wm_paint
#include "wit_core.h"
#include "bbox.h"

extern WitSh wit_sh;                    /* psp/xme_me.c (.me_bss, two whole lines) */
#define WU ((volatile WitSh *)((uintptr_t)&wit_sh | 0x40000000u))
char *mgs2_getenv(const char *k);       /* psp/main_psp.c */
const char *host_dir(void);             /* psp/main_psp.c */
extern volatile long me_mix_last_vb;    /* psp/gl1_glue.c */
void xl_psp_rec(uint32_t v[16]);        /* psp/xl_psp.c (gl28): the loop's words, read only */
uint32_t xl_psp_gl_screen(void);        /* psp/xl_psp.c: the shown frame buffer (0x44xxxxxx) or 0 */
extern volatile uint32_t *me_beat_p;    /* ge/me_rt.c: the loop's heartbeat word (uncached) */
#define WIT_ME_TPS 331310000u           /* the ME's Count a second (331.31 MHz, me_probe_notes.md probe 2 [C]) */
#define WIT_STARTS 4                    /* gl47: at most 4 ME starts (the first + one for each view that can stop it) */
int hle_me_exception(uint32_t *cause, uint32_t *epc, uint32_t *badvaddr);   /* psp/me/hle_me_mgs2.c: the ME's exception record */
void hle_me_progress(char *out, int n);
static uint32_t w_log[64] __attribute__((aligned(64)));   /* gl47: the views' reads (WIT_REC words a view), reached uncached */
static uint32_t w_decoy[16] __attribute__((aligned(64)));  /* gl47: the stand-in's first view: main RAM, zero (must read "no") */
static uint32_t w_views_thr[3];         /* gl47: the stand-in's views (set in wit_setup) */
static uint32_t w_mask, w_fmask, w_skip, w_fx_c, w_fx_e, w_fx_b;   /* w_mask: the ME's views left out; w_fmask: by the DEV fake fault */
static int w_retry = 1, w_starts, w_fx_n, w_fx_at[WIT_STARTS], w_ffault = -1;
#define WLOG ((volatile uint32_t *)((uintptr_t)w_log | 0x40000000u))

static int w_cfg, w_thr, w_me, w_st = -1, w_glyph = -1; static long w_fake = -1, w_go_vb = -1, w_fake_vb = -1;
static SceUID w_th = -1; static volatile int w_stop; static uint32_t w_late_max, w_n; static char w_why[400];   /* gl47: was 160 (gl46's
                                           FAIL line was cut by it) */
static uint32_t w_hb0;                  /* a heartbeat word for the stand-in before the loop has one */

void wit_setup(void)
{
  const char *e = mgs2_getenv("MGS2_WIT"), *f = mgs2_getenv("MGS2_WIT_FAKE"), *g = mgs2_getenv("MGS2_WIT_RETRY"),
             *h = mgs2_getenv("MGS2_WIT_SKIP"), *ff = mgs2_getenv("MGS2_WIT_FAKE_FAULT");
  w_cfg = e && e[0] == '1' && !e[1];
  if (g && g[0] == '0' && !g[1]) w_retry = 0;
  if (h) w_skip = (uint32_t)strtoul(h, 0, 16) & 0xfu;
  if (ff) w_ffault = atoi(ff);
  w_mask = w_skip;
  w_views_thr[0] = ((uint32_t)(uintptr_t)w_decoy | 0x40000000u) - wit_probe(0); w_views_thr[1] = 0x04000000u; w_views_thr[2] = WIT_MAINV;
  sceKernelDcacheWritebackInvalidateRange((void *)w_log, sizeof w_log); sceKernelDcacheWritebackInvalidateRange((void *)w_decoy, sizeof w_decoy);
  sceKernelDcacheWritebackInvalidateRange((void *)&wit_sh, sizeof wit_sh);   /* no line of the block left in the cache */
  WU->on = 0; WU->tick = 0; WU->vbase = 0; WU->state = 0; WU->st_req = 0; WU->st_res = 0; WU->fake = 0;
  WU->tps = WIT_ME_TPS; WU->magic = w_cfg ? WIT_MAGIC : 0; WU->st_log = 0; WU->st_at = 0; WU->st_mask = 0;
  if (f && w_cfg) w_fake = atol(f);
  fprintf(stderr, "gl46 witness (MGS2_WIT %s): %s", e ? e : "not set", !w_cfg ? "off\n" : "on: a tick a quarter second from a main-CPU "
          "thread at priority 0x0f; the ME checks it in its waits and, in the main CPU's turns, in a 1-ms poll that replaces its HALT "
          "rest; ticks stopped 2 s (not at the end screen) -> the ME paints MAIN CPU STOPPED, the phase tag, the vblank, the place word "
          "and the heartbeats into the top 128 rows of both frame buffers, every half second; it paints only after its boot self-test "
          "passed\n");
  if (w_cfg) fprintf(stderr, "gl47 witness: the self-test's views of VRAM on the ME, in order: 0 a4000000 (kseg1, uncached), 1 84000000 "
                     "(kseg0, cached), 2 44000000 (user, uncached), 3 04000000 (user, cached); left out by MGS2_WIT_SKIP: %x; started again "
                     "after a stop on a view: %s\n", (unsigned)w_skip, w_retry ? "yes (MGS2_WIT_RETRY)" : "no (MGS2_WIT_RETRY=0)");
  if (w_cfg && ff) fprintf(stderr, "gl47 witness: DEV fake fault at view %d (MGS2_WIT_FAKE_FAULT; honoured only on the emulator)\n", w_ffault);
  if (w_cfg && f) fprintf(stderr, "gl46 witness: DEV fake stop at vb %ld (MGS2_WIT_FAKE; honoured only with no ME, i.e. on the emulator)\n", w_fake);
}

/* the main CPU's check of the self-test: the answers next to the probes and the glyph pixels */
static int wit_st_check(char *why, int n)
{
  volatile WitSh *w = WU; uint32_t p = w->st_pat, f = w->st_fb; int k, x, y;
  if (w->st_res != 1) {
    if (w->st_res == 2) snprintf(why, n, "FAIL: no view read the main CPU's pattern (%08x %08x at VRAM +%05x; the lines above give each "
                                 "view's read): the ME wrote nothing in VRAM", (unsigned)p, (unsigned)~p, (unsigned)wit_probe(0));
    else snprintf(why, n, "FAIL: not run (result %u)", (unsigned)w->st_res);
    return 0; }
  for (k = 0; k < 4; k++) {
    volatile uint32_t *q = (volatile uint32_t *)(WIT_MAINV + wit_probe(k)); uint32_t a = (p + (uint32_t)k) ^ 0x5a5a5a5au;
    if (q[2] != a || q[3] != ~a) { snprintf(why, n, "FAIL: the ME's answer at probe %d reads %08x %08x, not %08x %08x", k, (unsigned)q[2],
                                            (unsigned)q[3], (unsigned)a, (unsigned)~a); return 0; } }
  w_glyph = 0;
  for (y = 0; y < 7; y++) {
    volatile uint32_t *row = (volatile uint32_t *)(WIT_MAINV + f + (2u + (uint32_t)y) * WIT_PITCH + 484u * 4u);
    for (x = 0; x < 12; x++) {
      uint32_t want = x < 5 ? (wit_lit('O', x, y, 0) ? WIT_FG : WIT_BG) : x >= 6 && x < 11 ? (wit_lit('K', x - 6, y, 0) ? WIT_FG : WIT_BG) : WIT_BG;
      if (row[x] == want) w_glyph++; } }
  if (w_glyph != 84) { snprintf(why, n, "FAIL: %d of the 84 test glyph pixels as drawn", w_glyph); return 0; }
  snprintf(why, n, "PASS through view %u (%08x, %s): the 4 probes as written; its answers 4 of 4 and the glyphs \"OK\" 84 of 84 pixels "
           "read back by the main CPU", (unsigned)w->st_k, (unsigned)w->vbase, wit_cached(w->vbase) ? "cached" : "uncached");
  return 1;
}
static void wit_st_clear(void)
{
  int k, y, x;
  for (k = 0; k < 4; k++) { volatile uint32_t *q = (volatile uint32_t *)(WIT_MAINV + wit_probe(k)); q[0] = q[1] = q[2] = q[3] = 0; }
  for (y = 0; y < 7; y++) { volatile uint32_t *row = (volatile uint32_t *)(WIT_MAINV + WU->st_fb + (2u + (uint32_t)y) * WIT_PITCH + 484u * 4u);
    for (x = 0; x < 12; x++) row[x] = 0; }
}
static void wit_st_arm(uint32_t base, uint32_t mask)
{
  volatile WitSh *w = WU; uint32_t p = 0x3c5a0000u ^ (uint32_t)sceKernelGetSystemTimeLow(); int k;
  wit_st_clear();
  for (k = 0; k < 4; k++) { volatile uint32_t *q = (volatile uint32_t *)(WIT_MAINV + wit_probe(k)); q[0] = p + (uint32_t)k; q[1] = ~(p + (uint32_t)k); }
  for (k = 0; k < 64; k++) WLOG[k] = 0;
  w->st_pat = p; w->st_base = base; w->st_fb = WIT_FB0; w->st_res = 0; w->vbase = 0; w->st_k = 0; w->st_rd0 = w->st_rd1 = 0;
  w->st_log = (uint32_t)(uintptr_t)WLOG; w->st_at = 0; w->st_mask = mask; w->st_req = 1;
}
static const char *wit_vname(uint32_t b)
{
  uint32_t g = b >> 29;
  return g == 5u ? "kseg1, uncached" : g == 4u ? "kseg0, cached" : g == 2u ? "user, uncached" : g == 0u ? "user, cached" : "?";
}
/* gl47: one line a view from the record (nv views of the list v, the start's mask m) */
static void wit_st_lines(const char *who, const uint32_t *v, int nv, uint32_t m)
{
  volatile WitSh *w = WU; uint32_t p = w->st_pat; int k;
  for (k = 0; k < nv; k++) {
    volatile uint32_t *e = WLOG + k * WIT_REC; uint32_t fl = e[4];
    char b[48] = "";
    if (fl & WIT_F_DIFF) snprintf(b, sizeof b, ", probe %u read %08x %08x", (unsigned)e[5], (unsigned)e[6], (unsigned)e[7]);
    if (fl & WIT_F_SKIP || m >> k & 1u) fprintf(stderr, "gl47 witness view %d %08x (%s): left out\n", k, (unsigned)v[k], wit_vname(v[k]));
    else if (!(fl & WIT_F_READ)) fprintf(stderr, "gl47 witness view %d %08x (%s): not read%s\n", k, (unsigned)v[k], wit_vname(v[k]),
                                         w->st_res == 1 ? " (an earlier view was used)" : w->st_at == (uint32_t)k + 1u ? " to the end: the ME "
                                         "stopped there" : "");
    else fprintf(stderr, "gl47 witness view %d %08x (%s): read %08x %08x %08x %08x, want %08x %08x 0 0: %s%s\n", k, (unsigned)v[k],
                 wit_vname(v[k]), (unsigned)e[0], (unsigned)e[1], (unsigned)e[2], (unsigned)e[3], (unsigned)p, (unsigned)~p,
                 fl & WIT_F_ALL ? "4 PROBES AS WRITTEN, USED" : fl & WIT_F_P0 ? "probe 0 as written but not all" : "no", b);
  }
  (void)who;
}
void wit_st_pre(void)                   /* xl_psp.c mq_me_start, just before each hle_me_start */
{
  if (w_cfg) wit_st_arm(wit_views_me[0], w_mask);
}
static int wit_emu(void) { int out = 0; return sceIoDevctl("kemulator:", 0x00000003, NULL, 0, &out, sizeof out) >= 0; }
/* xl_psp.c mq_me_start, just after each hle_me_start (1: the ME runs its loop); gl47: 1 = start the ME again (a view stopped it) */
int wit_st_post(int started)
{
  if (!w_cfg) return 0;
  w_starts++;
  if (started) {
    WU->st_req = 0;
    w_me = 1; w_thr = 0; WU->tps = WIT_ME_TPS;
    w_st = wit_st_check(w_why, sizeof w_why); if (!w_st) WU->vbase = 0;
    wit_st_lines("ME", wit_views_me, WIT_NV_ME, w_mask);
    wit_st_clear();
    fprintf(stderr, "gl46 witness self-test on the Media Engine: %s\n", w_why);
    fprintf(stderr, "gl47 witness: the ME started at start %d; views left out %x (MGS2_WIT_SKIP %x)\n", w_starts, (unsigned)w_mask, (unsigned)w_skip);
    if (!w_st) fprintf(stderr, "gl46 witness: the self-test did not pass: the ME keeps watching (its finding in the block, the black box's "
                       "W field) but never paints\n");
    return 0; }
  {   /* gl47: the start failed: an exception while the ME read a view -> that view out, the ME started again */
    uint32_t c = 0, e = 0, b = 0, at = WU->st_at, res = WU->st_res; int x = hle_me_exception(&c, &e, &b), fake = 0;
    char pg[400];
    if (w_ffault >= 0 && w_ffault < WIT_NV_ME && w_starts == 1 && wit_emu()) { x = 1; at = (uint32_t)w_ffault + 1u; res = 0; fake = 1; }
    if (WU->st_req == 1 && at >= 1u && at <= WIT_NV_ME) {
      hle_me_progress(pg, sizeof pg);
      fprintf(stderr, "gl47 witness: start %d failed while the ME read view %u (%08x): %s (Cause %08x code %u, EPC %08x, BadVAddr %08x); "
              "the start's words: %.200s\n", w_starts, (unsigned)at - 1u, (unsigned)wit_views_me[at - 1u], fake ? "DEV FAKE exception" : x ?
              "exception" : "NO exception recorded (no answer)", (unsigned)c, (unsigned)(c >> 2 & 31u), (unsigned)e, (unsigned)b, pg);
      wit_st_lines("ME", wit_views_me, WIT_NV_ME, w_mask);
      if (x && res == 0u && w_retry && w_starts < WIT_STARTS) {
        if (w_fx_n < WIT_STARTS) { w_fx_at[w_fx_n] = (int)at - 1; w_fx_n++; }
        w_fx_c = c; w_fx_e = e; w_fx_b = b;
        w_mask |= 1u << (at - 1u); if (fake) w_fmask |= 1u << (at - 1u);
        fprintf(stderr, "gl47 witness: view %u left out; the ME is started again (start %d of at most %d)\n", (unsigned)at - 1u,
                w_starts + 1, WIT_STARTS);
        return 1; }
      fprintf(stderr, "gl47 witness: not started again (%s): the main CPU makes the picture (as gl46)\n", !x ? "no exception: the ME may "
              "have hung on that read" : !w_retry ? "MGS2_WIT_RETRY=0" : "starts used up"); }
  }
  WU->st_req = 0;
  /* no ME: the loop's thread is the stand-in (the emulator; on the PSP an ME that did not start) */
  w_me = 0; w_thr = 1; WU->tps = 1000000u;
  wit_st_arm(WIT_MAINV, w_skip | w_fmask); wit_selftest(WU, w_views_thr, 3); WU->st_req = 0;   /* (its mask: the cfg's and the DEV fake
                                                                                                 fault's, by the same view numbers) */
  w_st = wit_st_check(w_why, sizeof w_why); if (!w_st) WU->vbase = 0;
  wit_st_lines("stand-in", w_views_thr, 3, w_skip | w_fmask);
  wit_st_clear();
  fprintf(stderr, "gl46 witness self-test with NO ME (the loop's thread is the stand-in; on the PSP it cannot see a stop of the main CPU, "
          "being on it): %s\n", w_why);
  return 0;
}
static int wit_thread(SceSize n, void *a)
{
  uint64_t next = (uint64_t)sceKernelGetSystemTimeWide(); (void)n; (void)a;
  for (;;) {
    uint64_t t = (uint64_t)sceKernelGetSystemTimeWide(); uint32_t v[16];
    next += 250000u;
    if (next > t) sceKernelDelayThread((SceUInt)(next - t));
    t = (uint64_t)sceKernelGetSystemTimeWide();
    if (t > next && t - next > w_late_max) w_late_max = (uint32_t)(t - next > 0xffffffffu ? 0xffffffffu : t - next);
    if (t > next + 1000000u) next = t;
    if (w_stop) { sceKernelSleepThread(); continue; }
    xl_psp_rec(v);
    WU->vb = me_mix_last_vb < 0 ? 0u : (uint32_t)me_mix_last_vb; WU->ph = g_bb_ph; WU->place = v[4]; WU->fb = xl_psp_gl_screen();
    WU->tick = WU->tick + 1; w_n++;
    if (WU->on == 0) WU->on = 1;
  }
  return 0;
}
void wit_go(void)                       /* main_psp.c host_vb_begin, at the first window (beside bb_go); once */
{
  if (!w_cfg || w_th >= 0 || WU->on == 2) return;
  if (w_st < 0 && w_ffault >= 0 && wit_emu()) {   /* gl47 DEV (MGS2_WIT_FAKE_FAULT, the emulator only, where xl_psp.c never starts an
                                                   ME): xl_psp.c mq_me_start's loop of starts, run here with every start refused, so the
                                                   start-again path, the mask and the stand-in's self-test after it run as on a PSP */
    fprintf(stderr, "gl47 witness: DEV: mq_me_start's loop of starts simulated (each start refused: the emulator has no ME)\n");
    do wit_st_pre(); while (wit_st_post(0)); }
  if (w_st < 0) {                       /* no ME start seen (no picture loop): the stand-in's self-test here */
    w_thr = 1; WU->tps = 1000000u; wit_st_arm(WIT_MAINV, w_skip); wit_selftest(WU, w_views_thr, 3); WU->st_req = 0;
    w_st = wit_st_check(w_why, sizeof w_why); if (!w_st) WU->vbase = 0;
    wit_st_lines("stand-in", w_views_thr, 3, w_skip); wit_st_clear();   /* gl47: the views' lines */
    fprintf(stderr, "gl46 witness self-test (no picture loop seen: the main CPU is the stand-in): %s\n", w_why); }
  w_go_vb = me_mix_last_vb;
  if ((w_th = sceKernelCreateThread("wit_tick", wit_thread, 0x0f, 0x1000, 0, 0)) < 0 || sceKernelStartThread(w_th, 0, 0) < 0) {
    fprintf(stderr, "gl46 witness: tick thread NOT started (%08x): the witness stays off\n", (unsigned)w_th); w_cfg = 0; WU->on = 0; return; }
  fprintf(stderr, "gl46 witness: tick thread %08x at priority 0x0f (4 KB stack) from vb %ld; the watcher: %s; self-test %s\n", (unsigned)w_th,
          w_go_vb, w_me ? "the Media Engine" : "the loop's thread (no ME)", w_st == 1 ? "PASS (it may paint)" : "NOT passed (it never paints)");
}
void wit_thr_poll(void)                 /* xl_psp.c mq_wait_thr: the stand-in's check in the loop thread's waits */
{
  if (w_thr && WU->on == 1) wit_check(WU, (uint32_t)sceKernelGetSystemTimeLow(), me_beat_p ? me_beat_p : &w_hb0);
}
void wit_end(void) { if (w_cfg) WU->on = 2; }   /* main_psp.c finish: disarmed */

/* ---- DEV: the fake stop (MGS2_WIT_FAKE, the emulator only) ---- */
static void wit_bmp(const char *name, uint32_t off)
{
  char p[256]; SceUID f; uint8_t row[480 * 4]; int y, x; uint8_t h[54];   /* (the dump thread's 8 KB stack) */
  uint32_t sz = 54u + 480u * 272u * 4u;
  snprintf(p, sizeof p, "%s%s", host_dir(), name);
  if ((f = sceIoOpen(p, PSP_O_WRONLY | PSP_O_CREAT | PSP_O_TRUNC, 0777)) < 0) return;
  memset(h, 0, sizeof h); h[0] = 'B'; h[1] = 'M'; memcpy(h + 2, &sz, 4); h[10] = 54; h[14] = 40;
  { int32_t wv = 480, hv = -272; memcpy(h + 18, &wv, 4); memcpy(h + 22, &hv, 4); } h[26] = 1; h[28] = 32;
  sceIoWrite(f, h, 54);
  for (y = 0; y < 272; y++) {
    const volatile uint32_t *s = (const volatile uint32_t *)(WIT_MAINV + off + (uint32_t)y * WIT_PITCH);
    for (x = 0; x < 480; x++) { uint32_t c = s[x]; row[x * 4] = (uint8_t)(c >> 16); row[x * 4 + 1] = (uint8_t)(c >> 8); row[x * 4 + 2] = (uint8_t)c; row[x * 4 + 3] = 0xff; }
    sceIoWrite(f, row, sizeof row); }
  sceIoClose(f);
}
static int wit_dump_thread(SceSize n, void *a)
{
  char p[256], b[1024]; SceUID f; int i, k = 0; (void)n; (void)a;
  for (i = 0; i < 600 && WU->paints < 2; i++) sceKernelDelayThread(100000);   /* at most 60 s */
  wit_bmp("wit_fake_fb0.bmp", WIT_FB0); wit_bmp("wit_fake_fb1.bmp", WIT_FB1);
  for (i = 0; i < 32; i++) k += snprintf(b + k, sizeof b - k, "w%02d %08x\n", i, (unsigned)((volatile uint32_t *)WU)[i]);
  k += snprintf(b + k, sizeof b - k, "fake at vb %ld; paints %u; state %u; waited %d00 ms\n", w_fake_vb, (unsigned)WU->paints, (unsigned)WU->state, i);
  snprintf(p, sizeof p, "%swit_fake.txt", host_dir());
  if ((f = sceIoOpen(p, PSP_O_WRONLY | PSP_O_CREAT | PSP_O_TRUNC, 0777)) >= 0) { sceIoWrite(f, b, k); sceIoClose(f); }
  for (;;) sceKernelSleepThread();
  return 0;
}
void wit_vb(long vb)                    /* main_psp.c host_vb_begin: the fake stop's vblank */
{
  SceUID th;
  if (w_fake < 0 || vb != w_fake || !w_thr || !w_cfg) return;
  w_fake_vb = vb; w_stop = 1; WU->fake = 1;
  fprintf(stderr, "gl46 witness: DEV FAKE STOP at vb %ld: the ticks stop and the game thread sleeps for good\n", vb);
  if ((th = sceKernelCreateThread("wit_dump", wit_dump_thread, 0x12, 0x2000, 0, 0)) >= 0) sceKernelStartThread(th, 0, 0);
  for (;;) sceKernelDelayThread(1000000);
}
void wit_report(void (*o)(const char *, ...))
{
  volatile WitSh *w = WU;
  if (!w_cfg) { o("gl46 witness: off\n"); return; }
  o("gl46 witness: watcher %s, self-test %s, ticks %u from vb %ld (tick lateness max %.2f ms), the watcher's checks %u, state %u (0 "
    "watching, 1 a stop found, 2 the ticks came back after one), paintings %u, ticks back after a stop %u, main-turn rests polled %u\n",
    w_me ? "the Media Engine" : w_thr ? "the loop's thread (no ME)" : "none", w_st == 1 ? "PASS" : w_st == 0 ? "FAIL" : "not run",
    (unsigned)w_n, w_go_vb, w_late_max / 1000.0, (unsigned)w->checks, (unsigned)w->state, (unsigned)w->paints, (unsigned)w->resumed,
    (unsigned)w->polls);
  o("gl47 witness: the view used %08x (%s), ME starts %d, views left out %x (by MGS2_WIT_SKIP %x), exceptions on views %d (last at view %d: "
    "Cause %08x, EPC %08x, BadVAddr %08x)\n", (unsigned)w->vbase, w->vbase ? wit_vname(w->vbase) : "none: it never paints", w_starts,
    (unsigned)w_mask, (unsigned)w_skip, w_fx_n, w_fx_n ? w_fx_at[w_fx_n - 1] : -1, (unsigned)w_fx_c, (unsigned)w_fx_e, (unsigned)w_fx_b);
}
char wit_bb_char(void)                  /* psp/bbox.c: the record's W field */
{
  volatile WitSh *w = WU;
  if (!w_cfg || w->on != 1) return '-';
  if (w->state == 1) return 'S';
  if (w_st != 1) return 'F';
  return w_me ? 'w' : 't';
}
