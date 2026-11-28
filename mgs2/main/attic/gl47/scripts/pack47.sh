#!/bin/sh
# pack46.sh (gl46: pack45.sh with build_gl47, pk47, rd47pc.py and the gl46 rdbbox.py)
# pack46.sh [pkg, default pk47] (gl45; build_gl44/pack44.sh with gl45's names, and block A's black-box reader): build_gl47/deliver = the
# package's EBOOT.PBP, 8 overlays, mgs2.cfg, hashref.txt, pad.txt + rd/rd47pc_f.py as rd47pc.py + rd/rdbbox.py + README.txt (written by
# hand) + MANIFEST.md5 (the 15 files, then SLES_503.83 and mgs2disc.pak as the stick has them).  16 files.  NOT delivered: the lead copies it.
. /home/claude/main/scripts/env.sh
R=/home/claude/main/build_gl47; K=$R/${1:-pk47}; D=$R/deliver; cd $R || exit 1
[ -e $D ] && { echo "pack47.sh: $D exists: look at it first"; exit 1; }
[ -f $R/README.txt ] && [ -f $R/rd/rd47pc_f.py ] && [ -f $R/rd/rdbbox.py ] || { echo "pack47.sh: README.txt, rd/rd47pc_f.py or rd/rdbbox.py missing"; exit 1; }
mkdir -p $D && cp -p $K/EBOOT.PBP $K/ovl_*.bin $K/mgs2.cfg $K/hashref.txt $K/pad.txt $D/ && cp $R/rd/rd47pc_f.py $D/rd47pc.py && cp $R/rd/rdbbox.py $D/rdbbox.py \
  && cp $R/README.txt $D/README.txt || exit 1
( cd $D && md5sum EBOOT.PBP ovl_d00t.bin ovl_d01t.bin ovl_init.bin ovl_n_title.bin ovl_r_title.bin ovl_r_tnk0.bin ovl_w00a.bin ovl_w01a.bin \
    mgs2.cfg hashref.txt pad.txt rd47pc.py rdbbox.py README.txt; echo "$(md5sum < "$SL" | cut -c1-32)  SLES_503.83"; echo "$(md5sum < "$PAK" | cut -c1-32)  mgs2disc.pak" ) > $D/MANIFEST.md5
ls -la $D; echo "files: $(ls $D | wc -l)"; cat $D/MANIFEST.md5
( cd $D && head -n 15 MANIFEST.md5 | md5sum -c --quiet ) && echo "pack47.sh: every file checks against MANIFEST.md5"
cmp $D/EBOOT.PBP $K/EBOOT.PBP && echo "pack47.sh: EBOOT = the package's (the emulator runs' EBOOT)"
cmp $D/mgs2.cfg $R/cfg/mgs2_gl47.cfg && cmp $D/hashref.txt $R/cfg/hashref_gl47.txt && echo "pack47.sh: mgs2.cfg = cfg/mgs2_gl47.cfg, hashref.txt = cfg/hashref_gl47.txt (= gl45s)"
