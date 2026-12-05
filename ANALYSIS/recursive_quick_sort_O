
# 핵심 아이디어:
# 1. 배열의 가운데 위치에 있는 원소를 pivot으로 선택
# 2. pivot보다 작은 원소들을 left에 저장
# 3. pivot과 같은 원소들을 middle에 저장
# 4. pivot보다 큰 원소들을 right에 저장
# 5. left와 right를 재귀적으로 정렬한 후 결합

# 시간복잡도:
# 균등 분할: O(n log n)
# 평균: O(n log n)
# 최악: O(n^2)
# 균등 분할: T(n) = 2T(n/2) + cn
# 최악의 경우: T(n) = T(n-1) + cn


def quick_sort(arr):

    # 배열의 원소가 1개 이하이면 재귀 호출 종료
    if len(arr) <= 1:
        return arr

    # 배열의 가운데 위치에 있는 원소를 pivot으로 선택
    pivot = arr[len(arr) // 2]

    # pivot보다 작은 원소들
    left = [x for x in arr if x < pivot]

    # pivot과 같은 원소들
    middle = [x for x in arr if x == pivot]

    # pivot보다 큰 원소들
    right = [x for x in arr if x > pivot]

    # left와 right를 재귀적으로 정렬한 후 결합
    return quick_sort(left) + middle + quick_sort(right)


print("ex1)")
arr = [9, 8, 6, 12, 5, 7, 4, 10, 1, 14, 17, 20, 3, 11, 15]
print("정렬 전:", arr)
print("정렬 후:", quick_sort(arr))

print("ex2)")
arr = [9, 7, 5, 3, 1]
print("정렬 전:", arr)
print("정렬 후:", quick_sort(arr))

print("ex3)")
arr = [4, 2, 4, 1, 3, 2]
print("정렬 전:", arr)
print("정렬 후:", quick_sort(arr))