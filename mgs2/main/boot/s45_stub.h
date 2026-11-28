/* s45_stub.h: gl45 cut 3, S (MGS2_OPT2 bits 26, 27; pipeline_anatomy_2026-11-27.md section 5, cut 3; attic/gl45): on a reduced (unshown)
   pipeline call two leaf functions whose only product is packets nobody sends return at entry (boot/dg_lite.h GEN_S45, in the
   functions' own FN_ENTER; one text for the PSP and the x86 twin, included by boot.c and boot_x86.c).  rt_s45(k): 1 = skipped.
     k 0  StoreMatrixObjs 0x120860 (OPT2_S45_SM): returns at once.
     k 1  the sea's builder 0x13bf78 (OPT2_S45_SEA): returns at once.
   (A third leaf, DG_WritePrimPacks 0x12d910, was dropped: its caller sends what the leaf leaves in the scratchpad.)
   The pipeline's call runs with the game's clock stopped (rt_dg_call: OPT_ZT, the time set back at its end), so a skipped function's
   polls take no game time and none is added.  The proof is E5's (attic/gl45): on the x86 twin the pictures (digests, content), the sound
   state's hash and the game's random numbers and times are the same with the returns on, and every load the game makes outside the pipeline
   reads the same bytes but leftovers no code acts on.  g_s45_n: returns per function.
   Dev (the x86 twin, S45_DEV): MGS2_S45_POISON=1 fills, at each return here, every register the skipped function (or a function it
   calls) could have written and does not restore (its translation's write-back list: 0x120860 r1, r4-r15, r25, f1, f2; 0x13bf78 r1, r2,
   r6-r15, f0-f2) with a marker: a run that still gives the same pictures and state shows no caller uses what the function leaves in a
   register.  MGS2_S45_POISON=2: every caller-saved register (r1-r15, r24, r25, their upper halves, HI/LO, f0-f19), also those the
   function never writes (a caller written by hand may keep a value there across the call: a difference in that mode proves nothing). */
#ifndef S45_STUB_H
#define S45_STUB_H
long g_s45_n[2];
typedef char s45_bits_fit[(OPT2_S45_SM == 0x04000000u && OPT2_S45_SEA == 0x08000000u) ? 1 : -1];   /* dg_lite.h's literal */
int rt_s45(int k)
{
#ifdef S45_DEV
  static int poison = -1;
  if (poison < 0) { const char *e = getenv("MGS2_S45_POISON"); poison = e ? atoi(e) : 0; }
  if (poison) {
    int i; union { uint32_t u; float f; } m; const int64_t z = (int64_t)0x5a5a5a5a5a5a5a5aull; m.u = 0x7fc5a5a5u;
    if (poison == 2) {
      for (i = 1; i < 26; i++) if (i < 16 || i > 23) { R[i] = z; RH[i] = z; }
      HI = LO = HI1 = LO1 = z;
      for (i = 0; i < 20; i++) F[i] = m.f;
    } else if (k == 0) {
      R[1] = z; for (i = 4; i < 16; i++) R[i] = z; R[25] = z; F[1] = F[2] = m.f;
    } else {
      R[1] = R[2] = z; for (i = 6; i < 16; i++) R[i] = z; F[0] = F[1] = F[2] = m.f;
    }
  }
#endif
  g_s45_n[k]++;
  return 1;
}
#endif
