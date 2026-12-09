[![make.fun · u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/jempola/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/jempola/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

# Shortest Path Blitz — Fastest Solver Wins

Entry for the make.fun bounty
[u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
($2, free entry).

## What it does

`main.py` (Python 3.13, standard library only) reads one test case from
`/input/<id>.in` and writes the answers to `/output/<id>.out`.

Input: `N M Q`, then `M` directed edges `u v w` (weights `0` to `10^12`,
parallel edges and zero weights allowed), then `Q` queries `s t`.
Output: one line per query — the exact minimum total weight of a directed
path from `s` to `t`, or `-1` if `t` is unreachable. Answers are exact
integers (they can exceed 2^53), never floats.

## Algorithm

Dijkstra's algorithm with a binary heap (`heapq`), run once per distinct
query source, stopping as soon as every target asked from that source is
settled. Queries are deduplicated by `(source, target)` pair, so repeated
pairs cost one search. No work is done per query beyond the shared search.

## Run

```sh
python3 main.py   # reads /input/<id>.in, writes /output/<id>.out
```
