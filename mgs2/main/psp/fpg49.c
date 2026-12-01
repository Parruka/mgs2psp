/* fpg49.c - gl49 (2026-11-30; attic/gl49/state.md): the FREEZE GUARDS of nfs_psp_study.md section 2 and the DRY-DECK turns' wraps, in
   ONE unit linked after gl48's objects by --wrap (psp.sh XLD, build_gl49/rl49.sh), so gl48's code keeps its order and its addresses.
   Built without -ffunction-sections, with -mno-check-zero-division; no profile.  Nothing here writes flash or a hardware register: the
   only register it writes is the FPU's control word FCR31 (ctc1) of the thread it runs in.
   a. sceKernelCreateThread: every thread the program creates (crt0's main thread too) starts in fpg_tramp, which clears FCR31 bits 7-17
      (the exception enables and the cause; the kernel's default for a new thread is 0x00000e00: overflow, divide-by-zero and invalid on)
      and keeps the rounding, flush-to-zero, condition and flag bits; then the thread's own entry runs (main() then sets 0x01000001 as
      before).  The flags (bits 2-6: I inexact, U underflow, O overflow, Z divide by zero, V invalid) are sampled in each thread at its
      blocking calls (sceKernelDelayThread, WaitSema, SleepThread, SleepThreadCB wraps; the thread by its stack range) and, for the main
      thread, before each window's log commit (host_vb_end wrap): log.txt gets a 'fpu49' line whenever a thread raises a flag it had not
      raised since the last line (so a run that freezes keeps them), and the table at the end (wit_report wrap).  The main thread and
      me_pic are only read (the runtime's VU code reads and clears the overflow flag itself: runtime/vu0.h VU_MO_); in every other thread
      a sample that finds flags counts each one and clears them (with the enables off, no trap).
   b. libgcc's __udivdi3 / __umoddi3 (the 64-bit divisions; libgcc's code has 'break 7' for a zero divisor): wrapped, a zero divisor
      counted (the first callers kept) and answered with all ones / the dividend, no trap; 'div49' lines as the fpu49 ones.  (__divdi3 and
      __moddi3 have no caller in the program and are not linked.)  Our objects' own division checks: build_gl49/tools/nobrk49.py.
   c. The end test (MGS2_ENDTEST=1): at the end screen's first pad read (main_psp.c finish, after summary() and the last log commit; no
      button), after the black box's last record (bb_exit: its file closed): a helper thread with the Z and V enables on divides 0.0f by
      0.0f (Cause 15, FPU), then, if crash catcher 3b took that one and saved it, a second helper runs 'break 7' (Cause 9, breakpoint).
      endtest.txt says for each whether 3b took it (mgs2_exc_taken, the record's Cause and EPC against the helper's instruction, the
      helper's state).  Only with MGS2_EXC=3 and the system's sleep found (crash catcher 3b on; never on the emulator, where it is off).
      If 3b does not take an exception, the PSP may stop at the end screen: every file is closed by then.
   d. The pokes past boot.c ee_poke's 8: MGS2_POKE entries 9..32, applied at the same point of the vblank hook (after the state hash,
      host_vb_end is the hook's next call) with ee_poke's log line.
   e. boot/dry49.h: the dry turns (rt_half_skip, fx_thin_scan, the sea builder P13bf78); a 'dry49 turn' line in log.txt for each turn
      in which a dry counter moved (the acts skipped, the sea builder's calls and returns, the near sheet blocks left out). */
#include <pspkernel.h>
#include <pspctrl.h>
#include <pspdebug.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include "../boot/dry49.h"

char *mgs2_getenv(const char *k);          /* psp/main_psp.c */
extern volatile long me_mix_last_vb;       /* psp/gl1_glue.c: the hook's vblank */
extern volatile uint32_t mgs2_exc_taken, mgs2_exc_sleep[3];   /* psp/exc3b.c */
typedef struct { uint32_t r[32], status, lo, hi, badvaddr, cause, epc, k_epc, k_status, k_cause, k15, k16, k13, ic; } Fpg49ExcRegs;   /* exc3b.c ExcRegs */
extern Fpg49ExcRegs mgs2_exc_regs;
void bb_exit(void);                        /* psp/bbox.c */

