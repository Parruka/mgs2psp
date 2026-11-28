#!/bin/sh
# tw_run48.sh <build subfolder> <tag> [VAR=value ...] (gl48: build_gl45/tw_run45.sh with R=build_gl48; the twin binary is gl45's,
# build_gl48/tw/x86/boot -> build_gl45/tw/x86/boot 29d11f32, since gl46-gl48 did not change the game).  gl45's notes: one x86 twin run
# of route i to vb 37,800 through main/scripts/twin.sh with gl29x's base cycle words (the keys after them win), the run under nice 19 and
# the split dump off.  Logs in <subfolder>/x86/out_<tag>.log.
M=/home/claude/main; R=$M/build_gl48; S=$1; t=$2; shift 2
C8=ffffffff,ffffffff,ffffffff,ffffffff,ffffffff,ffffffff,ffffffff,ffffffff
D8=e01ff9df,e01ff9df,e01ff9df,e01ff9df,e01ff9df,e01ff9df,e01ff9df,e01ff9df
B=$R/$S REF=${REF:-$M/cfg/hashref_g22b.txt} nice -n 19 sh $M/scripts/twin.sh $t MGS2_OPT_CYCLE=24000:100:$C8 MGS2_OPT2_CYCLE=$D8 \
  MGS2_HALF_CYCLE=b,b,b,b,b,b,b,b MGS2_OPT2=e01ff9df "MGS2_GL_DZ=29490:31400:X" MGS2_HASH_REF_DUMP=$R/no_such_dir/split_$t "$@"
