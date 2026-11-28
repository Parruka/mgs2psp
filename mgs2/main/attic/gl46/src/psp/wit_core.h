/* psp/wit_core.h - gl46 (2026-11-28; attic/gl46/state.md; prof/hw_gl44/gl44_r1_psp_read.md "Idea for the next harness step"): the
   Media Engine as a WITNESS of a stop.  The shared block, the check, the painter and the boot self-test, as static functions with no
   library call, no data but the font (.rodata), no 64-bit arithmetic, no function pointer and no switch (the ME's object, psp/xme_me.c,
   includes this file and must name only xme_run and the rest's symbols; tools/xme_me_chk.py checks its instructions).  The same code
   runs in psp/wit.c on the main CPU: the self-test's check of what the ME drew, and on the emulator (no ME) the loop's thread's stand-in.
   The block lives in xme_me.c's .me_bss (wit_sh, 128 bytes on two whole lines) and both sides reach it ONLY through its uncached alias
   (address | 0x40000000), as the loop's control block (psp/xme_me.h XmeMeCtl).
   The VRAM window: the main CPU's VRAM is 0x44000000 (uncached).  What the ME sees there is UNKNOWN: by the reload project's notes the
   ME's 0x04000000 holds its own ping-pong buffers, with the VME datapath at 0x040F8000, a DMAC's registers at 0x040FF000 and the VLD
   unit at 0x04100000.  So the ME paints only through a base the self-test proved (vbase: what the ME read at the first probe was the
   main CPU's pattern), and only inside the probed offsets: the two frame buffers' top WIT_ROWS rows (offsets 0x000000-0x03FFFF and
   0x088000-0x0C7FFF, all below 0x0F8000), never the text screen (0x154000). */
#ifndef MGS2_WIT_CORE_H
#define MGS2_WIT_CORE_H
#include <stdint.h>

#define WIT_MAGIC 0x57343641u     /* "W46A" */
#define WIT_FB0 0x000000u         /* VRAM offsets of psp/xl_psp.c's two frame buffers (GL_FB0, GL_FB1), 512 pixels (2,048 bytes) a row */
#define WIT_FB1 0x088000u
#define WIT_PITCH 2048u
#define WIT_ROWS 128u             /* the painted band: 4 text lines of 32 rows */
#define WIT_COLS 480u
#define WIT_MAINV 0x44000000u     /* the main CPU's uncached VRAM */

typedef struct WitSh {            /* 128 bytes, 64-aligned; both cores only through the uncached alias */
  uint32_t magic;                 /*  0 main: WIT_MAGIC once set up (wit.c wit_setup) */
  uint32_t on;                    /*  1 main: 0 off, 1 armed (the ticks run), 2 disarmed (the end screen, the exit) */
  uint32_t tick;                  /*  2 main: the tick thread's count (about 4 a second) */
  uint32_t vb;                    /*  3 main: the game's vblank at the tick */
  uint32_t ph;                    /*  4 main: the black box's phase tag at the tick (psp/bbox.h) */
  uint32_t place;                 /*  5 main: the picture loop's place word at the tick (the black box's 'a') */
  uint32_t fb;                    /*  6 main: the shown buffer at the tick (the main CPU's address, 0x44xxxxxx; 0 none) */
  uint32_t vbase;                 /*  7 ME (self-test): the VRAM base it proved, in its own view; 0 = not proven: it never paints */
  uint32_t seen;                  /*  8 ME: the last tick it saw */
  uint32_t seen_t;                /*  9 ME: its clock when it saw it change */
  uint32_t last_c;                /* 10 ME: its clock at its last check */
  uint32_t state;                 /* 11 ME: 0 watching, 1 a stop found (painting), 2 the ticks came back after a stop */
  uint32_t paints;                /* 12 ME: paintings since the stop was found (one every half second) */
  uint32_t checks;                /* 13 ME: checks made (the witness's own heartbeat, on the screen as HB) */
  uint32_t last_p;                /* 14 ME: its clock at the last painting */
  uint32_t tps;                   /* 15 main: the ME's clock ticks a second (the ME's Count; the thread: microseconds) */
  uint32_t mehb;                  /* 16 ME: the loop's ME heartbeat when the stop was found */
  uint32_t st_req;                /* 17 main: 1 = run the self-test at the start */
  uint32_t st_res;                /* 18 ME: 0 not run, 1 PASS, 2 a probe read another value (no write made) */
  uint32_t st_k;                  /* 19 ME: the probe that failed */
  uint32_t st_rd0, st_rd1;        /* 20, 21 ME: what it read there */
  uint32_t st_pat;                /* 22 main: the pattern (probe k holds st_pat + k and its complement) */
  uint32_t st_base;               /* 23 main: the VRAM base to test, in the ME's view */
  uint32_t st_fb;                 /* 24 main: the buffer of the test glyphs (WIT_FB0 or WIT_FB1) */
  uint32_t resumed;               /* 25 ME: times the ticks came back after a stop was found */
  uint32_t stop_tick;             /* 26 ME: the tick when the stop was found */
  uint32_t polls;                 /* 27 ME: main-CPU-turn rests spent polling (psp/xme_me.c wit_rest) instead of HALT */
  uint32_t fake;                  /* 28 main: the dev fake stop is under way (emulator only) */
  uint32_t pad[3];
} WitSh;
_Static_assert(sizeof(WitSh) == 128, "WitSh is 128 bytes (two lines)");