static inline uint32_t fcr_get(void) { uint32_t r; __asm__ volatile("cfc1 %0, $31" : "=r"(r) :: "memory"); return r; }
static inline void fcr_set(uint32_t r) { __asm__ volatile("ctc1 %0, $31\n\tnop\n\tnop" :: "r"(r) : "memory"); }
static inline uint32_t sp_get(void) { uint32_t r; __asm__ volatile("move %0, $sp" : "=r"(r)); return r; }
#define FPG_FLAGS 0x0000007cu              /* I U O Z V */
#define FPG_OFF 0x0003ff80u                /* the enables (7-11) and the cause (12-17) */

/* ---- a. the threads ---- */
#define FPG_N 24
typedef struct {
  char nm[32]; SceKernelThreadEntry entry; SceUID th; uint32_t lo, hi, fcr0, fcr1, sticky, shown, samples; uint32_t cnt[5]; long first[5];
  int ro, state;                           /* ro: read only (main, me_pic); state 0 made, 1 running, 2 returned */
} FpgSlot;
static FpgSlot fpg_s[FPG_N];
static volatile int fpg_n, fpg_shown_n, fpg_lost, fpg_main = -1;
static volatile int fpg_changed;
static const char fpg_let[5] = { 'I', 'U', 'O', 'Z', 'V' };
static void fpg_take(FpgSlot *s)           /* in the slot's own thread */
{
  uint32_t f = fcr_get(), fl = f & FPG_FLAGS; int b;
  s->samples++;
  if (!fl) return;
  if (s->ro) {                             /* counted once per sample that finds it set (they stay set), never cleared */
    for (b = 0; b < 5; b++) if (fl & (4u << b)) { if (!s->cnt[b]++) s->first[b] = me_mix_last_vb; }
    if (fl & ~s->sticky) { s->sticky |= fl; fpg_changed = 1; }
    return;
  }
  for (b = 0; b < 5; b++) if (fl & (4u << b)) { if (!s->cnt[b]++) s->first[b] = me_mix_last_vb; }
  s->sticky |= fl; fpg_changed = 1;
  fcr_set(f & ~(FPG_FLAGS | FPG_OFF));   /* (the enables are off already: clearing them again is the same word) */
}
static FpgSlot *fpg_find_sp(uint32_t sp)
{
  int i, n = fpg_n;
  for (i = 0; i < n; i++) if (sp >= fpg_s[i].lo && sp < fpg_s[i].hi && fpg_s[i].state == 1) return &fpg_s[i];
  return 0;
}
static inline void fpg_here(void) { FpgSlot *s = fpg_find_sp(sp_get()); if (s) fpg_take(s); }
int __real_sceKernelDelayThread(SceUInt us);
static int fpg_tramp(SceSize args, void *argp)
{
  SceUID me = sceKernelGetThreadId(); FpgSlot *s = 0; int i, k, r; uint32_t f = fcr_get(), g = f & ~FPG_OFF;
  if (g != f) fcr_set(g);                  /* first: no enable is on while anything else runs in this thread */
  for (k = 0; k < 100 && !s; k++) { for (i = 0; i < fpg_n; i++) if (fpg_s[i].th == me) { s = &fpg_s[i]; break; } if (!s) __real_sceKernelDelayThread(1000); }
  if (!s) { fpg_lost++; return 0; }        /* (not seen: the creator stores the id before it can start the thread) */
  s->fcr0 = f; s->fcr1 = g; s->state = 1;
  r = s->entry(args, argp);
  fpg_take(s); s->state = 2; fpg_changed = 1;
  return r;
}
SceUID __real_sceKernelCreateThread(const char *name, SceKernelThreadEntry entry, int prio, int stack, SceUInt attr, SceKernelThreadOptParam *opt);
SceUID __wrap_sceKernelCreateThread(const char *name, SceKernelThreadEntry entry, int prio, int stack, SceUInt attr, SceKernelThreadOptParam *opt)
{
  int i = fpg_n; SceUID th; FpgSlot *s;
  if (i >= FPG_N || !entry) { fpg_lost++; return __real_sceKernelCreateThread(name, entry, prio, stack, attr, opt); }
  s = &fpg_s[i]; memset(s, 0, sizeof *s);
  if (name) { int k; for (k = 0; k < 31 && name[k]; k++) s->nm[k] = name[k]; s->nm[k] = 0; }
  s->entry = entry; s->th = -1;
  s->ro = i == 0 || !strcmp(s->nm, "me_pic");   /* slot 0: crt0's main thread (the game's) */
  fpg_n = i + 1;
  th = __real_sceKernelCreateThread(name, fpg_tramp, prio, stack, attr, opt);
  if (th < 0) { if (fpg_n == i + 1) fpg_n = i; return th; }
  { SceKernelThreadInfo ti; memset(&ti, 0, sizeof ti); ti.size = sizeof ti;
    if (sceKernelReferThreadStatus(th, &ti) >= 0) { s->lo = (uint32_t)ti.stack; s->hi = s->lo + (uint32_t)ti.stackSize; } }
  s->th = th;
  return th;
}
int __wrap_sceKernelDelayThread(SceUInt us) { fpg_here(); return __real_sceKernelDelayThread(us); }
int __real_sceKernelWaitSema(SceUID id, int n, SceUInt *to);
int __wrap_sceKernelWaitSema(SceUID id, int n, SceUInt *to) { fpg_here(); return __real_sceKernelWaitSema(id, n, to); }
int __real_sceKernelSleepThread(void);
int __wrap_sceKernelSleepThread(void) { fpg_here(); return __real_sceKernelSleepThread(); }
int __real_sceKernelSleepThreadCB(void);
int __wrap_sceKernelSleepThreadCB(void) { fpg_here(); return __real_sceKernelSleepThreadCB(); }

