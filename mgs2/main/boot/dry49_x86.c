/* dry49_x86.c - gl49: the x86 twin's copy of the dry turns' wraps (boot/dry49.h; linked with -Wl,--wrap=rt_half_skip,--wrap=fx_thin_scan
   and gen.o's P13bf78 made weak, build_gl49/tw49.sh), as the PSP's psp/fpg49.c includes them; at exit the counters' line on stderr */
#include "dry49.h"
long dry49_x86_report(char *b, int n) { return dry_report(b, n); }
__attribute__((destructor)) static void dry49_x86_end(void) { char b[1024]; dry_report(b, sizeof b); fputs(b, stderr); }
