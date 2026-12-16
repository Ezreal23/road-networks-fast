#!/usr/bin/env python3
"""Fastest multi-source Dijkstra over up to 32 directed road networks.

Input (whitespace separated integers):
    T
    For each map:
        N M S
        S hub node ids
        M lines: u v w      (directed edge u -> v, weight w >= 0)

Output, one line per map:
    <reachable count> <sum of shortest distances from the nearest hub>

Node ids may be 0-based ([0, N)) or 1-based ([1, N]); the tables are
sized N+1 so either convention fits, and the phantom slot never settles.

File mode: every /input/<id>.in is solved to /output/<id>.out.
If /input is missing or holds no .in file, stdin -> stdout is used
(sample / local check); that costs one listdir on the fast path.

Speed notes (measured locally, worst case 32 x (5000 nodes, 25000 edges)):
  * Parsing dominates, so integers are parsed by the C JSON scanner
    after translating whitespace to commas (~35% faster than
    map(int, data.split())).  Any input that is not plain
    single-whitespace-separated non-negative integers falls back to
    map(int, data.split()), so correctness never depends on the trick.
  * Adjacency is a list of lists of (v, w) tuples, built in one pass
    with zip(it, it, it) over the shared integer iterator.  Packed-int
    adjacency and parallel v/w lists built faster but made the
    Dijkstra inner loop slower by more than they saved.
  * Heap entries are single packed ints (dist << 13) | node; node ids
    are <= 5000 < 8192.  Slightly faster than (dist, node) tuples.
  * Count/sum are accumulated when a node settles (first pop with
    d == dist[node], valid with zero-weight edges), and the search
    stops as soon as all N real nodes have settled.
"""
import json
import os
import sys
from heapq import heapify, heappop, heappush
from itertools import islice

INF = 1 << 62
_WS_TO_COMMA = bytes.maketrans(b" \t\n\r\v\f", b",,,,,,")


def parse_ints(data):
    """All ints in data, via the C JSON scanner when possible."""
    try:
        body = data.translate(_WS_TO_COMMA)
        if body[:1] == b"," or body[-1:] == b",":
            body = body.strip(b",")
        return json.loads(b"[" + body + b"]")
    except ValueError:
        return list(map(int, data.split()))


def solve_bytes(data):
    """Return output text for one input blob."""
    if not data:
        return ""
    a = parse_ints(data)
    if not a:
        return ""
    it = iter(a)
    t = next(it)
    out_lines = []
    append_line = out_lines.append
    pop = heappop
    push = heappush
    for _ in range(t):
        try:
            n = next(it)
            m = next(it)
            s = next(it)
        except StopIteration:
            break
        hubs = list(islice(it, s))

        size = n + 1
        adj = [[] for _ in range(size)]
        edge_it = islice(it, 3 * m)
        for u, v, w in zip(edge_it, edge_it, edge_it):
            adj[u].append((v, w))

        dist = [INF] * size
        heap = []
        for h in hubs:
            if dist[h]:  # not already seeded (dist 0)
                dist[h] = 0
                heap.append(h)  # packed key for d=0 is just the node id
        heapify(heap)

        count = 0
        total = 0
        while heap:
            key = pop(heap)
            u = key & 8191
            d = key >> 13
            if d != dist[u]:
                continue
            count += 1
            total += d
            if count >= n:
                break
            for v, w in adj[u]:
                nd = d + w
                if nd < dist[v]:
                    dist[v] = nd
                    push(heap, (nd << 13) | v)
        append_line(f"{count} {total}")
    return "\n".join(out_lines) + ("\n" if out_lines else "")


def main():
    try:
        names = [f for f in os.listdir("/input") if f.endswith(".in")]
    except OSError:
        names = []
    if names:
        os.makedirs("/output", exist_ok=True)
        for name in sorted(names):
            with open(os.path.join("/input", name), "rb") as fh:
                result = solve_bytes(fh.read())
            with open(os.path.join("/output", name[:-3] + ".out"), "w") as fh:
                fh.write(result)
    else:
        sys.stdout.write(solve_bytes(sys.stdin.buffer.read()))


if __name__ == "__main__":
    main()
