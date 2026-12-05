
# 핵심 아이디어:
# 1. 행렬을 곱하는 순서에 따라 필요한 곱셈 횟수가 달라짐
# 2. 분할 위치 k에 따라 왼쪽과 오른쪽 행렬의 곱셈 비용을 계산
# 3. 가능한 분할 위치 중 최소 비용을 선택
# 4. DP 방식은 부분 문제의 최소 비용을 테이블에 저장하여 재사용

# 시간복잡도:
# 재귀 방식: O(3^n)
# DP 방식: O(n^3)


# 1. 재귀 방식
def rMatrixChain(p, i, j):

    # 행렬이 하나이면 곱셈 비용은 0
    if i == j:
        return 0

    minimum = float('inf')

    # 가능한 모든 분할 위치에서 비용 계산
    for k in range(i, j):
        q = rMatrixChain(p, i, k) + rMatrixChain(p, k+1, j) \
            + p[i-1] * p[k] * p[j]

        if q < minimum:
            minimum = q

    return minimum


# 2. Dynamic Programming 방식
def matrixChain(p):
    n = len(p) - 1

    # 최소 곱셈 비용을 저장할 테이블 생성
    m = [[0] * (n+1) for _ in range(n+1)]

    # 행렬이 하나인 경우 비용은 0
    for i in range(1, n+1):
        m[i][i] = 0

    # 행렬 구간의 크기를 점차 증가
    for r in range(1, n):
        for i in range(1, n-r+1):
            j = i+r
            m[i][j] = float('inf')

            # 모든 분할 위치 k에 대한 비용 비교
            for k in range(i, j):
                q = m[i][k] + m[k+1][j] \
                    + p[i-1] * p[k] * p[j]

                if q < m[i][j]:
                    m[i][j] = q

    return m[1][n]


# 1. 행렬 3개
# A: 10x100, B: 100x5, C: 5x50
p = [10, 100, 5, 50]

print("ex1)")
print("행렬 차원:", p)
print("재귀 방식:", rMatrixChain(p, 1, len(p)-1))
print("DP 방식:", matrixChain(p))


# 2. 행렬 4개
# A: 10x20, B: 20x30, C: 30x40, D: 40x30
p = [10, 20, 30, 40, 30]

print("ex2)")
print("행렬 차원:", p)
print("재귀 방식:", rMatrixChain(p, 1, len(p)-1))
print("DP 방식:", matrixChain(p))


# 3. 행렬 6개
# A: 4x5, B: 5x9, C: 9x8
# D: 8x10, E: 10x100, F: 100x5
p = [4, 5, 9, 8, 10, 100, 5]

print("ex3)")
print("행렬 차원:", p)
print("재귀 방식:", rMatrixChain(p, 1, len(p)-1))
print("DP 방식:", matrixChain(p))