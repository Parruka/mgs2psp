#!/bin/sh
# rt50a.sh (gl50: build_gl45/rt45a.sh with build_gl50; the same training cfg and windows as gl45, so rt50b.sh's merge is gl45's; ONE
# HEAVY JOB AT A TIME under nice 19):
#  1. the use build u (PGO=use with build_gl50/gcda, the wraps WR of pgo_a50.sh), pgochk;
#  2. traces of u (PPSSPPHeadless_fcr) with the TRAINING cfg (build_gl45/cfg/mgs2_gl45pgo.cfg), windows ascending:
#     t0 16,001 17,501 (test) 26,801 27,101 29,001 29,101 29,201 29,601; t1 31,901 .. 37,151 (build_gl45/cfg/mgs2_gl45trc_t1.cfg);
#     t2 16,101 26,901 29,701 29,801 30,401 30,501 30,801 30,901;
#  3. t3: gl38's guard cfg (build_gl45/cfg_emu/mgs2_m37_rc0_g45off.cfg), two 5-vblank windows inside each model window;
#  4. the model of u on the four 80-vblank guard windows: the caps of the search (rt50b.sh).
R=/home/claude/main/build_gl50; cd $R/m || exit 1; export PATH=/home/claude/pspsdk/pspdev/bin:$PATH
WR="-Wl,--wrap=xl_psp_vblank -Wl,--wrap=xl_psp_frame -Wl,--wrap=xl_psp_gl_end"
WR="$WR -Wl,--wrap=sceKernelCreateThread,--wrap=sceKernelDelayThread,--wrap=sceKernelWaitSema,--wrap=sceKernelSleepThread,--wrap=sceKernelSleepThreadCB"
WR="$WR -Wl,--wrap=__udivdi3,--wrap=__umoddi3,--wrap=host_vb_end,--wrap=rt_half_skip,--wrap=fx_thin_scan,--wrap=wit_report,--wrap=wit_end"
WR="$WR -Wl,--wrap=bb_start,--wrap=sceCtrlReadBufferPositive,--wrap=mgs2_exc_screen"
for d in u ord; do [ -e $R/$d ] && { echo "rt50a.sh: $R/$d exists: move it aside first"; exit 1; }; done
for f in t0 t1 t2 t3; do [ -e $R/lay/$f.it ] && { echo "rt50a.sh: $R/lay/$f.it exists: move lay aside"; exit 1; }; done
nice -n 19 env PSPD=$R/u PGO=use GCDA=$R/gcda XLD="$WR" sh scripts/psp.sh > $R/u.out 2>&1; r=$?; echo "u rc $r $(date -u +%H:%M:%S)"; [ $r = 0 ] || exit 1
echo "u: wraps $(psp-nm $R/u/MGS2T.elf | grep -c ' __wrap_'), undefined __wrap_/__real_ $(psp-nm -u $R/u/MGS2T.elf | grep -c '__wrap_\|__real_')"
nice -n 19 sh scripts/pgochk.sh $R/u $R/pgochk_u > $R/pgochk_u.out 2>&1; echo "pgochk rc $? $(date -u +%H:%M:%S)"; tail -n 3 $R/pgochk_u.out | cut -c1-200
T=/home/claude/main/build_gl45/cfg/mgs2_gl45pgo.cfg; G=/home/claude/main/build_gl45/cfg_emu/mgs2_m37_rc0_g45off.cfg; H38=/home/claude/main/build_gl41/cfg/hashref_gl38.txt
gd() { [ -d /home/claude/main/build_gl50/ms/$1/.ppsspp ] && rm -rf "/home/claude/main/build_gl50/ms/$1"; }   # the game folder (game data), looked at (a .ppsspp tree)
TCFG=$T nice -n 19 sh scripts/pgo.sh trace $R/u t0 16001 17501 26801 27101 29001 29101 29201 29601 > $R/trace_t0.out 2>&1; echo "t0 rc $? $(date -u +%H:%M:%S)"; gd t0
TCFG=/home/claude/main/build_gl45/cfg/mgs2_gl45trc_t1.cfg nice -n 19 sh scripts/pgo.sh trace $R/u t1 31901 32651 33401 34151 34901 35651 36401 37151 > $R/trace_t1.out 2>&1; echo "t1 rc $? $(date -u +%H:%M:%S)"; gd t1
TCFG=$T nice -n 19 sh scripts/pgo.sh trace $R/u t2 16101 26901 29701 29801 30401 30501 30801 30901 > $R/trace_t2.out 2>&1; echo "t2 rc $? $(date -u +%H:%M:%S)"; gd t2
TCFG=$G TREF=$H38 nice -n 19 sh scripts/pgo.sh trace $R/u t3 16121 16161 21121 21161 23121 23161 27521 27561 > $R/trace_t3.out 2>&1; echo "t3 rc $? $(date -u +%H:%M:%S)"; gd t3
PSPPROF_DHIST=64 nice -n 19 sh scripts/pgo.sh model $R/u mu $G $H38 16110:16190 21110:21190 23110:23190 27510:27590 > $R/model_mu.out 2>&1; echo "mu rc $? $(date -u +%H:%M:%S)"; gd mu
for t in t0 t1 t2 t3; do [ -s $R/lay/$t.it ] || { echo "rt50a.sh: no trace $t"; exit 1; }; tail -n 2 $R/trace_$t.out | cut -c1-200; done
cat $R/model_mu.out | cut -c1-240
ls -la $R/lay/*.it; echo "rt50a.sh: done $(date -u +%H:%M:%S)"
