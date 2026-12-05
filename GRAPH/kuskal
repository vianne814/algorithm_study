
# 핵심 아이디어:
# 1. 모든 간선을 가중치 기준으로 오름차순 정렬
# 2. 가중치가 가장 작은 간선부터 선택
# 3. Union-Find를 이용하여 사이클 발생 여부 확인
# 4. 서로 다른 집합에 속하면 간선을 MST에 추가
# 5. Path Compression을 이용하여 집합 탐색 성능 개선

# 시간복잡도:
# 기본 Union-Find: O(E log E + EV)
# Path Compression: O(E log E + (V+E) log V)


# 1. 기본 Disjoint Set
class DisjointSet:
    def __init__(self, size):
        self.parent = [i for i in range(size)]

    # 집합 탐색
    def find(self, x):
        while x != self.parent[x]:
            x = self.parent[x]
        return x

    # 합집합
    def union(self, x, y):
        rootX = self.find(x)
        rootY = self.find(y)

        if rootX != rootY:
            self.parent[rootY] = rootX


# 2. Path Compression을 적용한 Disjoint Set
class DisjointSetCompression(DisjointSet):

    # 집합 탐색과 동시에 부모를 루트로 변경
    def find(self, x):
        if x != self.parent[x]:
            self.parent[x] = self.find(self.parent[x])

        return self.parent[x]


# 3. Kruskal 알고리즘
def Kruskal(V, E, ds):
    MST = []

    # 간선을 가중치 기준으로 오름차순 정렬
    SortedE = sorted(E, key=lambda edge: edge[2])

    for u, v, w in SortedE:

        # 서로 다른 집합에 속하는지 확인
        if ds.find(u) != ds.find(v):

            # 간선을 MST에 추가
            MST.append((u, v, w))

            # 두 집합을 하나로 합침
            ds.union(u, v)

    return MST


# 정점 9개인 그래프
# A=0, B=1, C=2, D=3, E=4
# F=5, G=6, H=7, I=8

V = 9
E = [
    (0, 1, 35),
    (4, 5, 82),
    (4, 7, 98),
    (6, 8, 106),
    (2, 3, 117),
    (5, 7, 120),
    (1, 2, 126),
    (1, 5, 150),
    (5, 6, 154),
    (2, 5, 162),
    (2, 6, 220),
    (0, 4, 247)
]


# 1. Path Compression 미적용
ds = DisjointSet(V)
MST = Kruskal(V, E, ds)

print("ex1) Path Compression 미적용")
print("MST:", MST)
print("총비용:", sum(w for u, v, w in MST))
print("Parent:", ds.parent)


# 2. Path Compression 적용
ds = DisjointSetCompression(V)
MST = Kruskal(V, E, ds)

print("ex2) Path Compression 적용")
print("MST:", MST)
print("총비용:", sum(w for u, v, w in MST))
print("Parent:", ds.parent)