# 64-Maze Blitz: Fastest Python Solver

[![make.fun](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/haidildariell/64-maze-blitz-v1/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/haidildariell/64-maze-blitz-v1/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

Entry for the make.fun bounty [64-Maze Blitz: Fastest Python Solver Wins](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142).

`main.py` reads a batch of 2D grid mazes from `/input/<id>.in` and writes one
line per maze to `/output/<id>.out`: the minimum number of 4-directional
steps from `S` to `E`, or `-1` if unreachable. It also works in the sample
check mode (stdin in, stdout out).

How it is fast: the whole grid is packed into a single Python int
(bit `r*C+c`), so one BFS layer is a handful of big-int ops in C — shifts of
±1 (masked against row wrap) and ±C — with no per-cell Python loop, and a
bidirectional search from `S` and `E` halves the layers expanded.

Local check on the kit practice test (`p1-practice`, 215 KB): ~0.045 s wall,
output identical to the reference.
