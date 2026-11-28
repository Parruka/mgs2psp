#!/bin/sh
# chain45r.sh (gl45): chain45.sh's second half after the restart of 09:30 UTC: rt45a2.sh (pgochk, traces t0-t3, model mu), its gates, rt45b.sh.
R=/home/claude/main/build_gl45; cd $R || exit 1
sh rt45a2.sh >> rt45a.out 2>&1
grep -q 'rt45a.sh: done' rt45a.out || { echo "chain45: rt45a.sh did not finish"; tail -n 5 rt45a.out; exit 1; }
grep -q 'pgochk rc 0' rt45a.out || { echo "chain45: pgochk failed"; exit 1; }
for f in trace_t0 trace_t1 trace_t2 trace_t3 model_mu; do grep -q 'compared .*: 0 differ' $f.out || { echo "chain45: $f differs from its reference"; grep 'compared' $f.out; exit 1; }; done
echo "chain45: rt45a gates ok $(date -u +%H:%M:%S)"
sh rt45b.sh > rt45b.out 2>&1; echo "chain45: rt45b.sh rc $? $(date -u +%H:%M:%S)"; tail -n 3 rt45b.out | cut -c1-200
