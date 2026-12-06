# 핵심 아이디어:
# 1. 배열의 앞부분이 이미 정렬되어 있다고 가정
# 2. 삽입할 원소를 newitem에 저장
# 3. newitem보다 큰 원소들을 오른쪽으로 한 칸씩 이동
# 4. newitem을 적합한 위치에 삽입
# 5. 반복문 또는 재귀 호출을 이용하여 전체 배열 정렬

# 반복문 삽입 정렬
# 시간복잡도:
# 최선: O(n)
# 평균: O(n^2)
# 최악: O(n^2)

def insertionSort(A, n):

    # 두 번째 원소부터 마지막 원소까지 반복
    for i in range(1, n):

        # 삽입할 원소 저장
        newitem = A[i]

        # 삽입할 원소 바로 앞의 인덱스
        j = i-1

        # newitem보다 큰 원소들을 오른쪽으로 이동
        while j >= 0 and newitem < A[j]:
            A[j+1] = A[j]
            j -= 1

        # 적합한 위치에 newitem 삽입
        A[j+1] = newitem


# 재귀 삽입 정렬
# 시간복잡도:
# 최선: O(n)
# 평균: O(n^2)
# 최악: O(n^2)

def recursiveInsertionSort(A, n):

    # 배열의 원소가 2개 이상이면 정렬 수행
    if n > 1:

        # 마지막 원소를 제외한 앞부분을 재귀적으로 정렬
        recursiveInsertionSort(A, n-1)

        # 마지막 원소를 삽입할 원소로 저장
        newitem = A[n-1]

        # 삽입할 원소 바로 앞의 인덱스
        j = n-2

        # newitem보다 큰 원소들을 오른쪽으로 이동
        while j >= 0 and newitem < A[j]:
            A[j+1] = A[j]
            j -= 1

        # 적합한 위치에 newitem 삽입
        A[j+1] = newitem


print("ex1)")
A = [5, 2, 4, 3]
B = A.copy()

print("정렬 전:", A)

insertionSort(A, len(A))
recursiveInsertionSort(B, len(B))

print("반복문 삽입 정렬:", A)
print("재귀 삽입 정렬:", B)


print("ex2)")
A = [9, 7, 5, 3, 1]
B = A.copy()

print("정렬 전:", A)

insertionSort(A, len(A))
recursiveInsertionSort(B, len(B))

print("반복문 삽입 정렬:", A)
print("재귀 삽입 정렬:", B)


print("ex3)")
A = [1, 2, 3, 4, 5]
B = A.copy()

print("정렬 전:", A)

insertionSort(A, len(A))
recursiveInsertionSort(B, len(B))

print("반복문 삽입 정렬:", A)
print("재귀 삽입 정렬:", B)
