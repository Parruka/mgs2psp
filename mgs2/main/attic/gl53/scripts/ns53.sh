#!/bin/sh
# ns53.sh <command...> (gl53; attic/gl53/state.md; = gl52 ns52.sh with build_gl53/m54 -> /home/claude/t54): runs the command in a private mount namespace in which /home/claude/main/build_gl50/m
# shows /home/claude/main/build_gl53/m54 (links to /home/claude/t54; a bind mount seen by this command only).  Why (as build_gl49/ns49.sh):
# GCC's profile id of a static function hashes the source path, and gl50's profile (build_gl50/gcda) was trained from build_gl50/m's paths,
# so gl51's changed sources compiled from those path strings keep gl50's profile for every function whose code did not change.
exec unshare -m --propagation private sh -c 'mount --bind /home/claude/main/build_gl53/m54 /home/claude/main/build_gl50/m && cd /home/claude/main/build_gl50/m && exec "$@"' ns53 "$@"
