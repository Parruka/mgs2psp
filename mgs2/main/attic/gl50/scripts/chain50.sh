#!/bin/sh
# chain50.sh (gl50: build_gl45/chain45.sh with build_gl50): pgo_a50.sh, its gates (rtb and pic trainings rc 0; game, w00a, w01a against
# hashref_gl45pgo0 0 differ; the counts copied), then rt50a.sh (use build u, pgochk, traces t0-t3, model mu) and its gates (every trace and
# mu 0 differ against its reference), then rt50b.sh (merge, caps, order search).  One heavy job at a time; stops at the first failed gate.
R=/home/claude/main/build_gl50; cd $R || exit 1
sh pgo_a50.sh > pgo_a50.out 2>&1
grep -q 'pgo_a50.sh: done' pgo_a50.out || { echo "chain50: pgo_a50.sh did not finish"; tail -n 5 pgo_a50.out; exit 1; }
ok=1; grep -q 'train_rtb rc 0' pgo_a50.out || ok=0; grep -q 'train_pic rc 0' pgo_a50.out || ok=0
n=$(grep -A2 'against hashref_gl45pgo0' pgo_a50.out | grep -c 'compared .*: 0 differ'); [ "$n" = 3 ] || ok=0
g=$(ls gcda/*.gcda 2>/dev/null | wc -l); [ "$g" -ge 5 ] || ok=0
echo "chain50: trainings: rtb/pic rc 0, against pgo0 $n of 3 with 0 differ, gcda files $g: ok=$ok $(date -u +%H:%M:%S)"; [ $ok = 1 ] || exit 1
sh rt50a.sh > rt50a.out 2>&1
grep -q 'rt50a.sh: done' rt50a.out || { echo "chain50: rt50a.sh did not finish"; tail -n 5 rt50a.out; exit 1; }
grep -q 'pgochk rc 0' rt50a.out || { echo "chain50: pgochk failed"; exit 1; }
for f in trace_t0 trace_t1 trace_t2 trace_t3 model_mu; do grep -q 'compared .*: 0 differ' $f.out || { echo "chain50: $f differs from its reference"; grep 'compared' $f.out; exit 1; }; done
echo "chain50: rt50a gates ok $(date -u +%H:%M:%S)"
sh rt50b.sh > rt50b.out 2>&1; echo "chain50: rt50b.sh rc $? $(date -u +%H:%M:%S)"; tail -n 3 rt50b.out | cut -c1-200