/* probe k: column 480 (never shown, never drawn: the GE's scissor is 480 wide) of row 0 / WIT_ROWS - 1 of FB0 / FB1, 4 words */
static inline uint32_t wit_probe(int k) { return (k & 2 ? WIT_FB1 : WIT_FB0) + (k & 1 ? (WIT_ROWS - 1u) * WIT_PITCH : 0u) + 1920u; }

/* 5 x 7 font: ' ', 0-9, A-Z, '-', '?' (rows top to bottom, bit 4 the left column) */
static const uint8_t wit_font[39][7] = {
  {0,0,0,0,0,0,0},
  {0x0e,0x11,0x13,0x15,0x19,0x11,0x0e},{0x04,0x0c,0x04,0x04,0x04,0x04,0x0e},{0x0e,0x11,0x01,0x02,0x04,0x08,0x1f},
  {0x1f,0x02,0x04,0x02,0x01,0x11,0x0e},{0x02,0x06,0x0a,0x12,0x1f,0x02,0x02},{0x1f,0x10,0x1e,0x01,0x01,0x11,0x0e},
  {0x06,0x08,0x10,0x1e,0x11,0x11,0x0e},{0x1f,0x01,0x02,0x04,0x08,0x08,0x08},{0x0e,0x11,0x11,0x0e,0x11,0x11,0x0e},
  {0x0e,0x11,0x11,0x0f,0x01,0x02,0x0c},
  {0x0e,0x11,0x11,0x1f,0x11,0x11,0x11},{0x1e,0x11,0x11,0x1e,0x11,0x11,0x1e},{0x0e,0x11,0x10,0x10,0x10,0x11,0x0e},
  {0x1c,0x12,0x11,0x11,0x11,0x12,0x1c},{0x1f,0x10,0x10,0x1e,0x10,0x10,0x1f},{0x1f,0x10,0x10,0x1e,0x10,0x10,0x10},
  {0x0e,0x11,0x10,0x17,0x11,0x11,0x0f},{0x11,0x11,0x11,0x1f,0x11,0x11,0x11},{0x0e,0x04,0x04,0x04,0x04,0x04,0x0e},
  {0x07,0x02,0x02,0x02,0x02,0x12,0x0c},{0x11,0x12,0x14,0x18,0x14,0x12,0x11},{0x10,0x10,0x10,0x10,0x10,0x10,0x1f},
  {0x11,0x1b,0x15,0x15,0x11,0x11,0x11},{0x11,0x11,0x19,0x15,0x13,0x11,0x11},{0x0e,0x11,0x11,0x11,0x11,0x11,0x0e},
  {0x1e,0x11,0x11,0x1e,0x10,0x10,0x10},{0x0e,0x11,0x11,0x11,0x15,0x12,0x0d},{0x1e,0x11,0x11,0x1e,0x14,0x12,0x11},
  {0x0f,0x10,0x10,0x0e,0x01,0x01,0x1e},{0x1f,0x04,0x04,0x04,0x04,0x04,0x04},{0x11,0x11,0x11,0x11,0x11,0x11,0x0e},
  {0x11,0x11,0x11,0x11,0x11,0x0a,0x04},{0x11,0x11,0x11,0x15,0x15,0x15,0x0a},{0x11,0x11,0x0a,0x04,0x0a,0x11,0x11},
  {0x11,0x11,0x11,0x0a,0x04,0x04,0x04},{0x1f,0x01,0x02,0x04,0x08,0x10,0x1f},
  {0x00,0x00,0x00,0x1f,0x00,0x00,0x00},{0x0e,0x11,0x01,0x02,0x04,0x00,0x04} };
