#!/bin/sh
# em52.sh (gl51: em50.sh with build_gl52 and pk52)
# em50.sh TAG [CFG] [MAX] (gl50: em49.sh with build_gl50 and pk50) em49.sh (gl49: em48.sh with build_gl49 and pk49; endtest.txt copied too, and after steps.csv the run waits up to 30 s for endtest.txt to leave "not run"); was: em48.sh (gl48: em47.sh with build_gl48 and pk48); was: em47.sh TAG (gl46: em45.sh with build_gl48, pk48, the witness files copied, WAITFOR=<file in the game folder> ends the run when it appears (the fake stop)); was: em45.sh TAG [CFG] [MAX] (gl45: build_gl44/em44.sh with build_gl48 and pk48; bbox.txt and the _prev files copied too; gl44: build_gl42/em42.sh with build_gl44 and pk_n43; gl42: build_gl41/em41.sh with build_gl44, pk_n43 and the emulator under nice 19) (gl41: em40.sh with build_gl41 and pk_n41) (gl40; = build_gl39/em39.sh with build_gl40 and the package build_gl40/pk_n40 by default, PKG= another): the
# package (EBOOT.PBP, the 8 overlays, mgs2.cfg, hashref.txt, pad.txt) on the headless PPSSPP 1.20.4 as scripts/emu.sh runs
# it (PPSSPP_VFPU_RN=1, software graphics), with its own memory-stick root build_gl40/ms/em_TAG.  CFG: another cfg in place of the
# package's (a test variant); everything else is the package's.  Log, steps, battery and crash files and the pictures (shot_*, live_*,
# zbuf_*, zbm_*) are copied to build_gl40/emu_TAG.  The game folder is left for a look and deleted by hand.
. /home/claude/main/scripts/env.sh
T=$1; R=/home/claude/main/build_gl52; P=${PKG:-$R/pk52}; CFG=${2:-$P/mgs2.cfg}; MAX=${3:-7200}; HM=$R/ms/em_$T; GD=$HM/.ppsspp/PSP/GAME/MGS2MAIN; E=$R/emu_$T
REF=${REF:-$P/hashref.txt}   # gl42: REF= another (the h0 run: nothing native, hashref_gl38)
[ -n "$T" ] && [ -f "$CFG" ] && [ -f "$REF" ] || { echo "em45.sh TAG [CFG] [MAX]"; exit 1; }
[ -e $GD ] && { echo "em45.sh: $GD exists: look at it and delete it first"; exit 1; }
[ -e $E ] && { echo "em45.sh: $E exists"; exit 1; }
mkdir -p $GD/memcard0 $E || exit 1
cp $P/EBOOT.PBP $P/ovl_*.bin $GD/ && cp "$SL" $GD/SLES_503.83 && cp $P/pad.txt $GD/pad.txt && ln -s "$PAK" $GD/mgs2disc.pak \
  && cp $CFG $GD/mgs2.cfg && cp $REF $GD/hashref.txt || exit 1
( cd $GD && md5sum EBOOT.PBP ovl_*.bin mgs2.cfg hashref.txt pad.txt SLES_503.83 ) > $E/inputs.md5
s=$(date +%s); cd /home/claude || exit 1
HOME=$HM PPSSPP_VFPU_RN=1 nice -n 19 $PPSSPP $GD/EBOOT.PBP --graphics=software --timeout=$MAX > $E/run.out 2>&1 &
pid=$!; echo "pid $pid" > $E/pid.txt; i=0
while [ $i -lt $MAX ] && kill -0 $pid 2>/dev/null; do
  [ -f $GD/steps.csv ] && { j=0; while [ $j -lt 30 ] && ! grep -q "skipped\|: off\|started" $GD/endtest.txt 2>/dev/null; do sleep 1; j=$((j + 1)); done; sleep 5; break; }
  [ -n "$WAITFOR" ] && [ -f $GD/$WAITFOR ] && { sleep 5; echo "em47.sh: $WAITFOR appeared"; break; }
  grep -q "^end: the machine stopped" $GD/log.txt 2>/dev/null && { echo "em45.sh: STOPPED"; break; }
  sleep 5; i=$((i + 5)); done
kill $pid 2>/dev/null; wait $pid 2>/dev/null
echo "em45.sh: $T $(( $(date +%s) - s )) s"
for f in log.txt steps.csv crash.txt battery.txt bbox.txt log_prev1.txt log_prev2.txt battery_prev1.txt battery_prev2.txt crash_prev1.txt crash_prev2.txt steps_prev1.csv steps_prev2.csv bbox_prev1.txt bbox_prev2.txt wit_fake.txt endtest.txt; do [ -f $GD/$f ] && cp $GD/$f $E/$f; done
mkdir -p $E/pic; for f in $GD/wit_fake_*.bmp $GD/shot_*.bmp $GD/live_*.bmp $GD/zbuf_*.raw $GD/zbm_*.raw; do [ -f "$f" ] && cp "$f" $E/pic/; done
echo "em45.sh: pictures $(ls $E/pic | wc -l)"
ls $GD | grep -c "split\." | sed 's/^/em45.sh: split dumps in the game folder: /'
python3 -I $M/tools/refcmp.py --partial $REF $E/log.txt > $E/refcmp.out 2>&1; echo "refcmp rc $?" >> $E/refcmp.out; tail -3 $E/refcmp.out
