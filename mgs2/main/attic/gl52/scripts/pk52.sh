#!/bin/sh
# pk52.sh (gl52: build_gl50/pk50.sh with build_gl52): the package folder pk52 from the final link (build_gl52/p52: EBOOT.PBP and the 8
# overlays), gl50's pad (pad_s1300.txt) as pad.txt, cfg/mgs2_gl52.cfg as mgs2.cfg and cfg/hashref_gl52.txt (= gl50's) as hashref.txt.
R=/home/claude/main/build_gl52; G=/home/claude/main/build_gl50; cd $R || exit 1
[ -e pk52 ] && { echo "pk52.sh: pk52 exists"; exit 1; }
mkdir pk52 && cp p52/EBOOT.PBP p52/ovl_*.bin pk52/ && cp $G/pad/pad_s1300.txt pk52/pad.txt && cp cfg/mgs2_gl52.cfg pk52/mgs2.cfg && cp cfg/hashref_gl52.txt pk52/hashref.txt || exit 1
ls pk52 | wc -l; md5sum pk52/* | cut -c1-12,33-
