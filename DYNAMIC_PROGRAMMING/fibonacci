
# 핵심 아이디어:
# 1. 기본 재귀: 이전 두 피보나치 수를 재귀적으로 계산
# 2. Tabulation: 작은 문제부터 계산하여 테이블에 저장
# 3. Memoization: 재귀 호출 결과를 저장하고 재사용
# 4. 행렬 거듭제곱: 분할정복을 이용하여 행렬의 지수를 절반씩 감소

# 시간복잡도:
# 기본 재귀: O(2^n)
# Tabulation: O(n)
# Memoization: O(n)
# 행렬 거듭제곱: O(log n)

import numpy as np


# 1. 기본 재귀 방식
def Fibonacci_recursive(n):
    if n == 0:
        return 0
    if n == 1 or n == 2:
        return 1

    return Fibonacci_recursive(n-1) + Fibonacci_recursive(n-2)


# 2. Tabulation 방식 (Bottom-up)
def Fibonacci_tabulation(n):
    if n <= 1:
        return n

    FT = [0] * (n+1)
    FT[1] = 1

    # 이전 계산 결과를 이용하여 순차적으로 저장
    for i in range(2, n+1):
        FT[i] = FT[i-1] + FT[i-2]

    return FT[n]


# 3. Memoization 방식 (Top-down)
def Fibonacci_memoization(n, memo):
    if n <= 1:
        return n

    # 이미 계산된 값이 있으면 재사용
    if memo[n] != -1:
        return memo[n]

    # 계산 결과를 memo에 저장
    memo[n] = Fibonacci_memoization(n-1, memo) + Fibonacci_memoization(n-2, memo)

    return memo[n]


# 4. 행렬 거듭제곱 방식
def matrix_Multiply(A, B):
    res = np.matmul(np.array(A), np.array(B))
    return res.tolist()


def matrix_Power(A, n):
    if n > 1:

        # 지수를 절반으로 나누어 계산
        A = matrix_Power(A, n//2)
        A = matrix_Multiply(A, A)

        # 지수가 홀수이면 기본 행렬을 한 번 더 곱함
        if n % 2:
            B = [[1, 1], [1, 0]]
            A = matrix_Multiply(A, B)

    return A


def Fibonacci_matrix(n):
    if n == 0:
        return 0
    if n == 1 or n == 2:
        return 1

    X = [[1, 1], [1, 0]]
    Y = matrix_Power(X, n-1)

    return Y[0][0]


# 1. Fibonacci(5)
memo = [0, 1] + [-1] * 100

print("ex1)")
print("기본 재귀:", Fibonacci_recursive(5))
print("Tabulation:", Fibonacci_tabulation(5))
print("Memoization:", Fibonacci_memoization(5, memo))
print("행렬 거듭제곱:", Fibonacci_matrix(5))


# 2. Fibonacci(10)
memo = [0, 1] + [-1] * 100

print("ex2)")
print("기본 재귀:", Fibonacci_recursive(10))
print("Tabulation:", Fibonacci_tabulation(10))
print("Memoization:", Fibonacci_memoization(10, memo))
print("행렬 거듭제곱:", Fibonacci_matrix(10))


# 3. Fibonacci(20)
memo = [0, 1] + [-1] * 100

print("ex3)")
print("기본 재귀:", Fibonacci_recursive(20))
print("Tabulation:", Fibonacci_tabulation(20))
print("Memoization:", Fibonacci_memoization(20, memo))
print("행렬 거듭제곱:", Fibonacci_matrix(20))