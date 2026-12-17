import os

def solve(m):
    s = m.find(83); e = m.find(69)
    w = m.find(10)
    if w < 0:
        w = len(m)
    stride = w + 1
    walls = m.count(35)
    if not walls:
        return abs(s // stride - e // stride) + abs(s % stride - e % stride)
    # Pad with a wall border: neighbours are always in bounds, no wrap.
    rows = m.split(b'\n')
    ps = w + 2
    grid = b'#' * ps + b''.join(b'#' + r + b'#' for r in rows) + b'#' * ps
    sr, sc = divmod(s, stride); er, ec = divmod(e, stride)
    s = (sr + 1) * ps + sc + 1; e = (er + 1) * ps + ec + 1
    n = len(grid)
    if walls * 100 <= len(m) * 32:
        # Bucket (Dial) A* with Manhattan heuristic: best on open/random grids.
        h0 = abs(sr - er) + abs(sc - ec)
        dist = [-1] * n; dist[s] = 0
        buckets = [[] for _ in range(h0 + 2)]
        buckets[h0].append((s, sr, sc, 0))
        f = h0
        while f < len(buckets):
            b = buckets[f]
            while b:
                p, r, c, d = b.pop()
                if d != dist[p]:
                    continue
                if p == e:
                    return d
                nd = d + 1
                q = p - 1
                if grid[q] != 35 and (dist[q] < 0 or nd < dist[q]):
                    dist[q] = nd; nf = nd + abs(r - er) + abs(c - 1 - ec)
                    if nf >= len(buckets):
                        buckets.extend([] for _ in range(nf - len(buckets) + 64))
                    buckets[nf].append((q, r, c - 1, nd))
                q = p + 1
                if grid[q] != 35 and (dist[q] < 0 or nd < dist[q]):
                    dist[q] = nd; nf = nd + abs(r - er) + abs(c + 1 - ec)
                    if nf >= len(buckets):
                        buckets.extend([] for _ in range(nf - len(buckets) + 64))
                    buckets[nf].append((q, r, c + 1, nd))
                q = p - ps
                if grid[q] != 35 and (dist[q] < 0 or nd < dist[q]):
                    dist[q] = nd; nf = nd + abs(r - 1 - er) + abs(c - ec)
                    if nf >= len(buckets):
                        buckets.extend([] for _ in range(nf - len(buckets) + 64))
                    buckets[nf].append((q, r - 1, c, nd))
                q = p + ps
                if grid[q] != 35 and (dist[q] < 0 or nd < dist[q]):
                    dist[q] = nd; nf = nd + abs(r + 1 - er) + abs(c - ec)
                    if nf >= len(buckets):
                        buckets.extend([] for _ in range(nf - len(buckets) + 64))
                    buckets[nf].append((q, r + 1, c, nd))
            f += 1
        return -1
    # Bidirectional BFS, smaller frontier first: best on corridor/perfect mazes.
    da = [-1] * n; db = [-1] * n
    da[s] = 0; db[e] = 0
    fa = [s]; fb = [e]
    la = lb = 0
    best = -1
    while fa and fb:
        if len(fa) <= len(fb):
            la += 1; nf = []; ap = nf.append
            for p in fa:
                q = p - 1
                if da[q] < 0 and grid[q] != 35:
                    if db[q] >= 0:
                        t = la + db[q]
                        if best < 0 or t < best: best = t
                    da[q] = la; ap(q)
                q = p + 1
                if da[q] < 0 and grid[q] != 35:
                    if db[q] >= 0:
                        t = la + db[q]
                        if best < 0 or t < best: best = t
                    da[q] = la; ap(q)
                q = p - ps
                if da[q] < 0 and grid[q] != 35:
                    if db[q] >= 0:
                        t = la + db[q]
                        if best < 0 or t < best: best = t
                    da[q] = la; ap(q)
                q = p + ps
                if da[q] < 0 and grid[q] != 35:
                    if db[q] >= 0:
                        t = la + db[q]
                        if best < 0 or t < best: best = t
                    da[q] = la; ap(q)
            fa = nf
        else:
            lb += 1; nf = []; ap = nf.append
            for p in fb:
                q = p - 1
                if db[q] < 0 and grid[q] != 35:
                    if da[q] >= 0:
                        t = lb + da[q]
                        if best < 0 or t < best: best = t
                    db[q] = lb; ap(q)
                q = p + 1
                if db[q] < 0 and grid[q] != 35:
                    if da[q] >= 0:
                        t = lb + da[q]
                        if best < 0 or t < best: best = t
                    db[q] = lb; ap(q)
                q = p - ps
                if db[q] < 0 and grid[q] != 35:
                    if da[q] >= 0:
                        t = lb + da[q]
                        if best < 0 or t < best: best = t
                    db[q] = lb; ap(q)
                q = p + ps
                if db[q] < 0 and grid[q] != 35:
                    if da[q] >= 0:
                        t = lb + da[q]
                        if best < 0 or t < best: best = t
                    db[q] = lb; ap(q)
            fb = nf
        if best >= 0 and la + lb >= best:
            return best
    return best

def main():
    inp = '/input'; out = '/output'
    try:
        names = [x for x in os.listdir(inp) if x.endswith('.in')]
    except OSError:
        names = []
    if not names:
        return
    name = names[0]
    with open(os.path.join(inp, name), 'rb') as f:
        data = f.read().strip(b'\n')
    ans = [str(solve(m)) for m in data.split(b'\n\n')] if data else []
    try:
        os.makedirs(out, exist_ok=True)
    except OSError:
        pass
    with open(os.path.join(out, name[:-3] + '.out'), 'w') as f:
        f.write('\n'.join(ans) + ('\n' if ans else ''))

if __name__ == '__main__':
    main()
