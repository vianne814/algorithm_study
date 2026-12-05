
# 핵심 아이디어:
# 1. 임의의 시작 정점을 MST의 루트로 설정
# 2. d[v]에 MST와 연결할 수 있는 최소 비용을 저장
# 3. tree[v]에 최소 비용으로 연결되는 부모 정점을 저장
# 4. MST에 포함되지 않은 정점 중 비용이 가장 작은 정점 선택
# 5. 새로 추가한 정점의 인접 정점에 대해 d와 tree를 갱신

# 시간복잡도: O(V^2)


def Prim(G, r):
    V = set(G.keys())
    MST = set()

    d = {}
    tree = {}

    # 최소 연결 비용과 부모 정점 초기화
    for u in V:
        d[u] = float('inf')
        tree[u] = None

    # 시작 정점의 비용을 0으로 설정
    d[r] = 0

    while MST != V:

        # MST에 포함되지 않은 정점 중 최소 비용 정점 선택
        u = min(V - MST, key=lambda v: d[v])
        MST.add(u)

        # 인접 정점의 최소 연결 비용 갱신
        for v, weight in G[u]:

            if v not in MST and weight < d[v]:
                d[v] = weight
                tree[v] = u

    return MST, d, tree


# 정점 9개인 무방향 그래프
G = {
    'A': [('B', 35), ('E', 247)],
    'B': [('A', 35), ('C', 126), ('F', 150)],
    'C': [('B', 126), ('D', 117), ('F', 162), ('G', 220)],
    'D': [('C', 117)],
    'E': [('A', 247), ('F', 82), ('H', 98)],
    'F': [('B', 150), ('C', 162), ('E', 82), ('G', 154), ('H', 120)],
    'G': [('C', 220), ('F', 154), ('I', 106)],
    'H': [('E', 98), ('F', 120)],
    'I': [('G', 106)]
}


# 시작 정점을 B로 설정
MST, d, tree = Prim(G, 'B')

print("시작 정점: B")

# MST를 구성하는 간선과 비용 출력
for v in sorted(MST):
    if tree[v] is not None:
        print(tree[v], "-", v, ":", d[v])

print("d:", d)
print("tree:", tree)
print("총비용:", sum(d.values()))