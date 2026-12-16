[![make.fun · u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)
[![rank](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/Ezreal23/road-networks-fast/rank.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)
[![reward](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/Ezreal23/road-networks-fast/reward.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)

# 32 Road Networks: Fastest Python Shortest Paths

Multi-source Dijkstra over up to 32 directed road networks (each
N ≤ 5000 nodes, M ≤ 25000 edges, S ≤ 10 hubs, weights 0 ≤ w ≤ 10⁶).
For every map it prints the reachable-node count and the sum of
shortest distances from the nearest hub.

Speed choices, all measured against alternatives at worst-case size:
integers are parsed by the C JSON scanner after translating whitespace
to commas (with a `map(int, data.split())` fallback for any irregular
input), adjacency is a list of lists of `(v, w)` tuples built in one
`zip(it, it, it)` pass, heap entries are packed ints
`(dist << 13) | node`, and count/sum accumulate as nodes settle with
an early stop once all N nodes are settled. Python 3 standard library
only. Both 0-based and 1-based node ids are accepted.

## Run

File mode: place `<id>.in` in `/input/`; the answer is written to
`/output/<id>.out`.

```sh
python3 main.py
```

If `/input/` is missing or empty, it reads stdin and writes stdout:

```sh
printf '1\n5 4 1\n0\n0 1 1\n0 2 2\n0 3 3\n0 4 5\n' | python3 main.py
# 5 11
```

Input format: `T`, then per map `N M S`, a line of `S` hub ids, and
`M` lines `u v w` (directed edge `u -> v` with weight `w`).
