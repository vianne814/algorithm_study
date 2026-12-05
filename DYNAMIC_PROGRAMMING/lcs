# 핵심 아이디어:
# 1. 두 문자열에서 순서가 유지되는 최장 공통 부분 수열을 찾음
# 2. 문자가 일치하면 대각선의 값에 1을 더함
# 3. 문자가 일치하지 않으면 위쪽과 왼쪽 중 큰 값을 선택
# 4. DP 테이블을 역추적하여 실제 LCS 문자열을 구함

# 시간복잡도:
# 재귀 방식: O(2^(m+n))
# DP 방식: O(mn)
# 문자열 역추적: O(m+n)


# 1. 재귀 방식
def LCS_recursive(X, Y, m, n):

    if m == 0 or n == 0:
        return 0

    # 마지막 문자가 동일한 경우
    elif X[m-1] == Y[n-1]:
        return LCS_recursive(X, Y, m-1, n-1) + 1

    else:
        return max(LCS_recursive(X, Y, m-1, n),
                   LCS_recursive(X, Y, m, n-1))


# 2. Dynamic Programming 방식
def LCS(X, Y):

    # 두 문자열의 길이
    m = len(X)
    n = len(Y)

    # DP 테이블 생성
    dp = [[None]*(n+1) for i in range(m+1)]

    # Bottom-up 방식으로 DP 테이블 계산
    for i in range(m+1):
        for j in range(n+1):

            if i == 0 or j == 0:
                dp[i][j] = 0

            elif X[i-1] == Y[j-1]:
                dp[i][j] = dp[i-1][j-1] + 1

            else:
                dp[i][j] = max(dp[i-1][j], dp[i][j-1])

    # 3. 실제 LCS 문자열 추출
    index = dp[m][n]

    # LCS 문자를 저장할 리스트 생성
    lcs = [""] * (index+1)
    lcs[index] = ""

    # DP 테이블의 우하단에서 시작
    i = m
    j = n

    while i > 0 and j > 0:

        # 문자가 동일하면 LCS에 저장하고 대각선으로 이동
        if X[i-1] == Y[j-1]:
            lcs[index-1] = X[i-1]
            i -= 1
            j -= 1
            index -= 1

        # 위쪽 값이 더 크면 위쪽으로 이동
        elif dp[i-1][j] > dp[i][j-1]:
            i -= 1

        # 왼쪽 값이 더 크거나 같으면 왼쪽으로 이동
        else:
            j -= 1

    # LCS 길이와 문자열 반환
    return dp[m][n], ''.join(lcs)


# 1. 영어 문자열 비교
X = "ABCDEF"
Y = "ACE"

print("ex1)")
print("문자열 X:", X)
print("문자열 Y:", Y)
print("재귀 방식:", LCS_recursive(X, Y, len(X), len(Y)))
length, string = LCS(X, Y)
print("DP 방식:", length)
print("LCS 문자열:", string)


# 2. 순서가 다른 문자열 비교
X = "AGGTAB"
Y = "GXTXAYB"

print("ex2)")
print("문자열 X:", X)
print("문자열 Y:", Y)
print("재귀 방식:", LCS_recursive(X, Y, len(X), len(Y)))
length, string = LCS(X, Y)
print("DP 방식:", length)
print("LCS 문자열:", string)


# 3. 공통 문자가 없는 경우
X = "ABC"
Y = "XYZ"

print("ex3)")
print("문자열 X:", X)
print("문자열 Y:", Y)
print("재귀 방식:", LCS_recursive(X, Y, len(X), len(Y)))
length, string = LCS(X, Y)
print("DP 방식:", length)
print("LCS 문자열:", string)