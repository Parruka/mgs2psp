#!/bin/sh
# chain45.sh (gl45): after pgo_a45.sh, its gates (rtb and pic trainings rc 0; game, w00a, w01a against hashref_gl45pgo0 0 differ; the
# counts copied), then rt45a.sh (use build u, pgochk, traces t0-t3, model mu) and its gates (every trace and mu 0 differ against its
# reference), then rt45b.sh (merge, caps, order search).  One heavy job at a time; stops at the first failed gate.
R=/home/claude/main/build_gl45; cd $R || exit 1
until grep -q 'pgo_a45.sh: done' pgo_a45.out; do sleep 30; done
ok=1; grep -q 'train_rtb rc 0' pgo_a45.out || ok=0; grep -q 'train_pic rc 0' pgo_a45.out || ok=0
n=$(grep -A2 'against hashref_gl45pgo0' pgo_a45.out | grep -c 'compared .*: 0 differ'); [ "$n" = 3 ] || ok=0
g=$(ls gcda/*.gcda 2>/dev/null | wc -l); [ "$g" -ge 5 ] || ok=0
echo "chain45: trainings: rtb/pic rc 0, against pgo0 $n of 3 with 0 differ, gcda files $g: ok=$ok $(date -u +%H:%M:%S)"; [ $ok = 1 ] || exit 1
sh rt45a.sh > rt45a.out 2>&1
grep -q 'rt45a.sh: done' rt45a.out || { echo "chain45: rt45a.sh did not finish"; tail -n 5 rt45a.out; exit 1; }
grep -q 'pgochk rc 0' rt45a.out || { echo "chain45: pgochk failed"; exit 1; }
for f in trace_t0 trace_t1 trace_t2 trace_t3 model_mu; do grep -q 'compared .*: 0 differ' $f.out || { echo "chain45: $f differs from its reference"; grep 'compared' $f.out; exit 1; }; done
echo "chain45: rt45a gates ok $(date -u +%H:%M:%S)"
sh rt45b.sh > rt45b.out 2>&1; echo "chain45: rt45b.sh rc $? $(date -u +%H:%M:%S)"; tail -n 3 rt45b.out | cut -c1-200
