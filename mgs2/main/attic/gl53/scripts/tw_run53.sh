#!/bin/sh
# tw_run52.sh <build subfolder> <tag> [VAR=value ...] (gl52: tw_run52.sh with R=build_gl53)
M=/home/claude/main; R=$M/build_gl53; S=$1; t=$2; shift 2
C8=ffffffff,ffffffff,ffffffff,ffffffff,ffffffff,ffffffff,ffffffff,ffffffff
D8=e01ff9df,e01ff9df,e01ff9df,e01ff9df,e01ff9df,e01ff9df,e01ff9df,e01ff9df
B=$R/$S REF=${REF:-$M/cfg/hashref_g22b.txt} nice -n 19 sh $M/scripts/twin.sh $t MGS2_OPT_CYCLE=24000:100:$C8 MGS2_OPT2_CYCLE=$D8 \
  MGS2_HALF_CYCLE=b,b,b,b,b,b,b,b MGS2_OPT2=e01ff9df "MGS2_GL_DZ=29490:31400:X" MGS2_HASH_REF_DUMP=$R/no_such_dir/split_$t "$@"
