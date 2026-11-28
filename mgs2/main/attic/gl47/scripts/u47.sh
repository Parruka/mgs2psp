#!/bin/sh
# u47.sh (gl47): the PGO=use compile of t47 (gl45's gcda) through ns47.sh (gl45's source path strings), into build_gl47/u
R=/home/claude/main/build_gl47; [ -e $R/u ] && { echo "u47.sh: $R/u exists"; exit 1; }
nice -n 19 $R/ns47.sh env PSPD=$R/u PGO=use GCDA=/home/claude/main/build_gl45/gcda sh scripts/psp.sh > $R/u.out 2>&1; r=$?; echo "u rc $r $(date -u +%H:%M:%S)"
