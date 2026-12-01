/* dry49.h - gl49 (attic/gl49/state.md): the DRY-DECK turns' game-side cuts, as link-time wraps (one text for the PSP, psp/fpg49.c, and the
   x86 twin, boot/dry49_x86.c; nothing in gl48's objects changes).  A dry turn is a turn whose MGS2_HALF_CYCLE word has bits of DRY_ALL
   (boot.c rt_half_skip's word g_half; 0x10 stays the twin's bit of no table entry, so the new bits start at 0x20):
     0x20  DRY_ROPES    ropemain, ropemain2: never acted (still ropes)
     0x40  DRY_LAMPS    fade_lgt, bonbori_yw, bonbori_red, c_light: never acted (the lamps keep the state they had: no fades)
     0x80  DRY_SEA      wave, wave2: never acted; the sea's builder 0x13bf78 returns at entry on EVERY step (P13bf78 below: gen.o's
                        P13bf78 made weak, P13bf78_orig added at its place, as P1214a0's wrapper; gl45's S returned it on unshown steps
                        only), so the sea's patches are not built and not drawn
     0x100 DRY_RAIN     body_sph, ft_splsh, rain_cm, rain_gas_pers, ripple, d_splash_camera, d_splash_motion, d_splash_parts_slow: never
                        acted; and the drop sheets' near calls (d_splash_camera's, the kind 0 blocks of ge/fxthin.c) left out of the
                        picture: fx_thin_scan's blocks of kind 0 are given kind 9 in that frame, so ge/gelive.c gl_bd_out (BD_RAIN) leaves
                        them out with the other rain owners' calls (the main CPU's scan; the ME's code is gl48's)
     0x200 DRY_WEATHER  thund_flash, chim_smo: never acted (no lightning flashes, no chimney smoke)
   rain.c and line_sph (V44), d_splash_floor and d_splash_fall (B43) and charaspread (G0C) keep their dice-keeping forms, which every
   'L' turn has on (MGS2_OPT2 effff9ff), and are not in the table: their drops are already out of the picture.  The acts in the table
   have no dice-keeping form: in a dry turn the game's random numbers (the guards' dice, DEVIATIONS G1) CHANGE; the twin's hashref
   carries it.  The act addresses are w00a's (route i's EE dumps; the act log of build_gl49 runs49x x1300 at vb 23,000-32,057) and the
   actor's file name (+0x28) must match too, as boot.c's half_tab.  dry_n[]: acts skipped per table entry; dry_sea_all: the builder's calls, dry_sea_n: those returned at
   entry; dry_sheet_n. */
#ifndef DRY49_H
#define DRY49_H
#include <stdint.h>
#include <stdio.h>
#include <string.h>
#include "../ge/fxthin.h"
enum { DRY_ROPES = 0x20, DRY_LAMPS = 0x40, DRY_SEA = 0x80, DRY_RAIN = 0x100, DRY_WEATHER = 0x200, DRY_ALL = 0x3e0 };
extern uint32_t g_half;                  /* boot.c */
extern uint8_t g_mem[];                  /* boot.c (GUEST_SPLIT_RT) */
extern int64_t R[32];                    /* the guest registers (the PSP: in the scratchpad, psp/spr_state.ld) */
#define DRY_RD32(a) (*(uint32_t *)(g_mem + ((uint32_t)(a) & ((1u << 25) - 1))))
#define DRY_RD8(a) (*(uint8_t *)(g_mem + ((uint32_t)(a) & ((1u << 25) - 1))))
static const struct { uint32_t act, bit; const char *name; } dry_tab[] = {   /* w00a, sorted by address */
  { 0x2dfeb8, DRY_SEA, "wave.c" },          { 0x2e1e10, DRY_LAMPS, "fade_lgt.c" },      { 0x2e8410, DRY_ROPES, "ropemain.c" },
  { 0x2e9428, DRY_ROPES, "ropemain2.c" },   { 0x30f150, DRY_WEATHER, "chim_smo.c" },    { 0x312328, DRY_LAMPS, "bonbori_yw.c" },
  { 0x312aa8, DRY_LAMPS, "bonbori_red.c" }, { 0x314790, DRY_WEATHER, "thund_flash.c" }, { 0x322d38, DRY_LAMPS, "c_light.c" },
  { 0x3271a8, DRY_RAIN, "body_sph.c" },     { 0x329f60, DRY_RAIN, "ft_splsh.c" },       { 0x32a7d0, DRY_RAIN, "rain_cm.c" },
  { 0x331160, DRY_RAIN, "rain_gas_pers.c" },{ 0x332180, DRY_RAIN, "ripple.c" },         { 0x342878, DRY_RAIN, "d_splash_camera.c" },
  { 0x343468, DRY_RAIN, "d_splash_motion.c" }, { 0x343df8, DRY_RAIN, "d_splash_parts_slow.c" }, { 0x3af278, DRY_SEA, "wave2.c" } };