/* ---- b. libgcc's 64-bit divisions ---- */
static volatile uint32_t div_n[2], div_ra[2][4]; static volatile long div_first[2]; static uint32_t div_shown[2];
static void div_zero(int k, uint32_t ra)
{
  int i;
  if (!div_n[k]++) div_first[k] = me_mix_last_vb;
  for (i = 0; i < 4; i++) { if (div_ra[k][i] == ra) break; if (!div_ra[k][i]) { div_ra[k][i] = ra; break; } }
}
unsigned long long __real___udivdi3(unsigned long long a, unsigned long long b);
unsigned long long __wrap___udivdi3(unsigned long long a, unsigned long long b)
{
  if (__builtin_expect(b == 0, 0)) { div_zero(0, (uint32_t)__builtin_return_address(0)); return ~0ull; }
  return __real___udivdi3(a, b);
}
unsigned long long __real___umoddi3(unsigned long long a, unsigned long long b);
unsigned long long __wrap___umoddi3(unsigned long long a, unsigned long long b)
{
  if (__builtin_expect(b == 0, 0)) { div_zero(1, (uint32_t)__builtin_return_address(0)); return a; }
  return __real___umoddi3(a, b);
}

/* ---- the window's lines (main thread, the hook of the vblank before each window's commit) and the end table ---- */
static int fpg_flags(char *p, int n, const FpgSlot *s)
{
  int k = 0, b;
  for (b = 0; b < 5 && k < n - 24; b++) if (s->cnt[b]) k += snprintf(p + k, n - k, " %c%u@%ld", fpg_let[b], (unsigned)s->cnt[b], s->first[b]);
  return k;
}
static void fpg_window(long vb)
{
  char l[480]; int i, k, n = fpg_n;
  if (fpg_main < 0) { SceUID me = sceKernelGetThreadId(); for (i = 0; i < n; i++) if (fpg_s[i].th == me) fpg_main = i; }
  if (fpg_main >= 0) fpg_take(&fpg_s[fpg_main]);
  if (n != fpg_shown_n) {                  /* threads made since the last line: their FCR31 at the start and after the guard */
    k = snprintf(l, sizeof l, "fpu49 vb %ld: threads %d (FCR31 at start > after the guard):", vb, n);
    for (i = fpg_shown_n; i < n; i++) {
      if (k > (int)sizeof l - 64) { fprintf(stderr, "%s\n", l); k = snprintf(l, sizeof l, "fpu49 vb %ld: threads (more):", vb); }
      k += snprintf(l + k, sizeof l - k, " %s %08x>%08x%s", fpg_s[i].nm, (unsigned)fpg_s[i].fcr0, (unsigned)fpg_s[i].fcr1, fpg_s[i].state ? "" : " (not started)");
    }
    fprintf(stderr, "%s\n", l); fpg_shown_n = n;
  }
  if (fpg_changed) {
    fpg_changed = 0; k = snprintf(l, sizeof l, "fpu49 vb %ld: flags (count, @ first vb; '!' = new since the last line):", vb);
    for (i = 0; i < n; i++) { FpgSlot *s = &fpg_s[i];
      if (!s->sticky) continue;
      if (k > (int)sizeof l - 96) { fprintf(stderr, "%s\n", l); k = snprintf(l, sizeof l, "fpu49 vb %ld: flags (more):", vb); }
      k += snprintf(l + k, sizeof l - k, " %s%s%s", s->nm, s->sticky != s->shown ? "!" : "", s->state == 2 ? " (returned)" : "");
      k += fpg_flags(l + k, sizeof l - k, s); s->shown = s->sticky; if (k < (int)sizeof l - 2) l[k++] = ';', l[k] = 0;
    }
    fprintf(stderr, "%s\n", l);
  }
  if (div_n[0] != div_shown[0] || div_n[1] != div_shown[1]) {
    div_shown[0] = div_n[0]; div_shown[1] = div_n[1];
    fprintf(stderr, "div49 vb %ld: zero divisors: __udivdi3 %u (first vb %ld; callers %08x %08x %08x %08x), __umoddi3 %u (first vb %ld; callers %08x %08x %08x %08x)\n",
            vb, (unsigned)div_n[0], div_first[0], (unsigned)div_ra[0][0], (unsigned)div_ra[0][1], (unsigned)div_ra[0][2], (unsigned)div_ra[0][3],
            (unsigned)div_n[1], div_first[1], (unsigned)div_ra[1][0], (unsigned)div_ra[1][1], (unsigned)div_ra[1][2], (unsigned)div_ra[1][3]);
  }
}
/* ---- d. pokes 9..32 ---- */
#define PK_N 32
static int pk_n = -1, pk_here; static long pk_vb[PK_N]; static unsigned pk_ad[PK_N], pk_wd[PK_N];
static void fpg_pokes(long vb)
{
  int i;
  if (pk_n < 0) { const char *e = mgs2_getenv("MGS2_POKE"); pk_n = 0;
    while (e && pk_n < PK_N && sscanf(e, "%ld:%x:%x", &pk_vb[pk_n], &pk_ad[pk_n], &pk_wd[pk_n]) == 3) { pk_n++; e = strchr(e, ','); if (e) e++; } }
  for (i = 8; i < pk_n; i++) if (vb == pk_vb[i]) {   /* (entries 1..8: boot.c ee_poke, just before this call) */
    uint32_t w = pk_wd[i]; memcpy(g_mem + (pk_ad[i] & ((1u << 25) - 1)), &w, 4); pk_here++;
    fprintf(stderr, "poke: vb %ld %08x = %08x\n", vb, pk_ad[i], pk_wd[i]); }
}
/* ---- the dry turns' counters by turn: at the hook of vb 100k + 1 (before that vblank's step, after opt_window set the next turn's word)
   the steps of the turn vb 100k - 99 .. 100k are all counted; a line only for a turn in which a dry counter moved ---- */
