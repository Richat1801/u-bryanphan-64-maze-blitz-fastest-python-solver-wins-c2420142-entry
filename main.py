import os
import sys

# translate table: '#' (35) -> 1 (blocked), every other byte -> 0 (open)
_WALL_TABLE = bytes(1 if i == 35 else 0 for i in range(256))


def solve(data):
    toks = data.split()
    t = int(toks[0])
    idx = 1
    out = []
    for _ in range(t):
        r = int(toks[idx])
        c = int(toks[idx + 1])
        idx += 2
        w = c + 2
        grid = bytearray(b'#' * (w * (r + 2)))
        s = -1
        e = -1
        base = w + 1
        for row in range(r):
            line = toks[idx]
            idx += 1
            grid[base:base + c] = line
            j = line.find(b'S')
            if j >= 0:
                s = base + j
            j = line.find(b'E')
            if j >= 0:
                e = base + j
            base += w
        # vis doubles as the wall map: 1 = wall or already visited, 0 = open
        vis = grid.translate(_WALL_TABLE)
        vis[s] = 1
        frontier = [s]
        dist = 0
        ans = -1
        while frontier:
            dist += 1
            nxt = []
            ap = nxt.append
            for u in frontier:
                v = u - 1
                if not vis[v]:
                    if v == e:
                        ans = dist
                        frontier = None
                        break
                    vis[v] = 1
                    ap(v)
                v = u + 1
                if not vis[v]:
                    if v == e:
                        ans = dist
                        frontier = None
                        break
                    vis[v] = 1
                    ap(v)
                v = u - w
                if not vis[v]:
                    if v == e:
                        ans = dist
                        frontier = None
                        break
                    vis[v] = 1
                    ap(v)
                v = u + w
                if not vis[v]:
                    if v == e:
                        ans = dist
                        frontier = None
                        break
                    vis[v] = 1
                    ap(v)
            if frontier is None:
                break
            frontier = nxt
        out.append(str(ans))
    return '\n'.join(out).encode() + b'\n'


def main():
    in_path = None
    out_path = None
    try:
        names = os.listdir('/input')
    except OSError:
        names = []
    if names:
        names.sort()
        name = names[0]
        in_path = '/input/' + name
        stem = name[:-3] if name.endswith('.in') else name
        out_path = '/output/' + stem + '.out'
    elif len(sys.argv) > 1:
        in_path = sys.argv[1]
        if len(sys.argv) > 2:
            out_path = sys.argv[2]
    if in_path is not None:
        with open(in_path, 'rb') as f:
            data = f.read()
        res = solve(data)
        if out_path is not None:
            if out_path.startswith('/output/'):
                os.makedirs('/output', exist_ok=True)
            with open(out_path, 'wb') as f:
                f.write(res)
        else:
            sys.stdout.buffer.write(res)
    else:
        res = solve(sys.stdin.buffer.read())
        sys.stdout.buffer.write(res)


main()
