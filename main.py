#!/usr/bin/env python3
"""Shortest Path Blitz: fastest exact solver.

Reads one case from /input/<id>.in, writes Q answers to /output/<id>.out.
Stdlib only. Dijkstra (binary heap, exact integers) once per distinct
source, stopping as soon as that source's targets are all settled, with
queries deduplicated by (source, target).
"""

import heapq
import os

INF = 1 << 62


def main():
    # The grader mounts the case at /input and collects answers from
    # /output; on drivers without those mounts it passes the same
    # directories through MAKEFUN_INPUT_DIR / MAKEFUN_OUTPUT_DIR instead.
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = os.listdir(in_dir)[0]
    in_path = os.path.join(in_dir, name)
    with open(in_path, "rb") as f:
        tokens = f.read().split()

    nums = map(int, tokens)
    it = iter(nums)
    n = next(it)
    m = next(it)
    q = next(it)

    adj = [[] for _ in range(n)]
    for _ in range(m):
        u = next(it)
        v = next(it)
        w = next(it)
        adj[u].append((v, w))

    # Group queries by source; dedupe identical (source, target) pairs.
    by_source = {}
    for qi in range(q):
        s = next(it)
        t = next(it)
        targets = by_source.get(s)
        if targets is None:
            by_source[s] = {t: [qi]}
        else:
            lst = targets.get(t)
            if lst is None:
                targets[t] = [qi]
            else:
                lst.append(qi)

    ans = [-1] * q
    heappush = heapq.heappush
    heappop = heapq.heappop

    for s, targets in by_source.items():
        dist = [INF] * n
        dist[s] = 0
        heap = [(0, s)]
        while heap and targets:
            du, u = heappop(heap)
            if du != dist[u]:
                continue
            hit = targets.pop(u, None)
            if hit is not None:
                for qi in hit:
                    ans[qi] = du
                if not targets:
                    break
            for v, w in adj[u]:
                nd = du + w
                if nd < dist[v]:
                    dist[v] = nd
                    heappush(heap, (nd, v))

    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, out_name), "w") as f:
        f.write("\n".join(map(str, ans)))
        f.write("\n")


if __name__ == "__main__":
    main()