static inline int wit_idx(int c)
{
  if (c >= 'a' && c <= 'z') c -= 32;
  if (c == ' ') return 0;
  if (c >= '0' && c <= '9') return 1 + c - '0';
  if (c >= 'A' && c <= 'Z') return 11 + c - 'A';
  if (c == '-') return 37;
  return 38;
}
/* 1: the pixel (x, y) of character c at scale 1 << sh (x < 5 << sh, y < 7 << sh) is lit (shifts: no division, so no trap) */
static inline int wit_lit(int c, int x, int y, int sh) { return (wit_font[wit_idx(c)][y >> sh] >> (4 - (x >> sh))) & 1; }

#define WIT_BG 0xff0000c0u        /* dark red (A B G R) */
#define WIT_FG 0xffffffffu
#define WIT_LN 20                 /* characters a line: 24 pixels each (4 x 5 + 4) over 480 */
/* text lines (WIT_LN characters each, padded) over the band at a buffer's VRAM address (the painter's own view); 4 x scale */
static void wit_band(uint32_t buf, const char *txt, int nl)
{
  uint32_t y, x;
  for (y = 0; y < (uint32_t)nl * 32u && y < WIT_ROWS; y++) {
    volatile uint32_t *row = (volatile uint32_t *)(buf + y * WIT_PITCH);
    const char *l = txt + (y >> 5) * WIT_LN; int gy = (int)(y & 31u) - 2, cell;
    x = 0;
    for (cell = 0; cell < WIT_LN; cell++) {
      int c = l[cell], cx;
      for (cx = 0; cx < 24; cx++, x++) {
        int gx = cx - 2; uint32_t px = WIT_BG;
        if (gy >= 0 && gy < 28 && gx >= 0 && gx < 20 && c != ' ' && wit_lit(c, gx, gy, 2)) px = WIT_FG;
        row[x] = px;
      }
    }
  }
}
static inline char *wit_hex(char *p, uint32_t v, int w) { int i; for (i = w - 1; i >= 0; i--) { p[i] = "0123456789ABCDEF"[v & 15u]; v >>= 4; } return p + w; }
static inline char *wit_dec(char *p, uint32_t v, int w) { int i; for (i = w - 1; i >= 0; i--) { p[i] = (char)('0' + v % 10u); v /= 10u; } return p + w; }
static inline char *wit_str(char *p, const char *s) { while (*s) *p++ = *s++; return p; }
static inline char wit_tagc(uint32_t c) { return (c >= '0' && c <= '9') || (c >= 'A' && c <= 'Z') || (c >= 'a' && c <= 'z') ? (char)c : '-'; }

/* the finding: 4 lines into the shown buffer first, then the other one (no loop made into a memset call: the ME's object names no
   library function) */
