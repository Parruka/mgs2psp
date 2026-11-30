#!/bin/sh
# pgo_a50.sh (gl50: build_gl45/pgo_a45.sh with build_gl50 and the gl50 tree; a FRESH profile: gl46-gl49 were compiled with gl45's profile
# through ns4x.sh; gl50 trains its own, compiled from build_gl50/m's paths (m/build_mg links to build_gl50/m), so no namespace trick).
# The training cfg and its references stay gl45's (build_gl45/cfg/mgs2_gl45pgo.cfg, hashref_gl45pgo.txt, hashref_gl45pgo0.txt; pgo.sh's
# defaults): its OPT2 words are e0... (bit 30 set): lever R is ON in every training turn (its code is profiled), MGS2_NAT_SPLIT=1 (the
# people timers' code too).  Each instrumented build links gl48's three xl_psp wraps and gl49's fpg49.o wraps (WR below, rl49.sh's W
# without the pads): gl49's guards are in every gl50 build.  ONE HEAVY JOB AT A TIME, nice 19.  Then the counts into build_gl50/gcda.
R=/home/claude/main/build_gl50; cd $R/m || exit 1
WR="-Wl,--wrap=xl_psp_vblank -Wl,--wrap=xl_psp_frame -Wl,--wrap=xl_psp_gl_end"
WR="$WR -Wl,--wrap=sceKernelCreateThread,--wrap=sceKernelDelayThread,--wrap=sceKernelWaitSema,--wrap=sceKernelSleepThread,--wrap=sceKernelSleepThreadCB"
WR="$WR -Wl,--wrap=__udivdi3,--wrap=__umoddi3,--wrap=host_vb_end,--wrap=rt_half_skip,--wrap=fx_thin_scan,--wrap=wit_report,--wrap=wit_end"
WR="$WR -Wl,--wrap=bb_start,--wrap=sceCtrlReadBufferPositive,--wrap=mgs2_exc_screen"
bld() { # <tag> <PGO_ELF or empty> <PGO_STAGE or empty>
  [ -e $R/g_$1 ] && { echo "pgo_a50.sh: $R/g_$1 exists"; exit 1; }
  env PSPD=$R/g_$1 PGO=gen XLD="$WR" ${2:+PGO_ELF=$2} ${3:+PGO_STAGE=$3} nice -n 19 sh scripts/psp.sh > $R/g_$1.out 2>&1; r=$?; echo "g_$1 rc $r $(date -u +%H:%M:%S)"
  [ $r = 0 ] || exit 1; ( cd $R/g_$1 && md5sum EBOOT.PBP ovl_*.bin ) > $R/g_$1.md5
  echo "g_$1: wraps $(psp-nm $R/g_$1/MGS2T.elf | grep -c ' __wrap_'), undefined __wrap_/__real_ $(psp-nm -u $R/g_$1/MGS2T.elf | grep -c '__wrap_\|__real_')"; }
trn() { t=$1; shift; nice -n 19 sh scripts/pgo.sh train $R/g_$t $t "$@" > $R/train_$t.out 2>&1; echo "train_$t rc $? $(date -u +%H:%M:%S)"; }
gd() { [ -d /home/claude/main/build_gl50/ms/$1/.ppsspp ] && rm -rf "/home/claude/main/build_gl50/ms/$1"; }   # the game folder (game data), looked at (a .ppsspp tree)
bld game game ""; trn game 15000 37790 37800 MGS2_ME_PIC=0 MGS2_GL_TEXKB=1024; gd game
bld rtb rtb "";   trn rtb 15000 37790 37800 MGS2_GL_TEXKB=1024; gd rtb
bld pic pic "";   trn pic 15000 37790 37800 MGS2_GL_TEXKB=1664; gd pic
bld w00a "" w00a; trn w00a 29100 31550 31600 MGS2_ME_PIC=0 MGS2_GL_TEXKB=256 MGS2_ME_PIC_GE2=0; gd w00a
bld w01a "" w01a; trn w01a 31600 37790 37800 MGS2_ME_PIC=0 MGS2_GL_TEXKB=256 MGS2_ME_PIC_GE2=0; gd w01a
for t in game rtb pic w00a w01a; do echo "== train_$t"; cat $R/train_$t.out | cut -c1-220; done
for t in game w00a w01a; do echo "== train_$t against hashref_gl45pgo0 (MGS2_ME_PIC=0: nothing native)"; python3 -I /home/claude/main/tools/refcmp.py --partial /home/claude/main/build_gl45/cfg/hashref_gl45pgo0.txt $R/pg/log_$t.txt | tail -n 2; done
for t in rtb pic; do echo "== train_$t against hashref_gl45pgo"; python3 -I /home/claude/main/tools/refcmp.py --partial /home/claude/main/build_gl45/cfg/hashref_gl45pgo.txt $R/pg/log_$t.txt | tail -n 2; done
mkdir -p $R/gcda && cp $R/pg/game/gen.gcda $R/pg/rtb/boot_rt.gcda $R/pg/rtb/gen_dispatch.gcda $R/pg/w00a/gen_s_w00a.gcda $R/pg/w01a/gen_s_w01a.gcda $R/gcda/ \
  && for f in $R/pg/pic/*.gcda; do case $(basename $f) in gen_dispatch.gcda) ;; *) cp $f $R/gcda/ ;; esac; done
( cd $R/gcda && md5sum *.gcda > md5.txt; ls | wc -l ); echo "pgo_a50.sh: done $(date -u +%H:%M:%S)"
