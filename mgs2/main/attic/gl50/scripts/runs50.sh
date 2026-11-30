#!/bin/bash
# runs50.sh (gl50: runs49.sh in build_gl50, TW=<twin folder> picks the twin; EXTRA= more keys)
# runs49.sh <arm> ... (gl49; attic/gl49/state.md): twin arms on build_gl49/tw (gl49's twin, tw49.sh), the pad pad/pad_s1300.txt (every
# event after vb 30,500 moved 1,300 vblanks later), outputs g_<arm>.*; at most four at once.  Arms:
#   c48     gl48's sch48s keys (build_gl48/g3_sch48s.keys) on gl49's twin: must equal tw0's x1300 (gl48's twin, the same pad) line for line
#   sch49   the delivery cfg's keys (tools/sched49.py + MGS2_OPT2 + MGS2_GL_STEPHOOK): ITS hashref is gl49's (cfg/hashref_gl49.txt)
#   h049    the heap gate's fh0 keys (nothing native, every word e01ff9ff) with gl49's pokes and dry words: fh0's reference
#   sch49d  sch49 with fh1's digests (MGS2_DIG_CYCLE all 0, MGS2_GL_DIG=24000:32000: every frame)
#   sea1, nsea  sch49d with the dry word 8b (the sea's cut only) / 36b (every cut but the sea's): a study of the picture (not a gate)
# Each with gl45's native keys, the digests' cfg, the seed log and the act log from vb 23,000 and MGS2_HALF=10, as gl48's runs48s.sh.
cd /home/claude/main/build_gl50; TW=${TW:-tw}; G2=g; R45=/home/claude/main/build_gl47/cfg/hashref_gl47.txt; PD=$PWD/pad/pad_s1300.txt
N="MGS2_NAT_CYCLE=3,3,3,3 MGS2_NAT_INPL=1 MGS2_NAT_FAST=1 MGS2_NAT_KEEP=1"
D="MGS2_GL_DZ=0:29489:X,29490:31400:X,31401:999999999:X"; X="$N MGS2_NAT_CULL=1"
keys() { case $1 in
  c48) cut -d' ' -f3- /home/claude/main/build_gl48/g3_sch48s.keys | tr ' ' '\n' ;;
  sch49) python3 -I tools/sched49.py keys; echo MGS2_OPT2=e01ff9ff; echo MGS2_GL_STEPHOOK=29500 ;;
  h049) keys sch49 | python3 -I -c "import sys
for l in sys.stdin.read().split():
    k, v = l.split('=', 1)
    if k == 'MGS2_NGE_CYCLE': v = '0' * len(v)
    if k == 'MGS2_OPT2_CYCLE': v = ','.join(['e01ff9ff'] * len(v.split(',')))
    print(k + '=' + v)" ;;
  sch49d) keys sch49 | sed 's/^MGS2_DIG_CYCLE=.*/MGS2_DIG_CYCLE=00000000000000000000000000000000000000000000000000000000000000000000000000000000/'; echo MGS2_GL_DIG=24000:32000 ;;
  sea1) keys sch49d | sed '/^MGS2_HALF_CYCLE=/s/3eb/8b/g' ;;     # the dry turns with the sea's cut only (0x80 + 'b'): the sea's share of the picture
  nsea) keys sch49d | sed '/^MGS2_HALF_CYCLE=/s/3eb/36b/g' ;;    # the dry turns with every cut but the sea's
  # gl50 lever R proof arms (MGS2_NAT_LW=2: the PSP's late walk; every frame's digests): lw0 R off (bit 30 clear in every word), lw1 R on
  # (bit 30 set in every word), d0 the runtime's walk with R off (lw0 must equal it); each dumps chain 10's state (MGS2_R50_DUMP)
  lw0) keys sch49d | sed -e '/^MGS2_OPT2/s/=e/=a/' -e '/^MGS2_OPT2_CYCLE=/s/,e/,a/g'; echo MGS2_NAT_LW=2; echo MGS2_R50_DUMP=$PWD/$TW/x86/r50_lw0.bin ;;
  lw1) keys sch49d; echo MGS2_NAT_LW=2; echo MGS2_R50_DUMP=$PWD/$TW/x86/r50_lw1.bin ;;
  d0) keys sch49d | sed -e '/^MGS2_OPT2/s/=e/=a/' -e '/^MGS2_OPT2_CYCLE=/s/,e/,a/g' ;;
  # gl50's own arms (tools/sched50.py): sch50 the delivery cfg's keys (ITS hashref = cfg/hashref_gl50.txt); sch50d with every frame's digests
  # (fh1); h050 the heap gate's fh0 keys (nothing native); lw50 sch50d through the ME's walk (MGS2_NAT_LW=2) with lever R as scheduled;
  # lw50off the same with R off in every word (lw50 must equal it and sch50d); both dump chain 10's state (MGS2_R50_DUMP)
  sch50) python3 -I tools/sched50.py keys; echo MGS2_OPT2=a01ff9ff; echo MGS2_GL_STEPHOOK=29500 ;;
  sch50d) keys sch50 | sed 's/^MGS2_DIG_CYCLE=.*/MGS2_DIG_CYCLE=00000000000000000000000000000000000000000000000000000000000000000000000000000000/'; echo MGS2_GL_DIG=24000:32000 ;;
  h050) keys sch50 | python3 -I -c "import sys
