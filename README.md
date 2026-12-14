# Minimum Spanning Tree Blitz

Fast exact MST solver in Python 3.13 (standard library only).

Reads the graph from `/input/<id>.in` and writes the exact MST total
weight (or `-1` when disconnected) to `/output/<id>.out`.

Approach: parse all integers with `map(int, data.split())`, pack each
edge into one integer (weight, then endpoints), sort plain ints, then
Kruskal with union-find by size and path halving, stopping as soon as
`n - 1` edges are taken. Weights and totals use Python's exact
integers, so answers past 2^63 are written in full. Loops are skipped
and a graph with fewer than `n - 1` edges is disconnected at once.

[![make.fun](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=badge)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/hudobeld/mst-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=badge)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/hudobeld/mst-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=badge)
