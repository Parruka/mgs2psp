#!/bin/sh
# tw_run50.sh <build subfolder> <tag> [VAR=value ...] (gl50: tw_run49.sh with R=build_gl50; gl49: build_gl48/tw_run48.sh with R=build_gl49; the twin binary is the subfolder's
# x86/boot: tw0 = gl48's tw2 binary (a link), tw = gl49's own).  gl48's notes: one x86 twin run of route i to vb 37,800 through
# main/scripts/twin.sh with gl29x's base cycle words (the keys after them win), the run under nice 19 and the split dump off.
# Logs in <subfolder>/x86/out_<tag>.log.  PADF=<file>: another pad (env.sh's default play/pad_w01af.txt).
M=/home/claude/main; R=$M/build_gl50; S=$1; t=$2; shift 2
C8=ffffffff,ffffffff,ffffffff,ffffffff,ffffffff,ffffffff,ffffffff,ffffffff
D8=e01ff9df,e01ff9df,e01ff9df,e01ff9df,e01ff9df,e01ff9df,e01ff9df,e01ff9df
B=$R/$S REF=${REF:-$M/cfg/hashref_g22b.txt} nice -n 19 sh $M/scripts/twin.sh $t MGS2_OPT_CYCLE=24000:100:$C8 MGS2_OPT2_CYCLE=$D8 \
  MGS2_HALF_CYCLE=b,b,b,b,b,b,b,b MGS2_OPT2=e01ff9df "MGS2_GL_DZ=29490:31400:X" MGS2_HASH_REF_DUMP=$R/no_such_dir/split_$t "$@"
