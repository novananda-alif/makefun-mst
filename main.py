import os, glob
def solve(data):
    n, m = data[0], data[1]
    if n <= 1:
        return 0
    edges = []
    append = edges.append
    p = 2
    end = min(len(data) - 2, 2 + 3 * m)
    while p < end:
        append((data[p + 2], data[p], data[p + 1]))
        p += 3
    edges.sort()
    parent = list(range(n + 1))
    rank = [0] * (n + 1)
    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x
    total = taken = 0
    need = n - 1
    for w, u, v in edges:
        ru, rv = find(u), find(v)
        if ru == rv:
            continue
        if rank[ru] < rank[rv]:
            ru, rv = rv, ru
        parent[rv] = ru
        if rank[ru] == rank[rv]:
            rank[ru] += 1
        total += w
        taken += 1
        if taken == need:
            return total
    return -1
def main():
    os.makedirs('/output', exist_ok=True)
    for path in sorted(glob.glob('/input/*.in')):
        with open(path, 'rb') as f:
            data = list(map(int, f.read().split()))
        ans = solve(data) if len(data) >= 2 else -1
        name = os.path.basename(path)[:-3] + '.out'
        with open('/output/' + name, 'w') as f:
            f.write(str(ans) + '\n')
main()
