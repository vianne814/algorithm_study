
# 핵심 아이디어:
# 1. 0과 1을 반전시킨 문자열을 기존 문자열 뒤에 추가
# 2. 리스트 방식은 문자열을 직접 생성하여 값을 찾음
# 3. 분할정복 방식은 인덱스의 홀수, 짝수 여부를 이용
# 4. 인덱스를 절반으로 줄이며 재귀적으로 값을 계산

# 시간복잡도:
# 리스트 방식: O(n)
# 분할정복 재귀 방식: O(log n)


# 1. 리스트 방식
def ThueMorse_list(idx):

    morse = [0, 1]
    j = 2

    # 원하는 인덱스까지 문자열 생성
    while j <= idx:
        morse += [1-x for x in morse]
        j *= 2

    return morse[idx]


# 2. 분할정복 재귀 방식
def ThueMorse(idx):

    if idx == 0:
        return 0
    if idx == 1:
        return 1

    # 인덱스가 짝수인 경우
    if idx % 2 == 0:
        return ThueMorse(idx//2)

    # 인덱스가 홀수인 경우
    else:
        return 1-ThueMorse(idx//2)


print("ex1)")
print("인덱스:", 5)
print("리스트 방식:", ThueMorse_list(5))
print("분할정복 방식:", ThueMorse(5))


print("ex2)")
print("인덱스:", 12)
print("리스트 방식:", ThueMorse_list(12))
print("분할정복 방식:", ThueMorse(12))


print("ex3)")
print("인덱스:", 15)
print("리스트 방식:", ThueMorse_list(15))
print("분할정복 방식:", ThueMorse(15))