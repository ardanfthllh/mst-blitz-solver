# MST Blitz Solver

[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/ardanfthllh/mst-blitz-solver/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/ardanfthllh/mst-blitz-solver/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Exact, fast Minimum Spanning Tree solver for the make.fun bounty
**"Minimum Spanning Tree Blitz: Fastest Solver Wins"** ($2, code-fastest).

The program reads one weighted undirected graph and writes the total weight
of its minimum spanning tree — or `-1` when the graph is not connected.
A one-vertex graph is connected and its answer is `0`. Answers can exceed
2^63, so they are computed and written with Python's arbitrary-precision
integers.

## How it works

- **Kruskal's algorithm**: edges are sorted by weight (built-in C-level
  sort) and added greedily when they join two different components.
- **Union-find** with iterative path halving and union by size, with the
  find steps inlined in the hot loop — no function-call overhead per edge.
- **Fast parsing**: the whole input file is read as bytes once and mapped
  to integers in one pass; edges are built as `(weight, u, v)` triples so
  the sort key is the weight.
- Loops (`u == v`) are skipped, parallel edges are handled naturally by
  the sort order, and equal weights are fine — any minimum spanning tree
  has the same total weight.

## Run

The program reads the graph from `/input/<id>.in` (the only file in
`/input`) and writes one line to `/output/<id>.out`:

```sh
python3 main.py
```

Input format: first line `n m` (vertices, edges), then `m` lines of
`u v w` — an undirected edge between vertices `u` and `v` (0-based) of
weight `w`, where `0 <= w < 2^62`.

## License

MIT — see [LICENSE](LICENSE).
