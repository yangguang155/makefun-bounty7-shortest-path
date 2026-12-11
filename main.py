# -*- coding: utf-8 -*-
"""make.fun entry program (bounty 7).

Bounty: Shortest Path Blitz: Fastest Solver Wins
(make.fun slug: u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

Single-source shortest path on a large sparse directed graph with
non-negative integer edge weights. One case arrives in the single input
file in /input (<id>.in); the program writes its answers to
/output/<id>.out:

    N M Q
    u v w        (M lines, directed edge u -> v with weight w)
    s t          (Q lines, queries)

For every query it writes one line with the exact minimum total weight
from s to t, or -1 when unreachable. Standard input is closed and
standard output is not read in the grading sandbox, so the program
reads and writes files instead.

Python 3.13, standard library only, no network. Fast buffered I/O
(read the whole file at once + a single int parse) and Dijkstra with heapq.

Queries are grouped by source, so Dijkstra runs once per distinct source
instead of once per query, and each run stops early as soon as every
target for that source has been settled. Duplicate edges, self-loops and
zero-weight edges are handled naturally by Dijkstra (non-negative weights).

Node indexing: the starter kit pins nodes 0 to N-1 (0-based). This program
keeps its auto-detection as a safety net: if any node id equals N (and
none is 0) the input is treated as 1-based and converted; otherwise it
is treated as 0-based. Valid 0-based input never has an id equal to N,
so the detection cannot misfire on it.
"""
import os
import sys
import heapq


def main():
    in_dir = "/input"
    out_dir = "/output"
    names = sorted(os.listdir(in_dir))
    in_name = names[0]
    stem = in_name[:-3] if in_name.endswith(".in") else in_name
    with open(os.path.join(in_dir, in_name), "rb") as f:
        data = list(map(int, f.read().split()))
    if not data:
        return
    it = iter(data)
    n = next(it)
    m = next(it)
    q = next(it)

    edges = []
    max_id = -1
    min_id = None
    for _ in range(m):
        u = next(it)
        v = next(it)
        w = next(it)
        edges.append((u, v, w))
        if u > max_id:
            max_id = u
        if v > max_id:
            max_id = v
        if min_id is None or u < min_id:
            min_id = u
        if min_id is None or v < min_id:
            min_id = v

    queries = []
    for _ in range(q):
        s = next(it)
        t = next(it)
        queries.append((s, t))
        if s > max_id:
            max_id = s
        if t > max_id:
            max_id = t
        if min_id is None or s < min_id:
            min_id = s
        if min_id is None or t < min_id:
            min_id = t

    # 1-based input has ids in 1..N (max == N, min >= 1); 0-based has ids
    # in 0..N-1 (min == 0). Ambiguous ids in 1..N-1 are treated as 0-based.
    one_based = min_id is not None and min_id >= 1 and max_id == n
    shift = 1 if one_based else 0

    adj = [[] for _ in range(n)]
    for u, v, w in edges:
        u -= shift
        v -= shift
        if 0 <= u < n and 0 <= v < n:
            adj[u].append((v, w))

    # Group queries by source; dedupe targets per source.
    by_src = {}
    for idx, (s, t) in enumerate(queries):
        s -= shift
        t -= shift
        by_src.setdefault(s, []).append((idx, t))

    INF = 1 << 62
    answers = [-1] * q
    for src, qlist in by_src.items():
        if not (0 <= src < n):
            continue
        targets = {}
        for idx, t in qlist:
            targets.setdefault(t, []).append(idx)
        # Dijkstra from src, stopping once every target is settled.
        dist = [INF] * n
        dist[src] = 0
        heap = [(0, src)]
        remaining = set(targets)
        settled = {}
        while heap and remaining:
            d, u = heapq.heappop(heap)
            if d != dist[u]:
                continue
            if u in remaining:
                settled[u] = d
                remaining.discard(u)
                if not remaining:
                    break
            for v, w in adj[u]:
                nd = d + w
                if nd < dist[v]:
                    dist[v] = nd
                    heapq.heappush(heap, (nd, v))
        for t, idxs in targets.items():
            if t in settled:
                val = settled[t]
            elif 0 <= t < n and dist[t] != INF:
                val = dist[t]
            else:
                val = -1
            for idx in idxs:
                answers[idx] = val

    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, stem + ".out"), "w") as f:
        f.write("\n".join(map(str, answers)))
        if answers:
            f.write("\n")


if __name__ == "__main__":
    main()
