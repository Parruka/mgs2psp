#!/bin/sh
# pack50.sh (gl50: pack49.sh with build_gl50, pk50, rd/rd50pc.py (mkpc50 on emu_f2; it holds rdme49.py's ME-by-chain summary), README_gl50.txt as README.txt, the zip MGS2T_gl50.zip with the top folder MGS2T_gl50/)
# pack49.sh (gl49: build_gl48/pack48.sh with build_gl49, pk49, rd49pc, the zip MGS2T_gl49.zip)
# pack46.sh [pkg, default pk50] (gl45; build_gl44/pack44.sh with gl45's names, and block A's black-box reader): build_gl50/deliver = the
# package's EBOOT.PBP, 8 overlays, mgs2.cfg, hashref.txt, pad.txt + rd/rd50pc.py as rd50pc.py + rd/rdbbox.py + README.txt (written by
# hand) + MANIFEST.md5 (the 15 files, then SLES_503.83 and mgs2disc.pak as the stick has them).  16 files.  NOT delivered: the lead copies it.
. /home/claude/main/scripts/env.sh
R=/home/claude/main/build_gl50; K=$R/${1:-pk50}; D=$R/deliver; cd $R || exit 1
[ -e $D ] && { echo "pack50.sh: $D exists: look at it first"; exit 1; }
[ -f $R/README_gl50.txt ] && [ -f $R/rd/rd50pc.py ] && [ -f $R/rd/rdbbox.py ] || { echo "pack50.sh: README_gl50.txt, rd/rd50pc.py or rd/rdbbox.py missing"; exit 1; }
mkdir -p $D && cp -p $K/EBOOT.PBP $K/ovl_*.bin $K/mgs2.cfg $K/hashref.txt $K/pad.txt $D/ && cp $R/rd/rd50pc.py $D/rd50pc.py && cp $R/rd/rdbbox.py $D/rdbbox.py \
  && cp $R/README_gl50.txt $D/README.txt || exit 1
( cd $D && md5sum EBOOT.PBP ovl_d00t.bin ovl_d01t.bin ovl_init.bin ovl_n_title.bin ovl_r_title.bin ovl_r_tnk0.bin ovl_w00a.bin ovl_w01a.bin \
    mgs2.cfg hashref.txt pad.txt rd50pc.py rdbbox.py README.txt; echo "$(md5sum < "$SL" | cut -c1-32)  SLES_503.83"; echo "$(md5sum < "$PAK" | cut -c1-32)  mgs2disc.pak" ) > $D/MANIFEST.md5
ls -la $D; echo "files: $(ls $D | wc -l)"; cat $D/MANIFEST.md5
( cd $D && head -n 15 MANIFEST.md5 | md5sum -c --quiet ) && echo "pack50.sh: every file checks against MANIFEST.md5"
cmp $D/EBOOT.PBP $K/EBOOT.PBP && echo "pack50.sh: EBOOT = the package's (the emulator runs' EBOOT)"
cmp $D/mgs2.cfg $R/cfg/mgs2_gl50.cfg && cmp $D/hashref.txt $R/cfg/hashref_gl50.txt && echo "pack50.sh: mgs2.cfg = cfg/mgs2_gl50.cfg, hashref.txt = cfg/hashref_gl50.txt (gl50's twin; = gl49's to vb 30,500)"
# the zip, every file under the top folder MGS2T_gl50/ (the 16 files of deliver/), and its entries checked against deliver/
Z=$R/MGS2T_gl50.zip; [ -e $Z ] && { echo "pack50.sh: $Z exists"; exit 1; }
TMPZ=$R/zip_stage; [ -e $TMPZ ] && { echo "pack50.sh: $TMPZ exists"; exit 1; }
mkdir -p $TMPZ/MGS2T_gl50 && cp -p $D/* $TMPZ/MGS2T_gl50/ && ( cd $TMPZ && python3 -I -c "
import zipfile, os
z = zipfile.ZipFile('$Z', 'w', zipfile.ZIP_DEFLATED)
for f in sorted(os.listdir('MGS2T_gl50')): z.write(os.path.join('MGS2T_gl50', f))
z.close()" ) && rm -rf "/home/claude/main/build_gl50/zip_stage"
python3 -I -c "
import zipfile, hashlib, os
z = zipfile.ZipFile('$Z'); n = z.namelist(); bad = [x for x in n if not x.startswith('MGS2T_gl50/')]
ok = all(hashlib.md5(z.read(x)).hexdigest() == hashlib.md5(open(os.path.join('$D', x.split('/', 1)[1]), 'rb').read()).hexdigest() for x in n)
print('zip entries', len(n), 'outside MGS2T_gl50/', bad, 'each equal to deliver/:', ok, 'deliver files', len(os.listdir('$D')))"
md5sum $Z