static long dt_n, dt_sea, dt_all, dt_sheet;
static void dry_turn(long vb)
{
  long n = 0; int i;
  for (i = 0; i < DRY_N; i++) n += dry_n[i];
  if (n != dt_n || dry_sea_n != dt_sea || dry_sheet_n != dt_sheet)
    fprintf(stderr, "dry49 turn vb %ld-%ld: acts skipped %ld, sea builder calls %ld (returned at entry %ld), near sheet blocks left out %ld\n",
            vb - 100, vb - 1, n - dt_n, dry_sea_all - dt_all, dry_sea_n - dt_sea, dry_sheet_n - dt_sheet);
  dt_n = n; dt_sea = dry_sea_n; dt_all = dry_sea_all; dt_sheet = dry_sheet_n;
}
void __real_host_vb_end(void);
void __wrap_host_vb_end(void)              /* boot.c k_vblank_hook, after state_hash, ee_dump and ee_poke (the step is timed from the real one) */
{
  long vb = me_mix_last_vb;
  fpg_pokes(vb);
  if ((vb + 1) % 100 == 0) fpg_window(vb);   /* main_psp.c's window (g_win 100) commits at the next vblank's hook */
  if (vb % 100 == 1 && vb > 100) dry_turn(vb);
  __real_host_vb_end();
}

