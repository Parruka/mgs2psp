#!/bin/sh
# rt_new50c.sh (gl50, state.md 6): rt_new50.sh on build_gl50/lay_c (rt50c.sh's lists, tools50/layout_funcs.py; the unit table from u's objects,
# the same objects the relink uses) and the search's own prediction (lay_c/ls_s2.out) for the check real = simulated.
# gl50: rt_new49.sh with build_gl50 (build_gl50/lay: gl50's own traces, rt50a.sh / rt50b.sh); also u (no order) for the order's own change
# rt_new45.sh (gl45: build_gl44/rt_new44.sh with build_gl45; gl44's notes:) rt_new44.sh (gl44: build_gl42/rt_new42.sh with build_gl44; layout_sim41 from build_gl42) (gl42: build_gl41/rt_new41.sh with build_gl42) (gl40, = build_gl39/rt_new39.sh with build_gl40 and layout_sim40): the relinked build's real addresses on both routes' merged traces, window by window
# (layout_sim38 -new, one route at a time), against the seed order and the search's order: real must equal simulated.
R=${R:-/home/claude/main/build_gl50}; cd $R/lay_c || exit 1; P=${P:-$R/psp}; export PATH=/home/claude/pspsdk/pspdev/bin:$PATH
python3 -I /home/claude/main/build_gl50/tools50/layout_funcs.py $P/MGS2T.elf $P/ovl_w00a.elf $R/u w00a > funcs_deck_f.txt 2> funcs_deck_f.err
python3 -I /home/claude/main/build_gl50/tools50/layout_funcs.py $P/MGS2T.elf $P/ovl_w01a.elf $R/u w01a > funcs_w01a_f.txt 2> funcs_w01a_f.err
B0=$(awk '{ print $2 }' bases.txt); B1=$(awk '{ print $4 }' bases.txt)
/home/claude/main/build_gl42/layout_sim41 t0n.it funcs_deck.txt -wl 1 -wd 1 -test 1 -base0 $B0 -base1 $B1 -new funcs_deck_f.txt > new_f_0.log 2>&1
/home/claude/main/build_gl42/layout_sim41 t1n.it funcs_w01a.txt -wl 1 -wd 1 -test 1 -base0 $B0 -base1 $B1 -new funcs_w01a_f.txt > new_f_1.log 2>&1
tail -n 28 new_f_0.log; tail -n 12 new_f_1.log
echo "== u (the use build, no code order) on the same traces:"
/home/claude/main/build_gl42/layout_sim41 t0n.it funcs_deck.txt -wl 1 -wd 1 -test 1 -base0 $B0 -base1 $B1 > u_0.log 2>&1; tail -n 1 u_0.log | cut -c1-200
/home/claude/main/build_gl42/layout_sim41 t1n.it funcs_w01a.txt -wl 1 -wd 1 -test 1 -base0 $B0 -base1 $B1 > u_1.log 2>&1; tail -n 1 u_1.log | cut -c1-200
echo "== the search (lay_c/ls_s2.out):"; grep "^optimized order, whole traces" ls_s2.out | cut -c1-260
