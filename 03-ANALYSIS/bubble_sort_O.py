# 핵심 아이디어:
# 1. 인접한 두 원소의 크기를 비교
# 2. 앞의 원소가 더 크면 두 원소의 위치를 교환
# 3. 반복할 때마다 가장 큰 원소가 뒤쪽에 배치
# 4. 모든 원소가 정렬될 때까지 반복

# 시간복잡도:
# 최선: O(n^2)
# 평균: O(n^2)
# 최악: O(n^2)


def bubble_sort(arr):

    n = len(arr)

    # 전체 배열에 대해 반복
    for i in range(n):

        # 이미 정렬된 뒤쪽 i개의 원소는 비교에서 제외
        for j in range(n-i-1):

            # 앞의 원소가 뒤의 원소보다 크면 위치 교환
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]

    return arr


print("ex1)")
arr = [5, 1, 6, 4, 2, 3]
print("정렬 전:", arr)
print("정렬 후:", bubble_sort(arr))

print("ex2)")
arr = [9, 7, 5, 3, 1]
print("정렬 전:", arr)
print("정렬 후:", bubble_sort(arr))

print("ex3)")
arr = [4, 2, 4, 1, 3, 2]
print("정렬 전:", arr)
print("정렬 후:", bubble_sort(arr))