/* ---- c. the end test ---- */
static char et_path[256]; static volatile int et_ending, et_done, et_k;
static volatile uint32_t et_before, et_after, et_ran; static volatile float et_sink;
void fpg49_et_fpe_pc(void), fpg49_et_brk_pc(void);   /* the helpers' instructions (labels) */
static void et_line(const char *s, int trunc)
{
  SceUID f;
  if (!et_path[0]) return;
  if ((f = sceIoOpen(et_path, PSP_O_WRONLY | PSP_O_CREAT | (trunc ? PSP_O_TRUNC : PSP_O_APPEND), 0777)) >= 0) { sceIoWrite(f, s, strlen(s)); sceIoClose(f); }
}
void __real_bb_start(const char *dir);
void __wrap_bb_start(const char *dir)      /* main_psp.c, after mgs2.cfg is read: the run's folder */
{
  const char *e = mgs2_getenv("MGS2_ENDTEST"); char l[200];
  snprintf(et_path, sizeof et_path, "%sendtest.txt", dir);
  snprintf(l, sizeof l, "gl49 end test (MGS2_ENDTEST %s): not run: the run has not reached its end screen\n", e ? e : "not set");
  et_line(l, 1);
  __real_bb_start(dir);
}
void __real_wit_end(void);
void __wrap_wit_end(void) { et_ending = 1; __real_wit_end(); }   /* main_psp.c finish's first call */
static int et_fpe(SceSize a, void *b)
{
  uint32_t f = fcr_get(); float r; (void)a; (void)b;
  et_before = f; fcr_set((f & ~(FPG_FLAGS | FPG_OFF)) | 0x00000c00u);   /* the Z and V enables on */
  et_ran = 1;
  __asm__ volatile(".set push\n\t.set noreorder\n\tmtc1 $0, $f0\n\tmtc1 $0, $f1\n\tnop\n\tnop\n\t.global fpg49_et_fpe_pc\nfpg49_et_fpe_pc:\n\t"
                   "div.s %0, $f0, $f1\n\tnop\n\tnop\n\t.set pop" : "=f"(r) : : "$f0", "$f1", "memory");
  et_sink = r; et_after = fcr_get(); et_ran = 2;
  return 0;
}
static int et_brk(SceSize a, void *b)
{
  (void)a; (void)b; et_ran = 1;
  __asm__ volatile(".set push\n\t.set noreorder\n\t.global fpg49_et_brk_pc\nfpg49_et_brk_pc:\n\tbreak 7\n\tnop\n\t.set pop" ::: "memory");
  et_ran = 2;
  return 0;
}
static int et_one(int k)                   /* 1: 3b took it and the writer saved it */
{
  const char *what = k == 1 ? "test 1, FPU 0.0f / 0.0f with the invalid enable on (Cause 15)" : "test 2, 'break 7' (Cause 9)";
  uint32_t pc = (uint32_t)(k == 1 ? fpg49_et_fpe_pc : fpg49_et_brk_pc); char l[400]; SceUID th; int i, st = -1, took = 0, saved = 0;
  SceKernelThreadInfo ti;
  et_ran = 0; et_k = k;
  th = __real_sceKernelCreateThread(k == 1 ? "et49_fpe" : "et49_brk", k == 1 ? et_fpe : et_brk, 0x20, 0x1000, 0, 0);
  if (th < 0 || sceKernelStartThread(th, 0, 0) < 0) { snprintf(l, sizeof l, "%s: helper thread NOT started (%08x)\n", what, (unsigned)th); et_line(l, 0); return 0; }
  for (i = 0; i < 200 && !mgs2_exc_taken && et_ran != 2; i++) __real_sceKernelDelayThread(50000);   /* up to 10 s */
  took = mgs2_exc_taken != 0;
  for (i = 0; took && i < 100; i++) {      /* the writer (every 0.2 s) saves the record, then suspends the stopped thread: up to 10 s */
    memset(&ti, 0, sizeof ti); ti.size = sizeof ti;
    if (sceKernelReferThreadStatus(th, &ti) >= 0 && (ti.status & PSP_THREAD_SUSPEND)) { saved = 1; break; }
    __real_sceKernelDelayThread(100000);
  }
  if (saved) __real_sceKernelDelayThread(1000000);   /* (the writer's battery.txt line after the suspension) */
  memset(&ti, 0, sizeof ti); ti.size = sizeof ti; if (sceKernelReferThreadStatus(th, &ti) >= 0) st = ti.status;
  if (took)
    snprintf(l, sizeof l, "%s: crash catcher 3b TOOK it: Cause code %u (%s), EPC %08x (the helper's instruction %08x: %s), the helper %s (status %x), "
             "returns from the system's sleep %u\n", what, (unsigned)((mgs2_exc_regs.cause >> 2) & 31), ((mgs2_exc_regs.cause >> 2) & 31) == (k == 1 ? 15u : 9u) ? "as expected" : "NOT the expected one",
             (unsigned)mgs2_exc_regs.epc, (unsigned)pc, mgs2_exc_regs.epc == pc ? "the same" : "DIFFERENT", saved ? "suspended by the writer: the record is in crash.txt" : "NOT suspended in 10 s",
             (unsigned)st, (unsigned)mgs2_exc_sleep[1]);
  else if (et_ran == 2)
    snprintf(l, sizeof l, "%s: NO exception: the instruction went through (FCR31 before %08x, after %08x; helper status %x)\n", what, (unsigned)et_before, (unsigned)et_after, (unsigned)st);
  else
    snprintf(l, sizeof l, "%s: crash catcher 3b did NOT take it in 10 s, and the helper did not go on (status %x, wait type %x): something else took the exception\n",
             what, (unsigned)st, (unsigned)ti.waitType);
  et_line(l, 0);
  return took && saved;
}
static void end_test(void)
{
  const char *e = mgs2_getenv("MGS2_ENDTEST"), *x = mgs2_getenv("MGS2_EXC"); char l[320]; uint64_t t = (uint64_t)sceKernelGetSystemTimeWide() / 1000000;
  if (!e || atoi(e) != 1) { snprintf(l, sizeof l, "gl49 end test (MGS2_ENDTEST %s): off\n", e ? e : "not set"); et_line(l, 1); return; }
  if (!x || atoi(x) != 3 || !mgs2_exc_sleep[0]) {
    snprintf(l, sizeof l, "gl49 end test (MGS2_ENDTEST 1): skipped: crash catcher 3b is not on (MGS2_EXC %s, the system's sleep %08x: the emulator, or not found)\n",
             x ? x : "not set", (unsigned)mgs2_exc_sleep[0]); et_line(l, 1); return; }
  if (mgs2_exc_taken) { et_line("gl49 end test (MGS2_ENDTEST 1): skipped: the catcher already holds a record of this run (a second exception would stop the PSP)\n", 1); return; }
  bb_exit();                               /* the black box's last record (EX), its file closed (gl1_glue.c's exit call is then a no-op) */
  snprintf(l, sizeof l, "gl49 end test (MGS2_ENDTEST 1): started %lu s after power-on at the end screen (vb %ld), no button; log.txt was written before it, the black box "
           "closed; crash catcher 3b on (the system's sleep %08x)\n", (unsigned long)t, me_mix_last_vb, (unsigned)mgs2_exc_sleep[0]);
  et_line(l, 1);
  pspDebugScreenPrintf("\nEnd test (planned, about 30 s): two deliberate exceptions for the crash catcher. Red records follow; do nothing.\n");
  if (et_one(1)) { mgs2_exc_taken = 0; et_one(2); }   /* (the handler takes a second one only when re-armed: the first record is saved by then) */
  else et_line("test 2 not run (test 1 was not taken and saved)\n", 0);
  snprintf(l, sizeof l, "gl49 end test: done %lu s after power-on\n", (unsigned long)((uint64_t)sceKernelGetSystemTimeWide() / 1000000)); et_line(l, 0);
  et_k = 0;
  pspDebugScreenSetTextColor(0xff40ff40); pspDebugScreenPrintf("\nEnd test done (endtest.txt). Press X to exit.\n"); pspDebugScreenSetTextColor(0xffffffff);
}
int __real_sceCtrlReadBufferPositive(SceCtrlData *p, int n);
int __wrap_sceCtrlReadBufferPositive(SceCtrlData *p, int n)
{
  if (et_ending && !et_done) { et_done = 1; end_test(); }   /* the end screen's first read (main_psp.c finish) */
  return __real_sceCtrlReadBufferPositive(p, n);
}
void __real_mgs2_exc_screen(void);
void __wrap_mgs2_exc_screen(void)          /* psp/exc3b.S, in the exception (interrupts off): the record first, then a green note in a test */
{
  static const char n1[] = "\ngl49 END TEST 1 of 2 (planned, not a crash): the FPU exception above is the test's. The PSP goes on by itself.\n";
  static const char n2[] = "\ngl49 END TEST 2 of 2 (planned, not a crash): the breakpoint above is the test's. Then press X to exit.\n";
  __real_mgs2_exc_screen();
  if (et_k) { pspDebugScreenSetTextColor(0xff40ff40); if (et_k == 1) pspDebugScreenPrintData(n1, sizeof n1 - 1); else pspDebugScreenPrintData(n2, sizeof n2 - 1);
              pspDebugScreenSetTextColor(0xffffffff); }
}

