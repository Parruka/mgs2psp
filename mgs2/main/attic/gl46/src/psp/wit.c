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
   User mode; no register write; the only new system calls are thread and file calls the harness already imports. */
#include <pspkernel.h>
#include <pspiofilemgr.h>
#include <stdint.h>
#include <string.h>
#include <stdio.h>
#include <stdlib.h>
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
#define WIT_ME_BASE 0xA4000000u         /* the VRAM base the self-test tries in the ME's view: kseg1 of physical 0x04000000 (the ME
                                           reaches its eDRAM through kseg0/kseg1, gl16ep2; main RAM through 0x0 / 0x4 aliases) */

static int w_cfg, w_thr, w_me, w_st = -1, w_glyph = -1; static long w_fake = -1, w_go_vb = -1, w_fake_vb = -1;
static SceUID w_th = -1; static volatile int w_stop; static uint32_t w_late_max, w_n; static char w_why[160];
static uint32_t w_hb0;                  /* a heartbeat word for the stand-in before the loop has one */

void wit_setup(void)
{
  const char *e = mgs2_getenv("MGS2_WIT"), *f = mgs2_getenv("MGS2_WIT_FAKE");
  w_cfg = e && e[0] == '1' && !e[1];
  sceKernelDcacheWritebackInvalidateRange((void *)&wit_sh, sizeof wit_sh);   /* no line of the block left in the cache */
  WU->on = 0; WU->tick = 0; WU->vbase = 0; WU->state = 0; WU->st_req = 0; WU->st_res = 0; WU->fake = 0;
  WU->tps = WIT_ME_TPS; WU->magic = w_cfg ? WIT_MAGIC : 0;
  if (f && w_cfg) w_fake = atol(f);
  fprintf(stderr, "gl46 witness (MGS2_WIT %s): %s", e ? e : "not set", !w_cfg ? "off\n" : "on: a tick a quarter second from a main-CPU "
          "thread at priority 0x0f; the ME checks it in its waits and, in the main CPU's turns, in a 1-ms poll that replaces its HALT "
          "rest; ticks stopped 2 s (not at the end screen) -> the ME paints MAIN CPU STOPPED, the phase tag, the vblank, the place word "
          "and the heartbeats into the top 128 rows of both frame buffers, every half second; it paints only after its boot self-test "
          "passed\n");
  if (w_cfg && f) fprintf(stderr, "gl46 witness: DEV fake stop at vb %ld (MGS2_WIT_FAKE; honoured only with no ME, i.e. on the emulator)\n", w_fake);
}

/* the main CPU's check of the self-test: the answers next to the probes and the glyph pixels */
static int wit_st_check(char *why, int n)
{
  volatile WitSh *w = WU; uint32_t p = w->st_pat, f = w->st_fb; int k, x, y;
  if (w->st_res != 1) {
    if (w->st_res == 2) snprintf(why, n, "FAIL: probe %u (VRAM +%05x) read %08x %08x in the ME's view at %08x, %08x %08x written there "
                                 "by the main CPU: the ME does not see VRAM there; it wrote nothing", (unsigned)w->st_k,
                                 (unsigned)wit_probe((int)w->st_k), (unsigned)w->st_rd0, (unsigned)w->st_rd1, (unsigned)w->st_base,
                                 (unsigned)(p + w->st_k), (unsigned)~(p + w->st_k));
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
  snprintf(why, n, "PASS: the ME read the main CPU's 4 probes through %08x (the buffer offsets from the shared block), wrote its answers "
           "and the test glyphs \"OK\": 84 of 84 pixels and 4 of 4 answers as expected, read back by the main CPU", (unsigned)w->st_base);
  return 1;
}
static void wit_st_clear(void)
{
  int k, y, x;
  for (k = 0; k < 4; k++) { volatile uint32_t *q = (volatile uint32_t *)(WIT_MAINV + wit_probe(k)); q[0] = q[1] = q[2] = q[3] = 0; }
  for (y = 0; y < 7; y++) { volatile uint32_t *row = (volatile uint32_t *)(WIT_MAINV + WU->st_fb + (2u + (uint32_t)y) * WIT_PITCH + 484u * 4u);
    for (x = 0; x < 12; x++) row[x] = 0; }
}
static void wit_st_arm(uint32_t base)
{
  volatile WitSh *w = WU; uint32_t p = 0x3c5a0000u ^ (uint32_t)sceKernelGetSystemTimeLow(); int k;
  wit_st_clear();
  for (k = 0; k < 4; k++) { volatile uint32_t *q = (volatile uint32_t *)(WIT_MAINV + wit_probe(k)); q[0] = p + (uint32_t)k; q[1] = ~(p + (uint32_t)k); }
  w->st_pat = p; w->st_base = base; w->st_fb = WIT_FB0; w->st_res = 0; w->vbase = 0; w->st_req = 1;
}
void wit_st_pre(void)                   /* xl_psp.c mq_me_start, just before hle_me_start */
{
  if (w_cfg) wit_st_arm(WIT_ME_BASE);
}
void wit_st_post(int started)           /* xl_psp.c mq_me_start, just after hle_me_start (1: the ME runs its loop) */
{
  if (!w_cfg) return;
  WU->st_req = 0;
  if (started) {
    w_me = 1; w_thr = 0; WU->tps = WIT_ME_TPS;
    w_st = wit_st_check(w_why, sizeof w_why); if (!w_st) WU->vbase = 0;
    wit_st_clear();
    fprintf(stderr, "gl46 witness self-test on the Media Engine: %s\n", w_why);
    if (!w_st) fprintf(stderr, "gl46 witness: the self-test did not pass: the ME keeps watching (its finding in the block, the black box's "
                       "W field) but never paints\n");
    return; }
  /* no ME: the loop's thread is the stand-in (the emulator; on the PSP an ME that did not start) */
  w_me = 0; w_thr = 1; WU->tps = 1000000u;
  wit_st_arm(WIT_MAINV); wit_selftest(WU); WU->st_req = 0;
  w_st = wit_st_check(w_why, sizeof w_why); if (!w_st) WU->vbase = 0;
  wit_st_clear();
  fprintf(stderr, "gl46 witness self-test with NO ME (the loop's thread is the stand-in; on the PSP it cannot see a stop of the main CPU, "
          "being on it): %s\n", w_why);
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
  if (w_st < 0) {                       /* no ME start seen (no picture loop): the stand-in's self-test here */
    w_thr = 1; WU->tps = 1000000u; wit_st_arm(WIT_MAINV); wit_selftest(WU); WU->st_req = 0;
    w_st = wit_st_check(w_why, sizeof w_why); if (!w_st) WU->vbase = 0; wit_st_clear();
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
}
char wit_bb_char(void)                  /* psp/bbox.c: the record's W field */
{
  volatile WitSh *w = WU;
  if (!w_cfg || w->on != 1) return '-';
  if (w->state == 1) return 'S';
  if (w_st != 1) return 'F';
  return w_me ? 'w' : 't';
}