static __attribute__((optimize("no-tree-loop-distribute-patterns"))) void wit_paint(volatile WitSh *w)
{
  char t[4 * WIT_LN]; int i; uint32_t b = w->vbase, fb = w->fb - WIT_MAINV, ph = w->ph, o[2];
  char *p;
  for (i = 0; i < 4 * WIT_LN; i++) t[i] = ' ';
  p = t; wit_str(p, "MAIN CPU STOPPED");
  p = t + WIT_LN; p = wit_str(p, "PH "); *p++ = wit_tagc(ph & 0xffu); *p++ = wit_tagc(ph >> 8 & 0xffu); p = wit_hex(p, ph >> 16 & 0xffu, 2);
  p = wit_str(p, " VB "); wit_dec(p, w->vb, 5);
  p = t + 2 * WIT_LN; p = wit_str(p, "PL "); p = wit_hex(p, w->place, 4); p = wit_str(p, " ME "); wit_hex(p, w->mehb, 6);
  p = t + 3 * WIT_LN; p = wit_str(p, "S "); p = wit_dec(p, 2u + w->paints / 2u, 4); p = wit_str(p, " HB "); wit_hex(p, w->checks, 6);
  o[0] = fb == WIT_FB1 ? WIT_FB1 : WIT_FB0; o[1] = o[0] == WIT_FB0 ? WIT_FB1 : WIT_FB0;
  for (i = 0; i < 2; i++) wit_band(b + o[i], t, 4);
}

/* one check (cheap unless 1/16 s passed): now = the painter's clock, hb = the loop's heartbeat word (uncached) */
static inline void wit_check(volatile WitSh *w, uint32_t now, volatile uint32_t *hb)
{
  uint32_t t, tps;
  if (w->on != 1) return;
  tps = w->tps;
  if (now - w->last_c < tps / 16u) return;
  w->last_c = now; w->checks = w->checks + 1;
  t = w->tick;
  if (t != w->seen) {
    w->seen = t; w->seen_t = now;
    if (w->state == 1) { w->state = 2; w->resumed = w->resumed + 1; }
    return;
  }
  if (w->state != 1) {
    if (now - w->seen_t < 2u * tps) return;
    w->state = 1; w->stop_tick = t; w->mehb = *hb; w->paints = 0; w->last_p = now - tps;
  }
  if (w->vbase && now - w->last_p >= tps / 2u) { w->last_p = now; w->paints = w->paints + 1; wit_paint(w); }
}

/* the boot self-test, on the painter: read the 4 probes (the main CPU wrote st_pat + k and its complement into VRAM); any other value
   -> st_res 2 and nothing written; all as written -> its answer next to each probe (words 2 and 3), "OK" in the hidden columns of st_fb
   (rows 2-8, columns 484-495, scale 1), vbase = st_base, st_res 1 */
static void wit_selftest(volatile WitSh *w)
{
  uint32_t b = w->st_base, p = w->st_pat, f = w->st_fb == WIT_FB1 ? WIT_FB1 : WIT_FB0; int k, x, y;
  for (k = 0; k < 4; k++) {
    volatile uint32_t *q = (volatile uint32_t *)(b + wit_probe(k)); uint32_t a = q[0], c = q[1];
    if (a != p + (uint32_t)k || c != ~(p + (uint32_t)k)) { w->st_k = (uint32_t)k; w->st_rd0 = a; w->st_rd1 = c; w->st_res = 2; return; }
  }
  for (k = 0; k < 4; k++) {
    volatile uint32_t *q = (volatile uint32_t *)(b + wit_probe(k)); uint32_t a = (p + (uint32_t)k) ^ 0x5a5a5a5au;
    q[2] = a; q[3] = ~a;
  }
  for (y = 0; y < 7; y++) {
    volatile uint32_t *row = (volatile uint32_t *)(b + f + (2u + (uint32_t)y) * WIT_PITCH + 484u * 4u);
    for (x = 0; x < 12; x++) row[x] = x < 5 ? (wit_lit('O', x, y, 0) ? WIT_FG : WIT_BG) : x >= 6 && x < 11 ? (wit_lit('K', x - 6, y, 0) ? WIT_FG : WIT_BG) : WIT_BG;
  }
  w->vbase = b; w->st_res = 1;
}
#endif
