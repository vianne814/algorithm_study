# 핵심 아이디어:
# 1. 리스트를 절반으로 나눔
# 2. 각각의 리스트를 재귀적으로 정렬
# 3. 정렬된 두 리스트를 하나로 병합


def merge_sort(arr):
    if len(arr) <= 1:
        return arr

    # 분할(Divide)
    mid = len(arr) // 2
    left = arr[:mid]
    right = arr[mid:]

    # 정복(Conquer)
    left = merge_sort(left)
    right = merge_sort(right)

    # 결합(Combine)
    return merge(left, right)


def merge(left, right):
    merged = list()

    # 두 리스트의 첫 번째 원소를 비교
    while left and right:
        if left[0] < right[0]:
            merged.append(left.pop(0))
        else:
            merged.append(right.pop(0))

    # 남은 원소를 병합
    if left:
        merged += left
    if right:
        merged += right

    return merged


ex1 = [38, 27, 43, 3, 9, 82, 10]

print("ex1)")
print("정렬 전:", ex1)
print("정렬 후:", merge_sort(ex1))


ex2 = [9, 8, 7, 6, 5, 4, 3]

print("ex2)")
print("정렬 전:", ex2)
print("정렬 후:", merge_sort(ex2))


ex3 = [5, 2, 8, 2, 1, 5]

print("ex3)")
print("정렬 전:", ex3)
print("정렬 후:", merge_sort(ex3))