/* ---- the end table (main_psp.c summary) ---- */
void __real_wit_report(void (*o)(const char *, ...));
void __wrap_wit_report(void (*o)(const char *, ...))
{
  char l[480]; int i, n = fpg_n;
  __real_wit_report(o);
  if (fpg_main >= 0) fpg_take(&fpg_s[fpg_main]);
  o("fpu49 at the end: %d threads made through the guard (%d not tracked); FCR31 bits 2-6 (I U O Z V) per thread: count of samples that found "
    "the flag (the main thread and me_pic: samples it stayed set in; the others: raised since the last sample), @ the first vblank\n", n, fpg_lost);
  for (i = 0; i < n; i++) { const FpgSlot *s = &fpg_s[i]; int k;
    k = snprintf(l, sizeof l, "fpu49   %-12s %08x FCR31 %08x > %08x, %s, %u samples, flags %s", s->nm, (unsigned)s->th, (unsigned)s->fcr0, (unsigned)s->fcr1,
                 s->state == 2 ? "returned" : s->state == 1 ? "running" : "not started", (unsigned)s->samples, s->sticky ? "" : "none");
    fpg_flags(l + k, sizeof l - k, s); o("%s\n", l); }
  o("div49 at the end: zero divisors: __udivdi3 %u (first vb %ld; callers %08x %08x %08x %08x), __umoddi3 %u (first vb %ld; callers %08x %08x %08x %08x)\n",
    (unsigned)div_n[0], div_first[0], (unsigned)div_ra[0][0], (unsigned)div_ra[0][1], (unsigned)div_ra[0][2], (unsigned)div_ra[0][3],
    (unsigned)div_n[1], div_first[1], (unsigned)div_ra[1][0], (unsigned)div_ra[1][1], (unsigned)div_ra[1][2], (unsigned)div_ra[1][3]);
  dry_report(l, sizeof l); o("%s", l);
  o("poke49: MGS2_POKE entries %d (1-8 by boot.c ee_poke, the rest here), applied here %d\n", pk_n < 0 ? 0 : pk_n, pk_here);
  { const char *e = mgs2_getenv("MGS2_ENDTEST");
    o("gl49 end test (MGS2_ENDTEST %s): %s\n", e ? e : "not set", e && atoi(e) == 1 ? "runs at the end screen after these lines, before 'Press X' (no button): endtest.txt" : "off"); }
}
