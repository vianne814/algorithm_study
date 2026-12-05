
# 핵심 아이디어:
# 1. 배열을 가운데 인덱스를 기준으로 두 부분으로 분할
# 2. 각각의 부분 배열을 재귀적으로 정렬
# 3. 두 부분 배열의 원소를 비교하여 작은 원소부터 tmp에 저장
# 4. 남은 원소들을 tmp에 저장
# 5. tmp에 저장된 원소들을 원래 배열에 복사
#
# 시간복잡도:
# 최선: O(n log n)
# 평균: O(n log n)
# 최악: O(n log n)
# T(n) = 2T(n/2) + 2n


# 병합 정렬
def mergeSort(A, p, r):

    # 정렬할 배열의 원소가 2개 이상인 경우
    if p < r:

        # 가운데 인덱스 계산
        q = (p+r)//2

        # 왼쪽 부분 배열 재귀 정렬
        mergeSort(A, p, q)

        # 오른쪽 부분 배열 재귀 정렬
        mergeSort(A, q+1, r)

        # 정렬된 두 부분 배열 병합
        merge(A, p, q, r)


# 두 부분 배열 병합
def merge(A, p, q, r):

    # 왼쪽 부분 배열의 시작 인덱스
    i = p

    # 오른쪽 부분 배열의 시작 인덱스
    j = q+1

    # 임시 배열의 시작 인덱스
    t = 0

    # 병합 결과를 저장할 임시 배열 생성
    tmp = [0] * (r-p+1)

    # 두 부분 배열에 비교할 원소가 남아 있는 경우
    while i <= q and j <= r:

        # 왼쪽 원소가 작거나 같으면 tmp에 저장
        if A[i] <= A[j]:
            tmp[t] = A[i]
            t += 1
            i += 1

        # 오른쪽 원소가 작으면 tmp에 저장
        else:
            tmp[t] = A[j]
            t += 1
            j += 1

    # 왼쪽 부분 배열에 원소가 남은 경우
    while i <= q:
        tmp[t] = A[i]
        t += 1
        i += 1

    # 오른쪽 부분 배열에 원소가 남은 경우
    while j <= r:
        tmp[t] = A[j]
        t += 1
        j += 1

    # 원래 배열에 복사하기 위한 인덱스 초기화
    i = p
    t = 0

    # 병합 결과를 원래 배열에 복사
    while i <= r:
        A[i] = tmp[t]
        i += 1
        t += 1


print("ex1)")
A = [31, 3, 65, 73, 8, 11, 20, 29, 48, 15]
print("정렬 전:", A)
mergeSort(A, 0, len(A)-1)
print("정렬 후:", A)


print("ex2)")
A = [9, 7, 5, 3, 1]
print("정렬 전:", A)
mergeSort(A, 0, len(A)-1)
print("정렬 후:", A)


print("ex3)")
A = [1, 2, 3, 4, 5]
print("정렬 전:", A)
mergeSort(A, 0, len(A)-1)
print("정렬 후:", A)