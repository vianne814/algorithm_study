
# 핵심 아이디어:
# 1. 기준 원소(Pivot)를 선택
# 2. 기준 원소보다 작은 원소는 왼쪽으로 이동
# 3. 기준 원소보다 크거나 같은 원소는 오른쪽으로 이동
# 4. 기준 원소를 적합한 위치에 배치
# 5. 왼쪽과 오른쪽 부분 배열을 재귀적으로 정렬

# 기본 퀵 정렬
# 시간복잡도:
# 최선: O(n log n)
# 평균: O(n log n)
# 최악: O(n^2)

def quickSort(A, p, r):

    # 정렬할 배열의 원소가 2개 이상인 경우
    if p < r:

        # 배열을 분할하고 기준 원소의 위치 반환
        q = partition(A, p, r)

        # 왼쪽 부분 배열 재귀 정렬
        quickSort(A, p, q-1)

        # 오른쪽 부분 배열 재귀 정렬
        quickSort(A, q+1, r)


# 배열 분할
def partition(A, p, r):

    # 마지막 원소를 기준 원소로 설정
    x = A[r]

    # 기준 원소보다 작은 원소들의 마지막 위치
    i = p-1

    # 시작 원소부터 기준 원소 바로 앞까지 비교
    for j in range(p, r):

        # 현재 원소가 기준 원소보다 작은 경우
        if A[j] < x:

            # 기준 원소보다 작은 원소의 구역 확장
            i += 1

            # A[i]와 A[j]의 위치 교환
            tmp = A[i]
            A[i] = A[j]
            A[j] = tmp

    # 기준 원소를 적합한 위치에 배치
    tmp = A[i+1]
    A[i+1] = A[r]
    A[r] = tmp

    # 기준 원소의 최종 위치 반환
    return i+1


# 랜덤 퀵 정렬
# 시간복잡도:
# 최선: O(n log n)
# 평균: O(n log n)
# 최악: O(n^2)
# 기준 원소를 무작위로 선택하여 불균등 분할 가능성을 줄임

import random

def quickSort2(A, p, r):

    # 정렬할 배열의 원소가 2개 이상인 경우
    if p < r:

        # p부터 r 사이의 인덱스를 무작위로 선택
        k = random.randint(p, r)

        # 선택한 원소를 배열의 마지막 원소와 교환
        tmp = A[k]
        A[k] = A[r]
        A[r] = tmp

        # 배열을 분할하고 기준 원소의 위치 반환
        q = partition(A, p, r)

        # 왼쪽 부분 배열 재귀 정렬
        quickSort2(A, p, q-1)

        # 오른쪽 부분 배열 재귀 정렬
        quickSort2(A, q+1, r)


print("ex1)")
A = [31, 8, 48, 73, 11, 3, 20, 29, 65, 15]
B = A.copy()

print("정렬 전:", A)

quickSort(A, 0, len(A)-1)
quickSort2(B, 0, len(B)-1)

print("기본 퀵 정렬:", A)
print("랜덤 퀵 정렬:", B)


print("ex2)")
A = [9, 7, 5, 3, 1]
B = A.copy()

print("정렬 전:", A)

quickSort(A, 0, len(A)-1)
quickSort2(B, 0, len(B)-1)

print("기본 퀵 정렬:", A)
print("랜덤 퀵 정렬:", B)


print("ex3)")
A = [1, 2, 3, 4, 5]
B = A.copy()

print("정렬 전:", A)

quickSort(A, 0, len(A)-1)
quickSort2(B, 0, len(B)-1)

print("기본 퀵 정렬:", A)
print("랜덤 퀵 정렬:", B)