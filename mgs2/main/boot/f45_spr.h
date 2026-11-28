/* f45_spr.h: gl45 cut 1, F (MGS2_OPT2 bit 23, OPT2_F45; pipeline_anatomy_2026-11-27.md sections 4 and 5; attic/gl45): the runtime's fast
   path for the game's scratchpad DMA transfers.  One text for the PSP (boot.c) and the x86 twin (boot_x86.c), included after rt_store.

   The game's screen pass moves its data through the scratchpad with DMA channels 8 (fromSPR) and 9 (toSPR): for each transfer 7 register
   writes and 1 read.  Each write went rt_st32 -> rt_store -> mm_map + memcpy into the register page -> io_flush, which decodes the
   address again; a write of CHCR with its start bit went on to io_dma_start, written for all ten channels.  Here:
     - f45_st32: a 32-bit store to 0x1000d000 .. 0x1000e03f (the two channels' blocks, D_CTRL, D_STAT, D_PCR, D_SQWC), word aligned,
       with no register write pending or armed and the dev store count off, does at once what the general path ends with: the count
       g_vu_ext, the "seen" mark of the register page, the word in the register page (D_STAT through its write-1-to-clear / toggle
       shadow, as io_flush), and for CHCR 0x1000d000 / 0x1000d400 with bit 8 set the transfer;
     - f45_spr_start: the transfer in normal or interleave mode when io_dma_start's bulk branch would take it whole (OPT_SPR_BULK on,
       QWC not 0, the scratchpad side inside its 16 KB, the RAM side from 0x4000 without a wrap): the same runs of quadwords in the same
       order through the same copy (SPR_COPY, the ME guard before a write into RAM, the trace build's notes), MADR and SADR past the
       data, CHCR without its start bit, QWC 0, D_STAT's channel bit, and k_dmac_raise (the pending bit and the poll kick, unchanged:
       natives read k_poll_at, so the kick is part of what they see).  Every other case goes to io_dma_start: chain mode, a transfer the
       bulk branch would not take, each channel's first four transfers (their log lines) and the first transfer of each mode on each
       channel (the dev line of MGS2_SPR_LOG).
   Nothing the game can read differs: the register page, the scratchpad, RAM, the interrupt state and the virtual time are the general
   path's.  g_f45_n: stores taken here, transfers done here, transfers given to io_dma_start from here. */
#ifndef F45_SPR_H
#define F45_SPR_H
#ifndef DGT_PRE
#define DGT_PRE(a, n) ((void)0)
#endif
long g_f45_n[3];
static uint32_t f45_seen;   /* bit (channel - 8) * 16 + CHCR bits 2-5: that mode's first transfer went the general way */
static __attribute__((noinline)) void f45_spr_start(int ch)
{
  const uint32_t b = io_dma_base[ch], chcr = IO32(b), qwc = IO32(b + 0x20) & 0xffff, mode = (chcr >> 2) & 3;
  const uint32_t sbit = 1u << ((uint32_t)(ch - 8) * 16u + ((chcr >> 2) & 15u));
  uint32_t madr, sadr, sq, tq, sk, run, nrun, m0, span, m, q;
  if (io_dma_count[ch] < 4 || !(f45_seen & sbit) || mode == 1 || !(g_opt & OPT_SPR_BULK) || !qwc) goto general;
  madr = IO32(b + 0x10); sadr = IO32(b + 0x80) & 0x3ff0;
  if (sadr + 16 * qwc > 0x4000) goto general;
  sq = IO32(0xe030); tq = (sq >> 16) & 0xff; sk = sq & 0xff;
  if (mode == 2 && tq) { run = tq; nrun = (qwc + run - 1) / run; } else { run = qwc; nrun = 1; }
  m0 = madr & (GUEST_SIZE - 1) & ~15u; span = 16 * qwc + (nrun - 1) * 16 * sk;
  if (m0 < 0x4000 || m0 + span > GUEST_SIZE) goto general;
  io_dma_count[ch]++; g_f45_n[1]++;
  m = madr;
  for (q = 0; q < qwc; q += run) {
    const uint32_t nq = qwc - q < run ? qwc - q : run;
    uint8_t *mm = g_mem + (m & (GUEST_SIZE - 1) & ~15u), *ss = g_spr + sadr + 16 * q;
    if (ch == 8) { DGT_PRE((uint32_t)(mm - g_mem), 16 * nq); SPR_COPY(mm, ss, 16 * nq); } else SPR_COPY(ss, mm, 16 * nq);
#ifdef GUEST_SPR0
    if (ch == 8) DGT_COPY((uint32_t)(mm - g_mem), (uint32_t)(ss - g_mem), 16 * nq); else DGT_COPY((uint32_t)(ss - g_mem), (uint32_t)(mm - g_mem), 16 * nq);
#endif
    m += 16 * nq; if (q + nq < qwc) m += 16 * sk;
  }
  IO32(b + 0x10) = m; IO32(b + 0x80) = (sadr + 16 * qwc) & 0x3fff;
  IO32(b) = chcr & ~0x100u; IO32(b + 0x20) = 0;
  io_dstat |= 1u << ch; IO32(0xe010) = io_dstat;
  k_dmac_raise(ch);
  return;
general:
  f45_seen |= sbit; g_f45_n[2]++; io_dma_start(ch);
}
static inline int f45_st32(uint32_t a, uint32_t v)   /* 1: done here */
{
  const uint32_t p = a - 0x10000000u;
  if (p - 0xd000u >= 0x1040u || (a & 3u) || (g_io_pend | g_io_arm) || rt_mm_from >= 0) return 0;
  g_vu_ext++; g_io_seen[p >> 8] = 1; g_f45_n[0]++;
  if (p == 0xe010u) { io_dstat = (io_dstat & ~(v & 0x3ffu)) ^ (v & 0x3ff0000u); IO32(p) = io_dstat; return 1; }
  IO32(p) = v;
  if ((p & ~0x400u) == 0xd000u && (v & 0x100u)) f45_spr_start(8 + (int)((p >> 10) & 1u));
  return 1;
}
#endif
