# 핵심 아이디어:
# 1. 피보나치 수열을 행렬의 거듭제곱으로 표현
# 2. 분할정복을 이용하여 행렬의 지수를 절반으로 줄임
# 3. 행렬 곱셈을 통해 피보나치 수를 계산

# 시간복잡도: O(log n)

import numpy as np


# 행렬 곱셈
def matrix_Multiply(A, B):
    
    #  np.matmul(): 두 행렬의 행렬 곱셈을 수행, np.array(): Python 리스트를 NumPy 배열로 변환
    res = np.matmul(np.array(A), np.array(B)) 
    
    # tolist(): NumPy 배열을 Python 리스트로 변환
    return res.tolist()


# 행렬 거듭제곱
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


# 피보나치 수 계산
def Fibonacci(n):

    if n == 0:
        return 0

    if n == 1 or n == 2:
        return 1

    X = [[1, 1], [1, 0]]
    Y = matrix_Power(X, n-1)

    return Y[0][0]


print("ex1)")
print("Fibonacci(5):", Fibonacci(5))


print("ex2)")
print("Fibonacci(10):", Fibonacci(10))


print("ex3)")
print("Fibonacci(20):", Fibonacci(20))
