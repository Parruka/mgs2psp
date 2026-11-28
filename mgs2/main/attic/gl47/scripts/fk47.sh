#!/bin/sh
# fk47.sh (gl47): the DEV fake-stop runs on the emulator (never delivered cfgs, cfg_emu/): fk1 a stop at vb 3050 (an ME turn), fk2 at
# vb 3150 (a main turn), ff1 the fake fault at view 1 (the start-again path and the mask: the stand-in then paints through view 2) +
# a stop at vb 3050.  Each run ends when wit_fake.txt appears (em47.sh WAITFOR); its game folder is deleted after (literal paths).
R=/home/claude/main/build_gl47; cd $R || exit 1; K=$R/pk47
del() { [ -d "/home/claude/main/build_gl47/ms/em_$1/.ppsspp" ] && case $1 in
  fk1) rm -rf "/home/claude/main/build_gl47/ms/em_fk1" ;; fk2) rm -rf "/home/claude/main/build_gl47/ms/em_fk2" ;; ff1) rm -rf "/home/claude/main/build_gl47/ms/em_ff1" ;; esac; }
WAITFOR=wit_fake.txt PKG=$K sh em47.sh fk1 $R/cfg_emu/mgs2_gl47_fake3050.cfg 900 > $R/em_fk1.out 2>&1; del fk1
WAITFOR=wit_fake.txt PKG=$K sh em47.sh fk2 $R/cfg_emu/mgs2_gl47_fake3150.cfg 900 > $R/em_fk2.out 2>&1; del fk2
WAITFOR=wit_fake.txt PKG=$K sh em47.sh ff1 $R/cfg_emu/mgs2_gl47_ff1_3050.cfg 900 > $R/em_ff1.out 2>&1; del ff1
for t in fk1 fk2 ff1; do echo "== $t"; cat $R/em_$t.out | cut -c1-200; grep -a "witness" $R/emu_$t/log.txt | cut -c1-260; cat $R/emu_$t/wit_fake.txt 2>/dev/null | tail -2; done
echo "fk47.sh: done $(date -u +%H:%M:%S)"
