
# 핵심 아이디어:
# 1. 행렬의 좌상단에서 우하단까지 이동
# 2. 오른쪽과 아래쪽으로만 이동 가능
# 3. 위쪽과 왼쪽 경로의 비용 중 작은 값을 선택
# 4. DP 방식은 이전에 계산한 최소 비용을 테이블에 저장

# 시간복잡도:
# 재귀 방식: O(2^(i+j))
# DP 방식: O(n^2)


# 1. 재귀 방식
def matrixPath_recursive(m, i, j):

    # 시작 위치인 경우
    if i == 1 and j == 1:
        return m[i-1][j-1]

    # 첫 번째 행인 경우
    elif i == 1:
        return matrixPath_recursive(m, 1, j-1) + m[i-1][j-1]

    # 첫 번째 열인 경우
    elif j == 1:
        return matrixPath_recursive(m, i-1, 1) + m[i-1][j-1]

    # 위쪽과 왼쪽 경로 중 최소 비용 선택
    else:
        return min(matrixPath_recursive(m, i-1, j),
                   matrixPath_recursive(m, i, j-1)) + m[i-1][j-1]


# 2. Dynamic Programming 방식
def matrixPath(m):
    n = len(m)

    # 최소 비용을 저장할 테이블 생성
    c = [[0] * (n+1) for _ in range(n+1)]

    c[1][1] = m[0][0]

    # 첫 번째 열의 누적 비용 계산
    for i in range(2, n+1):
        c[i][1] = m[i-1][0] + c[i-1][1]

    # 첫 번째 행의 누적 비용 계산
    for j in range(2, n+1):
        c[1][j] = m[0][j-1] + c[1][j-1]

    # 위쪽과 왼쪽 중 최소 비용을 선택하여 저장
    for i in range(2, n+1):
        for j in range(2, n+1):
            c[i][j] = m[i-1][j-1] + min(c[i-1][j], c[i][j-1])

    return c[n][n]


# 1. 4x4 행렬
ex1 = [
    [6, 7, 12, 5],
    [5, 3, 11, 18],
    [7, 17, 3, 3],
    [8, 10, 14, 9]
]

print("ex1)")
print("재귀 방식:", matrixPath_recursive(ex1, 4, 4))
print("DP 방식:", matrixPath(ex1))


# 2. 3x3 행렬
ex2 = [
    [1, 3, 5],
    [2, 1, 4],
    [6, 2, 1]
]

print("ex2)")
print("재귀 방식:", matrixPath_recursive(ex2, 3, 3))
print("DP 방식:", matrixPath(ex2))


# 3. 2x2 행렬
ex3 = [
    [3, 8],
    [2, 4]
]

print("ex3)")
print("재귀 방식:", matrixPath_recursive(ex3, 2, 2))
print("DP 방식:", matrixPath(ex3))