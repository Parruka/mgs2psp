#!/bin/bash
# runs51.sh <arm> ... (gl51; attic/gl51/state.md): build_gl50/runs50.sh's arms on gl51's twin (TW, default tw), gl50's cfg / pad / tools
# read from build_gl50 (read only); outputs g_<arm>.* here.  Arms:
#   sch50d  gl50's delivery keys with every frame's digests (as gl50's): hashref = build_gl50/g_sch50d's
#   p51     sch50d through the ME's walk (MGS2_NAT_LW=2, lever R as scheduled = gl50's lw50 without its VU dumps) + the memo probe
#           MGS2_P51=29500:32000:1 (ge/xlme.c, x86 only, reads only): digests must equal gl50's lw50 line for line
G=/home/claude/main/build_gl50; cd /home/claude/main/build_gl51; TW=${TW:-tw}; G2=g; R45=/home/claude/main/build_gl47/cfg/hashref_gl47.txt; PD=$G/pad/pad_s1300.txt
N="MGS2_NAT_CYCLE=3,3,3,3 MGS2_NAT_INPL=1 MGS2_NAT_FAST=1 MGS2_NAT_KEEP=1"
D="MGS2_GL_DZ=0:29489:X,29490:31400:X,31401:999999999:X"; X="$N MGS2_NAT_CULL=1"
keys() { case $1 in
  sch50) python3 -I $G/tools/sched50.py keys; echo MGS2_OPT2=a01ff9ff; echo MGS2_GL_STEPHOOK=29500 ;;
  sch50d) keys sch50 | sed 's/^MGS2_DIG_CYCLE=.*/MGS2_DIG_CYCLE=00000000000000000000000000000000000000000000000000000000000000000000000000000000/'; echo MGS2_GL_DIG=24000:32000 ;;
  p51) keys sch50d; echo MGS2_NAT_LW=2; echo MGS2_P51=${P51:-29500:32000:1} ;;
  p51b) keys sch50d; echo MGS2_NAT_LW=2; echo MGS2_P51=${P51:-24000:29500:1} ;;
  p51r) keys sch50d; echo MGS2_NAT_LW=2; echo MGS2_P51=${P51:-24000:32000:1} ;;
  *) case $1 in m51*) keys sch50d; echo MGS2_NAT_LW=2; echo ${M51KEYS} ;; *) echo "runs51.sh: no arm $1" >&2; return 1 ;; esac ;; esac; }
run() { t=$1; K=$(keys $1 | tr '\n' ' ') || exit 1; [ -n "$K" ] || exit 1
  echo "keys $t: $K" | cut -c1-3000 > ${G2}_$t.keys
  PADF=$PD REF=${REF:-$R45} sh tw_run51.sh $TW $t $X "$D" $K MGS2_GL_RAIN_NEAR=1 $EXTRA MGS2_HALF=10 > ${G2}_$t.out 2>&1; gzip -f $TW/x86/out_$t.log; }
for a in "$@"; do run $a & done; wait
for t in "$@"; do echo "$t: $(grep -a 'reference lines\|differ' ${G2}_$t.out | tr '\n' ' ' | cut -c1-200)"; echo "  $(zcat $TW/x86/out_$t.log.gz | grep -a 'missing function\|^stop' | head -3 | tr '\n' '|')"; done
echo "runs51.sh: done $(date -u +%H:%M:%S)"
