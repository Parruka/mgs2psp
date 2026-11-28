#!/bin/sh
# pk48.sh (gl48): the package folder pk48 from the rebuilt EBOOT (build_gl48/psp: EBOOT.PBP and the 8 overlays), gl47's pad.txt,
# cfg/mgs2_gl48.cfg as mgs2.cfg and cfg/hashref_gl48.txt as hashref.txt.  The gl47-EBOOT package before it is kept as pk48_eb47.
R=/home/claude/main/build_gl48; cd $R || exit 1
[ -e pk48_eb47 ] || mv pk48 pk48_eb47 || exit 1
[ -e pk48 ] && { echo "pk48.sh: pk48 exists"; exit 1; }
mkdir pk48 && cp psp/EBOOT.PBP psp/ovl_*.bin pk48/ && cp pk48_eb47/pad.txt pk48/ && cp cfg/mgs2_gl48.cfg pk48/mgs2.cfg && cp cfg/hashref_gl48.txt pk48/hashref.txt || exit 1
ls pk48 | wc -l; md5sum pk48/* | cut -c1-12,33-
