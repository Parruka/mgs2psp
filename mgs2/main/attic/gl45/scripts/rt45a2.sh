#!/bin/sh
# rt45a2.sh (gl45): rt45a.sh from its pgochk on, after the container restart of 09:30 UTC cut rt45a.sh during pgochk (u was built: u.out
# "psp.sh: done", u rc 0 09:26:58).  The partial pgochk_u is removed first (a literal path); everything else is rt45a.sh's text.
R=/home/claude/main/build_gl45; cd $R/m || exit 1
[ -f $R/u/EBOOT.PBP ] && grep -q "psp.sh: done" $R/u.out || { echo "rt45a2.sh: u is not complete"; exit 1; }
for f in t0 t1 t2 t3; do [ -e $R/lay/$f.it ] && { echo "rt45a2.sh: $R/lay/$f.it exists: move lay aside"; exit 1; }; done
[ -d /home/claude/main/build_gl45/pgochk_u/gcno ] && rm -rf "/home/claude/main/build_gl45/pgochk_u"
nice -n 19 sh scripts/pgochk.sh $R/u $R/pgochk_u > $R/pgochk_u.out 2>&1; echo "pgochk rc $? $(date -u +%H:%M:%S)"; tail -n 3 $R/pgochk_u.out | cut -c1-200
T=$R/cfg/mgs2_gl45pgo.cfg; G=$R/cfg_emu/mgs2_m37_rc0_g45off.cfg; H38=/home/claude/main/build_gl41/cfg/hashref_gl38.txt
gd() { [ -d /home/claude/main/build_gl45/ms/$1/.ppsspp ] && rm -rf "/home/claude/main/build_gl45/ms/$1"; }   # the game folder (game data), looked at (a .ppsspp tree)
TCFG=$T nice -n 19 sh scripts/pgo.sh trace $R/u t0 16001 17501 26801 27101 29001 29101 29201 29601 > $R/trace_t0.out 2>&1; echo "t0 rc $? $(date -u +%H:%M:%S)"; gd t0
TCFG=$R/cfg/mgs2_gl45trc_t1.cfg nice -n 19 sh scripts/pgo.sh trace $R/u t1 31901 32651 33401 34151 34901 35651 36401 37151 > $R/trace_t1.out 2>&1; echo "t1 rc $? $(date -u +%H:%M:%S)"; gd t1
TCFG=$T nice -n 19 sh scripts/pgo.sh trace $R/u t2 16101 26901 29701 29801 30401 30501 30801 30901 > $R/trace_t2.out 2>&1; echo "t2 rc $? $(date -u +%H:%M:%S)"; gd t2
TCFG=$G TREF=$H38 nice -n 19 sh scripts/pgo.sh trace $R/u t3 16121 16161 21121 21161 23121 23161 27521 27561 > $R/trace_t3.out 2>&1; echo "t3 rc $? $(date -u +%H:%M:%S)"; gd t3
PSPPROF_DHIST=64 nice -n 19 sh scripts/pgo.sh model $R/u mu $G $H38 16110:16190 21110:21190 23110:23190 27510:27590 > $R/model_mu.out 2>&1; echo "mu rc $? $(date -u +%H:%M:%S)"; gd mu
for t in t0 t1 t2 t3; do [ -s $R/lay/$t.it ] || { echo "rt45a2.sh: no trace $t"; exit 1; }; tail -n 2 $R/trace_$t.out | cut -c1-200; done
cat $R/model_mu.out | cut -c1-240
ls -la $R/lay/*.it; echo "rt45a.sh: done (rt45a2) $(date -u +%H:%M:%S)"
