#!/bin/sh
# pk51.sh (gl51: build_gl50/pk50.sh with build_gl51): the package folder pk51 from the final link (build_gl51/p51: EBOOT.PBP and the 8
# overlays), gl50's pad (pad_s1300.txt) as pad.txt, cfg/mgs2_gl51.cfg as mgs2.cfg and cfg/hashref_gl51.txt (= gl50's) as hashref.txt.
R=/home/claude/main/build_gl51; G=/home/claude/main/build_gl50; cd $R || exit 1
[ -e pk51 ] && { echo "pk51.sh: pk51 exists"; exit 1; }
mkdir pk51 && cp p51/EBOOT.PBP p51/ovl_*.bin pk51/ && cp $G/pad/pad_s1300.txt pk51/pad.txt && cp cfg/mgs2_gl51.cfg pk51/mgs2.cfg && cp cfg/hashref_gl51.txt pk51/hashref.txt || exit 1
ls pk51 | wc -l; md5sum pk51/* | cut -c1-12,33-
