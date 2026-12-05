
# 핵심 아이디어:
# 1. 주어진 배열을 최대 힙(Max Heap)으로 구성
# 2. 루트 노드의 최대 원소를 삭제하고 반환
# 3. 반환된 최대 원소를 배열의 마지막 위치에 저장
# 4. 힙의 크기를 1씩 감소시키면서 반복
# 5. 모든 원소를 오름차순으로 정렬
#
# 시간복잡도:
# 최선: O(n log n)
# 평균: O(n log n)
# 최악: O(n log n)



# 스며내리기
def percolateDown(A, k, n):

    # 왼쪽 자식 노드의 인덱스
    child = 2*k+1

    # 오른쪽 자식 노드의 인덱스
    right = 2*k+2

    # 왼쪽 자식 노드가 존재하는 경우
    if child <= n-1:

        # 오른쪽 자식이 존재하고 왼쪽 자식보다 큰 경우
        if right <= n-1 and A[child] < A[right]:

            # 두 자식 중 더 큰 원소의 인덱스 저장
            child = right

        # 부모 노드보다 자식 노드가 큰 경우
        if A[k] < A[child]:

            # 부모 노드와 자식 노드의 위치 교환
            tmp = A[k]
            A[k] = A[child]
            A[child] = tmp

            # 이동한 위치에서 재귀적으로 스며내리기
            percolateDown(A, child, n)


# 힙 구성
def buildHeap(A):

    # 배열의 원소 개수
    n = len(A)

    # 마지막 부모 노드부터 루트 노드까지 반복
    for i in range((n-2)//2, -1, -1):

        # 각 노드에서 스며내리기 수행
        percolateDown(A, i, n)


# 힙에서 최대 원소 삭제
def deleteMax(A, n):

    # 루트 노드의 최대 원소 저장
    max = A[0]

    # 힙의 마지막 원소를 루트 노드로 이동
    A[0] = A[n-1]

    # 힙의 크기를 1 감소
    n -= 1

    # 루트 노드에서 스며내리기 수행
    percolateDown(A, 0, n)

    # 삭제한 최대 원소 반환
    return max


# 힙 정렬
def heapSort(A):

    # 배열의 원소 개수
    n = len(A)

    # 주어진 배열을 최대 힙으로 구성
    buildHeap(A)

    # 배열의 마지막 인덱스부터 1까지 반복
    for i in range(n-1, 0, -1):

        # 최대 원소를 삭제하여 배열의 뒤쪽에 저장
        A[i] = deleteMax(A, i+1)


print("ex1)")
A = [4, 2, 8, 7, 3, 3, 5, 1, 9]
print("정렬 전:", A)
heapSort(A)
print("정렬 후:", A)


print("ex2)")
A = [9, 7, 5, 3, 1]
print("정렬 전:", A)
heapSort(A)
print("정렬 후:", A)


print("ex3)")
A = [1, 2, 3, 4, 5]
print("정렬 전:", A)
heapSort(A)
print("정렬 후:", A)