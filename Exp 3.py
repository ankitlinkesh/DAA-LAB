import heapq

class DSU:
    def __init__(self, n):
        self.p = list(range(n))
        self.r = [0] * n

    def find(self, x):
        if self.p[x] != x:
            self.p[x] = self.find(self.p[x])
        return self.p[x]

    def union(self, a, b):
        a = self.find(a)
        b = self.find(b)

        if a == b:
            return False

        if self.r[a] < self.r[b]:
            a, b = b, a

        self.p[b] = a

        if self.r[a] == self.r[b]:
            self.r[a] += 1

        return True

def kruskal(n, e):
    e.sort()
    d = DSU(n)
    mst = []
    cost = 0

    for w, u, v in e:
        if d.union(u, v):
            mst.append((u, v, w))
            cost += w

            if len(mst) == n - 1:
                break

    return mst, cost

def prim(n, g, s=0):
    vis = [False] * n
    par = [-1] * n
    key = [10**9] * n
    key[s] = 0

    pq = [(0, s)]
    mst = []
    cost = 0

    while pq:
        w, u = heapq.heappop(pq)

        if vis[u]:
            continue

        vis[u] = True

        if par[u] != -1:
            mst.append((par[u], u, w))
            cost += w

        for v, wt in g.get(u, []):
            if not vis[v] and wt < key[v]:
                key[v] = wt
                par[v] = u
                heapq.heappush(pq, (wt, v))

    return mst, cost

n = 7
edges = [
    (7, 0, 1), (5, 0, 3), (8, 1, 2), (9, 1, 3),
    (7, 1, 4), (5, 2, 4), (15, 3, 4), (6, 3, 5),
    (8, 4, 5), (9, 4, 6), (11, 5, 6)
]

g = {}

for w, u, v in edges:
    g.setdefault(u, []).append((v, w))
    g.setdefault(v, []).append((u, w))

k1, c1 = kruskal(n, edges[:])
k2, c2 = prim(n, g)

print("Kruskal MST")
for u, v, w in k1:
    print(u, "-", v, "=", w)
print("Cost =", c1)

print()
print("Prim MST")
for u, v, w in k2:
    print(u, "-", v, "=", w)
print("Cost =", c2)