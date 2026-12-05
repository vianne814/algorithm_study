
# 핵심 아이디어:
# 1. 두 번째 원소부터 정렬을 시작
# 2. 현재 원소를 key에 저장
# 3. 앞쪽의 정렬된 원소들과 key의 크기를 비교
# 4. key보다 큰 원소들을 오른쪽으로 한 칸씩 이동
# 5. key를 알맞은 위치에 삽입

# 시간복잡도:
# 최선: O(n)
# 평균: O(n^2)
# 최악: O(n^2)


def insertion_sort(arr):

    # 두 번째 원소부터 마지막 원소까지 반복
    for i in range(1, len(arr)):

        # 삽입할 원소 저장
        key = arr[i]

        # key 바로 앞 원소의 인덱스
        j = i-1

        # key보다 큰 원소들을 오른쪽으로 한 칸씩 이동
        while j >= 0 and key < arr[j]:
            arr[j + 1] = arr[j]
            j -= 1

        # key를 알맞은 위치에 삽입
        arr[j + 1] = key

    return arr


print("ex1)")
arr = [2, 5, 7, 9, 6, 8, 1, 3, 4]
print("정렬 전:", arr)
print("정렬 후:", insertion_sort(arr))

print("ex2)")
arr = [9, 7, 5, 3, 1]
print("정렬 전:", arr)
print("정렬 후:", insertion_sort(arr))

print("ex3)")
arr = [4, 2, 4, 1, 3, 2]
print("정렬 전:", arr)
print("정렬 후:", insertion_sort(arr))