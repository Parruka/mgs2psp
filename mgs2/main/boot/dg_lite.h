/* The reduced draw pipeline (speed_notes §33): on a step that will not be shown, boot.c rt_dg_call sets g_dg_lite and these translated
   functions return at once (gen_pre.h FN_ENTER with GEN_LITE).  Each one is checked on x86 first: the shown steps' packets and the game
   state (without renderer-only memory) stay the same.  The test folds to 0 in every other function. */
#ifndef DG_LITE_H
#define DG_LITE_H
#if defined(DG_LITE_DYN) && !defined(__psp__)   /* dev (x86): the set comes from MGS2_LITE_FN=<hex>[,<hex>...] (boot.c rt_lite_fn; unset: 0x1214a0) */
int rt_lite_fn(uint32_t a);
#define GEN_LITE_FN(a) (g_dg_lite && rt_lite_fn(a))
#define GEN_S45(a) 0
#else
#define GEN_LITE_FN(a) ((a) == 0x1214a0u)   /* the per-group mesh packet builder (opaque and sorted meshes, re/mesh_packets.md §3) */
/* gl45 cut 3, S (boot/s45_stub.h rt_s45; runtime/host_time.h OPT2_S45_SM / _SEA = bits 26 / 27 of g_opt2, checked there): on a
   reduced call, with its bit on, StoreMatrixObjs 0x120860 and the sea's builder 0x13bf78 return at entry through rt_s45.  Folds to 0
   in every other function. */
extern uint32_t g_opt2; int rt_s45(int k);
#define GEN_S45_K(a) ((a) == 0x120860u ? 0 : (a) == 0x13bf78u ? 1 : -1)
#define GEN_S45(a) (GEN_S45_K(a) >= 0 && g_dg_lite && (g_opt2 & (0x04000000u << (GEN_S45_K(a) & 1))) && rt_s45(GEN_S45_K(a)))
#endif
#endif
