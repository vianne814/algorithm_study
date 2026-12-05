# 핵심 아이디어:
# 1. 인접한 두 원소의 크기를 비교
# 2. 앞의 원소가 더 크면 두 원소의 위치를 교환
# 3. 가장 큰 원소를 배열의 뒤쪽에 배치
# 4. 정렬된 원소를 제외하고 반복
# 5. 정렬 여부를 확인하는 방식은 교환이 발생하지 않으면 정렬 종료


# 기본 버블 정렬
# 시간복잡도:
# 최선: O(n^2)
# 평균: O(n^2)
# 최악: O(n^2)

def bubbleSort(A, n):

    # 마지막 인덱스부터 1까지 반복
    for last in range(n-1, 0, -1):

        # 정렬되지 않은 범위에서 인접한 원소 비교
        for i in range(last):

            # 앞의 원소가 뒤의 원소보다 크면 위치 교환
            if A[i] > A[i+1]:
                tmp = A[i]
                A[i] = A[i+1]
                A[i+1] = tmp


# 정렬 여부 확인 후 버블 정렬
# 시간복잡도:
# 최선: O(n)
# 평균: O(n^2)
# 최악: O(n^2)
# 이미 정렬된 배열은 한 번의 반복으로 정렬 종료

def bubbleSort2(A, n):

    # 정렬 여부를 나타내는 변수
    sorted = False

    # 마지막 인덱스부터 1까지 반복
    for last in range(n-1, 0, -1):

        # 교환이 발생하지 않았다고 가정
        sorted = True

        # 정렬되지 않은 범위에서 인접한 원소 비교
        for i in range(last):

            # 앞의 원소가 뒤의 원소보다 크면 위치 교환
            if A[i] > A[i+1]:
                tmp = A[i]
                A[i] = A[i+1]
                A[i+1] = tmp

                # 교환이 발생했으므로 False로 변경
                sorted = False

        # 교환이 발생하지 않으면 정렬 종료
        if sorted == True:
            return


print("ex1)")
A = [3, 31, 48, 73, 8, 11, 20, 29, 65, 15]
B = A.copy()

print("정렬 전:", A)

bubbleSort(A, len(A))
bubbleSort2(B, len(B))

print("기본 버블 정렬:", A)
print("정렬 여부 확인 후 버블 정렬:", B)


print("ex2)")
A = [9, 7, 5, 3, 1]
B = A.copy()

print("정렬 전:", A)

bubbleSort(A, len(A))
bubbleSort2(B, len(B))

print("기본 버블 정렬:", A)
print("정렬 여부 확인 후 버블 정렬:", B)


print("ex3)")
A = [1, 2, 3, 4, 5]
B = A.copy()

print("정렬 전:", A)

bubbleSort(A, len(A))
bubbleSort2(B, len(B))

print("기본 버블 정렬:", A)
print("정렬 여부 확인 후 버블 정렬:", B)