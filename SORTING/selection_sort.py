
# 핵심 아이디어:
# 1. 정렬되지 않은 배열에서 가장 큰 원소를 탐색
# 2. 가장 큰 원소와 마지막 원소의 위치를 교환
# 3. 정렬된 마지막 원소를 제외하고 탐색 범위를 줄임
# 4. 모든 원소가 정렬될 때까지 반복
#
# 시간복잡도:
# 최선: O(n^2)
# 평균: O(n^2)
# 최악: O(n^2)

def selectionSort(A, n):

    # 마지막 인덱스부터 1까지 반복
    for last in range(n-1, 0, -1):

        # 최댓값을 가진 원소의 인덱스 초기화
        k = 0

        # A[0]부터 A[last]까지 최댓값 탐색
        for i in range(1, last+1):
            if A[i] > A[k]:
                k = i

        # 최댓값과 마지막 원소의 위치 교환
        tmp = A[k]
        A[k] = A[last]
        A[last] = tmp


print("ex1)")
A = [8, 31, 48, 73, 3, 65, 20, 29, 11, 15]
print("정렬 전:", A)
selectionSort(A, len(A))
print("정렬 후:", A)

print("ex2)")
A = [9, 7, 5, 3, 1]
print("정렬 전:", A)
selectionSort(A, len(A))
print("정렬 후:", A)

print("ex3)")
A = [4, 2, 4, 1, 3, 2]
print("정렬 전:", A)
selectionSort(A, len(A))
print("정렬 후:", A)