for l in sys.stdin.read().split():
    k, v = l.split('=', 1)
    if k == 'MGS2_NGE_CYCLE': v = '0' * len(v)
    if k == 'MGS2_OPT2_CYCLE': v = ','.join(['a01ff9ff'] * len(v.split(',')))
    print(k + '=' + v)" ;;
  lw50) keys sch50d; echo MGS2_NAT_LW=2; echo MGS2_R50_DUMP=$PWD/$TW/x86/r50_lw50.bin ;;
  lw50off) keys sch50d | sed -e '/^MGS2_OPT2_CYCLE=/s/=e/=a/' -e '/^MGS2_OPT2_CYCLE=/s/,e/,a/g'; echo MGS2_NAT_LW=2; echo MGS2_R50_DUMP=$PWD/$TW/x86/r50_lw50off.bin ;;
  # gl50's direct word compare: lw50 / lw50off without the VU dumps, each frame's GE list (words + its own vertex bytes) of t65-t77 written
  # (MGS2_GX_LDUMP, boot/xlive_chk.c, twin only): the two files must be byte-equal
  lw50g) keys sch50d; echo MGS2_NAT_LW=2; echo MGS2_GX_LDUMP=$PWD/$TW/x86/gx_lw50g.bin:30501:31800 ;;
  lw50goff) keys sch50d | sed -e '/^MGS2_OPT2_CYCLE=/s/=e/=a/' -e '/^MGS2_OPT2_CYCLE=/s/,e/,a/g'; echo MGS2_NAT_LW=2; echo MGS2_GX_LDUMP=$PWD/$TW/x86/gx_lw50goff.bin:30501:31800 ;;
  # gl50's PGO pre-check (the trainings' keys, gl45's runs45b.sh pgo / pgo0 arms, on gl50's twin with the plain pad pad_w01af.txt): the
  # trainings' references build_gl45/cfg/hashref_gl45pgo.txt / hashref_gl45pgo0.txt (lever R on in every word: e0...)
  pgo) python3 -I /home/claude/main/build_gl45/tools/sched45.py pgokeys; echo MGS2_OPT2=e01ff9ff ;;
  pgo0) python3 -I /home/claude/main/build_gl45/tools/sched45.py pgokeys | sed '/^MGS2_NGE_CYCLE=/s/[0-9]/0/g'; echo MGS2_OPT2=e01ff9ff ;;
  *) echo "runs49.sh: no arm $1" >&2; return 1 ;; esac; }
run() { t=$1; K=$(keys $1 | tr '\n' ' ') || exit 1; [ -n "$K" ] || exit 1
  echo "keys $t: $K" | cut -c1-3000 > ${G2}_$t.keys
  P2=$PD; case $t in pgo*) P2=/mnt/project-files/mgs2/play/pad_w01af.txt ;; esac
  PADF=$P2 REF=${REF:-$R45} sh tw_run50.sh $TW $t $X "$D" $K MGS2_GL_RAIN_NEAR=1 $EXTRA MGS2_HALF=10 MGS2_B43_SEEDLOG=23000:37800:$PWD/$TW/x86/seed_$t.txt \
    MGS2_ACTLOG=$PWD/$TW/x86/act_$t.txt:23000:37800 > ${G2}_$t.out 2>&1; gzip -f $TW/x86/out_$t.log $TW/x86/seed_$t.txt $TW/x86/act_$t.txt; }
for a in "$@"; do run $a & done; wait
for t in "$@"; do echo "$t: $(grep -a 'reference lines\|differ' ${G2}_$t.out | tr '\n' ' ' | cut -c1-200)"; echo "  $(zcat $TW/x86/out_$t.log.gz | grep -a 'missing function\|^stop' | head -3 | tr '\n' '|')"; done
echo "runs49.sh: done $(date -u +%H:%M:%S)"