#define DRY_N ((int)(sizeof dry_tab / sizeof *dry_tab))
long dry_n[DRY_N], dry_sea_n, dry_sea_all, dry_sheet_n, dry_name_miss;
int __real_rt_half_skip(uint32_t a);
static int dry_skip(uint32_t a)          /* 1: the act is a dry one of this turn (the actor in R[4], as rt_half_skip) */
{
  int lo = 0, hi = DRY_N - 1, m = -1, k; uint32_t p; const char *s;
  if (a < 0x2dfeb8u || a > 0x3af278u) return 0;
  while (lo <= hi) { int c = (lo + hi) >> 1; if (dry_tab[c].act == a) { m = c; break; } if (dry_tab[c].act < a) lo = c + 1; else hi = c - 1; }
  if (m < 0 || !(g_half & dry_tab[m].bit)) return 0;
  p = DRY_RD32((uint32_t)R[4] + 0x28); s = dry_tab[m].name;
  for (k = 0; s[k]; k++) if (DRY_RD8(p + k) != (uint8_t)s[k]) { dry_name_miss++; return 0; }
  if (DRY_RD8(p + k)) { dry_name_miss++; return 0; }
  dry_n[m]++; return 1;
}
int __wrap_rt_half_skip(uint32_t a)      /* gen.o's call at the scheduler (0x13f1ac); only made while g_half */
{
  if (__builtin_expect((g_half & DRY_ALL) != 0, 0) && dry_skip(a)) return 1;
  return __real_rt_half_skip(a);
}
void P13bf78_orig(void);                 /* gen.o's sea builder at its place (objcopy --add-symbol; P13bf78 there made weak) */
void P13bf78(void)
{
  dry_sea_all++;
  if (g_half & DRY_SEA) { dry_sea_n++; return; }
  P13bf78_orig();
}
int __real_fx_thin_scan(FxThin *t, const uint8_t *ram, int lines);
int __wrap_fx_thin_scan(FxThin *t, const uint8_t *ram, int lines)   /* the frame's scan (the PSP: psp/xl_psp.c mq_thin, main CPU) */
{
  int n = __real_fx_thin_scan(t, ram, lines), i;
  if (g_half & DRY_RAIN) for (i = 0; i < t->nb; i++) if (t->b[i].kind == 0) { t->b[i].kind = 9; dry_sheet_n++; }
  return n;
}
static int dry_report(char *b, int n)    /* one line: what the dry turns left out */
{
  int k = snprintf(b, n, "dry49: sea builder calls %ld, returned at entry %ld; near sheet blocks left out %ld; name misses %ld; acts skipped:", dry_sea_all, dry_sea_n, dry_sheet_n, dry_name_miss);
  for (int i = 0; i < DRY_N && k < n - 40; i++) if (dry_n[i]) k += snprintf(b + k, n - k, " %s %ld", dry_tab[i].name, dry_n[i]);
  if (k < n - 2) { b[k++] = '\n'; b[k] = 0; }
  return k;
}
#endif
