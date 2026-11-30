#!/bin/sh
# pk50.sh (gl50: pk49.sh with build_gl50, pk50, cfg/mgs2_gl50.cfg, cfg/hashref_gl50.txt) pk49.sh (gl49): the package folder pk50 from the final link (build_gl49/psp: EBOOT.PBP and the 8 overlays),
# pad/pad_s1300.txt as pad.txt (gl48's pad with every event after vb 30,500 moved 1,300 vblanks later), cfg/mgs2_gl50.cfg as mgs2.cfg and
# cfg/hashref_gl50.txt (the twin's sch49 arm) as hashref.txt.
R=/home/claude/main/build_gl50; cd $R || exit 1
[ -e pk50 ] && { echo "pk50.sh: pk50 exists"; exit 1; }
mkdir pk50 && cp psp/EBOOT.PBP psp/ovl_*.bin pk50/ && cp pad/pad_s1300.txt pk50/pad.txt && cp cfg/mgs2_gl50.cfg pk50/mgs2.cfg && cp cfg/hashref_gl50.txt pk50/hashref.txt || exit 1
ls pk50 | wc -l; md5sum pk50/* | cut -c1-12,33-
