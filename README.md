# Minimum Vertex Cover: Fast Exact Graph Kernel

[![make.fun](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)
[![rank](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/nanagajah244/makefun-u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/rank.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)
[![reward](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/nanagajah244/makefun-u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/reward.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

A [make.fun](https://make.fun) bounty entry: exact minimum vertex cover
sizes for a batch of undirected graphs (up to 64 graphs, up to 40
vertices each, duplicate edges allowed), least CPU time wins.

## How it works

`main.py` (Python 3.13, standard library only) reads the only file in
`/input/` and writes one integer per graph to `/output/<id>.out`.

The minimum vertex cover is the complement of a maximum independent
set, so each connected component is solved as a maximum independent
set over vertex bitmasks (Python ints):

- branch and bound on a vertex of most neighbours left (leave it out,
  or take it and drop its neighbours);
- degree-at-most-one reductions inside the search (some optimum
  contains every leaf);
- a greedy least-degree independent set as the starting lower bound;
- a greedy clique-cover upper bound for pruning (an independent set
  takes at most one vertex from each clique).

Input is parsed from raw bytes and adjacency is stored as bitmasks, so
duplicate or reversed edge lines collapse naturally.

## Competition

- Bounty: [Minimum Vertex Cover: Fast Exact Graph Kernel](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)
- Prize: $2.00, top 3 ($1.00 / $0.60 / $0.40)
- Deadline: Fri 18 Dec 2026 08:00 WIB

## License

MIT — see [LICENSE](LICENSE).

---

Built for the make.fun bounty. Play along: https://make.fun/r/71apvwr5
