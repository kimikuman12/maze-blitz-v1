MAZE BLITZ — exact shortest path, bucket A* + bidirectional BFS: 32ms practice set, 66ms on 533x601 perfect maze, 5668 bytes
[![make.fun · u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447) [![rank](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/kimikuman12/maze-blitz-v1/rank.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447) [![reward](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/kimikuman12/maze-blitz-v1/reward.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)

Exact shortest-path solver for grid mazes in pure Python 3.13 (standard library only).

How it works:
- Parses the whole input file as bytes; mazes are separated by one empty line.
- No-wall mazes answer with the Manhattan distance directly.
- Each maze is padded with a wall border, so neighbour steps are always in bounds and never wrap around an edge.
- Open/random grids (wall share at most 32%) use bucket (Dial) A* with a Manhattan heuristic — no heap overhead.
- Corridor/perfect/dense mazes use bidirectional BFS expanding the smaller frontier, with unrolled neighbour checks.
- Writes one integer per maze (fewest moves S to E, or -1) in input order.

Measured locally (best of 3): practice set 32ms; 533x601 perfect maze (path 42240) 66ms; 401x800 serpentine (path 160200) 90ms; 533x600 random 25% walls 28ms; open 400x800 0.2ms. All three public examples pass exactly.

Run: place the test file in /input/<id>.in, then run `python3 -P -s main.py`; answers are written to /output/<id>.out.
