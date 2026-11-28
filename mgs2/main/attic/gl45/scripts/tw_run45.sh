#!/bin/sh
# tw_run45.sh <build subfolder> <tag> [VAR=value ...] (gl45: build_gl44/tw_run44.sh with R=build_gl45 and the base words with bits 21-28
# clear (e01ff9df: B, V44 and gl45's six cuts off); gl44's notes:) one x86 twin run of route i to vb 37,800 through main/scripts/twin.sh
# with gl29x's base cycle words (the keys after them win), the run under nice 19 and the split dump off (MGS2_HASH_REF_DUMP into a folder
# that does not exist: a run that differs from its reference on purpose must not write EE RAM).  Logs in <subfolder>/x86/out_<tag>.log.
M=/home/claude/main; R=$M/build_gl45; S=$1; t=$2; shift 2
C8=ffffffff,ffffffff,ffffffff,ffffffff,ffffffff,ffffffff,ffffffff,ffffffff
D8=e01ff9df,e01ff9df,e01ff9df,e01ff9df,e01ff9df,e01ff9df,e01ff9df,e01ff9df
B=$R/$S REF=${REF:-$M/cfg/hashref_g22b.txt} nice -n 19 sh $M/scripts/twin.sh $t MGS2_OPT_CYCLE=24000:100:$C8 MGS2_OPT2_CYCLE=$D8 \
  MGS2_HALF_CYCLE=b,b,b,b,b,b,b,b MGS2_OPT2=e01ff9df "MGS2_GL_DZ=29490:31400:X" MGS2_HASH_REF_DUMP=$R/no_such_dir/split_$t "$@"
