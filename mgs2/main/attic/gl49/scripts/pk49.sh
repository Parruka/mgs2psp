#!/bin/sh
# pk49.sh (gl49; attic/gl49/state.md): the package folder pk49 from the final link (build_gl49/psp: EBOOT.PBP and the 8 overlays),
# pad/pad_s1300.txt as pad.txt (gl48's pad with every event after vb 30,500 moved 1,300 vblanks later), cfg/mgs2_gl49.cfg as mgs2.cfg and
# cfg/hashref_gl49.txt (the twin's sch49 arm) as hashref.txt.
R=/home/claude/main/build_gl49; cd $R || exit 1
[ -e pk49 ] && { echo "pk49.sh: pk49 exists"; exit 1; }
mkdir pk49 && cp psp/EBOOT.PBP psp/ovl_*.bin pk49/ && cp pad/pad_s1300.txt pk49/pad.txt && cp cfg/mgs2_gl49.cfg pk49/mgs2.cfg && cp cfg/hashref_gl49.txt pk49/hashref.txt || exit 1
ls pk49 | wc -l; md5sum pk49/* | cut -c1-12,33-
