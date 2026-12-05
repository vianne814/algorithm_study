
# 핵심 아이디어:
# 1. 완전 이진 트리를 리스트로 표현
# 2. 인덱스를 이용하여 부모와 자식 노드의 위치 계산
# 3. 삽입 시 마지막 위치에 데이터를 추가한 후 부모와 비교
# 4. 삭제 시 루트 노드를 제거하고 마지막 노드를 루트로 이동
# 5. 부모와 자식 노드를 비교하여 Min Heap의 조건 유지


class MinHeap:

    def __init__(self):
        self.heap = []

    # 왼쪽 자식 노드의 인덱스
    def left_child(self, k):
        return 2*k + 1

    # 오른쪽 자식 노드의 인덱스
    def right_child(self, k):
        return 2*k + 2

    # 부모 노드의 인덱스
    def parent(self, k):
        return (k-1)//2

    # 데이터 삽입
    def insert(self, key):

        # 리스트의 마지막 위치에 데이터 추가
        self.heap.append(key)
        k = len(self.heap) - 1

        # 부모 노드와 비교하며 위쪽으로 이동
        while k > 0:
            p = self.parent(k)

            # 부모 노드가 작거나 같으면 반복 종료
            if self.heap[p] <= self.heap[k]:
                break

            # 부모 노드와 현재 노드의 위치 교환
            self.heap[p], self.heap[k] = self.heap[k], self.heap[p]

            k = p

    # 최솟값 삭제
    def delete(self):

        # 빈 히프이면 None 반환
        if not self.heap:
            return None

        # 루트 노드의 최솟값 저장
        min_value = self.heap[0]

        # 마지막 노드 제거
        last = self.heap.pop()

        # 노드가 남아 있는 경우 마지막 노드를 루트로 이동
        if self.heap:
            self.heap[0] = last
            k = 0

            while True:
                left = self.left_child(k)
                right = self.right_child(k)
                smallest = k

                # 왼쪽 자식 노드와 비교
                if left < len(self.heap) and \
                   self.heap[left] < self.heap[smallest]:
                    smallest = left

                # 오른쪽 자식 노드와 비교
                if right < len(self.heap) and \
                   self.heap[right] < self.heap[smallest]:
                    smallest = right

                # 현재 노드가 가장 작으면 반복 종료
                if smallest == k:
                    break

                # 현재 노드와 가장 작은 자식 노드의 위치 교환
                self.heap[k], self.heap[smallest] = \
                    self.heap[smallest], self.heap[k]

                k = smallest

        return min_value


# 1. 부모 및 자식 노드의 인덱스 확인
h = MinHeap()
h.heap = [2, 7, 52, 13, 8, 67, 161, 17, 43, 88, 37]

k = 4

print("ex1)")
print("Heap:", h.heap)
print("현재 노드 인덱스:", k)
print("부모 노드 인덱스:", h.parent(k))
print("왼쪽 자식 인덱스:", h.left_child(k))
print("오른쪽 자식 인덱스:", h.right_child(k))


# 2. Min Heap에 데이터 삽입
h = MinHeap()
h.heap = [2, 8, 52, 13, 37, 67, 161, 17, 43, 88]

print("ex2)")
print("삽입 전:", h.heap)

h.insert(7)

print("삽입 후:", h.heap)


# 3. Min Heap에서 최솟값 삭제
h = MinHeap()
h.heap = [2, 7, 52, 13, 8, 67, 161, 17, 43, 88, 37]

print("ex3)")
print("삭제 전:", h.heap)
print("삭제된 값:", h.delete())
print("삭제 후:", h.heap)
