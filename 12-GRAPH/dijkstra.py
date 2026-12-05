
# 핵심 아이디어:
# 1. 시작 정점에서 각 정점까지의 최단 거리를 계산
# 2. d[v]에 시작 정점부터 정점 v까지의 최소 비용을 저장
# 3. prev[v]에 최단 경로상의 이전 정점을 저장
# 4. 아직 방문하지 않은 정점 중 비용이 가장 작은 정점 선택
# 5. 인접 정점의 누적 비용을 비교하여 d와 prev를 갱신

# 시간복잡도: O(V^2)


def Dijkstra(G, r):
    V = set(G.keys())
    S = set()

    d = {}
    prev = {}

    # 최단 거리와 이전 정점 초기화
    for u in V:
        d[u] = float('inf')
        prev[u] = None

    # 시작 정점의 비용을 0으로 설정
    d[r] = 0

    while S != V:

        # 방문하지 않은 정점 중 최소 비용 정점 선택
        u = min(V - S, key=lambda v: d[v])

        # 연결되지 않은 정점은 탐색 종료
        if d[u] == float('inf'):
            break

        S.add(u)

        # 인접 정점의 최단 거리 갱신
        for v, weight in G[u]:

            if v not in S and d[u] + weight < d[v]:
                d[v] = d[u] + weight
                prev[v] = u

    return S, d, prev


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
S, d, prev = Dijkstra(G, 'B')

print("시작 정점: B")

# 각 정점까지의 최단 거리와 이전 정점 출력
for v in sorted(S):
    print(v, "최단 거리:", d[v], "이전 정점:", prev[v])


# 실제 최단 경로 출력
for v in sorted(S):
    path = []
    current = v

    # 이전 정점을 따라 시작 정점까지 역추적
    while current is not None:
        path.append(current)
        current = prev[current]

    path.reverse()

    print(" -> ".join(path), ":", d[v])