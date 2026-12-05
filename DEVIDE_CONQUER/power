
# 핵심 아이디어:
# 1. 기본 반복문은 지수만큼 곱셈을 반복
# 2. 분할정복은 지수를 절반으로 나누어 계산
# 3. 지수가 짝수인지 홀수인지에 따라 계산 방법을 구분

# 시간복잡도:
# 기본 반복문: O(n)
# 분할정복 재귀: O(log n)
# 분할정복 반복문: O(log n)


# 1. 기본 반복문 방식
def Power(base, exp):
    result = 1

    for _ in range(exp):
        result *= base

    return result


# 2. 분할정복 재귀 방식
def Power_recursive(base, exp):
    if exp == 1:
        return base
    if exp == 0:
        return 1

    # 지수를 절반으로 나누어 계산
    base2 = Power_recursive(base, exp//2)

    if exp % 2 == 0:
        return base2 * base2
    else:
        return base2 * base2 * base


# 3. 분할정복 반복문 방식
def Power_iterative(base, exp):
    result = 1

    while exp > 0:

        # 지수가 홀수이면 현재 밑을 결과에 곱함
        if exp % 2 == 1:
            result *= base

        # 밑을 제곱하고 지수를 절반으로 줄임
        base *= base
        exp //= 2

    return result


print("ex1) 2^10")
print("기본 반복문:", Power(2, 10))
print("분할정복 재귀:", Power_recursive(2, 10))
print("분할정복 반복문:", Power_iterative(2, 10))


print("ex2) 3^7")
print("기본 반복문:", Power(3, 7))
print("분할정복 재귀:", Power_recursive(3, 7))
print("분할정복 반복문:", Power_iterative(3, 7))


print("ex3) 5^0")
print("기본 반복문:", Power(5, 0))
print("분할정복 재귀:", Power_recursive(5, 0))
print("분할정복 반복문:", Power_iterative(5, 0))