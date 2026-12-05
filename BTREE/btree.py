
# 핵심 아이디어:
# 1. 하나의 노드에 여러 개의 key를 저장
# 2. 루트를 제외한 각 노드는 2~5개의 key를 가짐
# 3. 모든 리프 노드는 동일한 깊이를 유지
# 4. 삽입은 리프 노드에서 수행
# 5. 오버플로우 발생 시 재분배 또는 분할
# 6. 언더플로우 발생 시 재분배 또는 병합
#
# 시간복잡도 (K=5 기준):
# 검색: O(log n)
# 삽입: O(log n)
# 삭제: O(log n)


class Node:
    def __init__(self):
        self.keys = []
        self.children = []
        self.parent = None


class BTree:
    def __init__(self):
        self.root = Node()
        self.K = 5
        self.min_keys = self.K // 2

    # Search
    def BTreeSearch(self, x):
        node = self.root

        while node is not None:
            i = 0

            # 현재 노드에서 key의 위치 탐색
            while i < len(node.keys) and x > node.keys[i]:
                i += 1

            # 검색 성공
            if i < len(node.keys) and x == node.keys[i]:
                return node

            # 검색 실패
            if not node.children:
                return None

            # 해당 범위의 자식 노드로 이동
            node = node.children[i]

        return None

    # Insert
    def BTreeInsert(self, x):
        # 중복 key는 삽입하지 않음
        if self.BTreeSearch(x) is not None:
            return

        r = self.root

        # 삽입할 리프 노드 탐색
        while r.children:
            i = 0
            while i < len(r.keys) and x > r.keys[i]:
                i += 1
            r = r.children[i]

        # 리프 노드에 key 삽입
        i = 0
        while i < len(r.keys) and x > r.keys[i]:
            i += 1
        r.keys.insert(i, x)

        # 오버플로우 발생 시 처리
        if len(r.keys) > self.K:
            self.clearOverflow(r)

    # Overflow
    def clearOverflow(self, r):
        p = r.parent

        # 부모 노드가 있는 경우 형제 노드 확인
        if p is not None:
            i = p.children.index(r)

            # 왼쪽 형제에게 여유가 있는 경우
            if i > 0:
                left = p.children[i - 1]

                if len(left.keys) < self.K:
                    left.keys.append(p.keys[i - 1])
                    p.keys[i - 1] = r.keys.pop(0)

                    if r.children:
                        child = r.children.pop(0)
                        left.children.append(child)
                        child.parent = left
                    return

            # 오른쪽 형제에게 여유가 있는 경우
            if i < len(p.children) - 1:
                right = p.children[i + 1]

                if len(right.keys) < self.K:
                    right.keys.insert(0, p.keys[i])
                    p.keys[i] = r.keys.pop()

                    if r.children:
                        child = r.children.pop()
                        right.children.insert(0, child)
                        child.parent = right
                    return

        # 재분배가 불가능하면 노드 분할
        mid = len(r.keys) // 2
        middle_key = r.keys[mid]

        right = Node()
        right.keys = r.keys[mid + 1:]
        r.keys = r.keys[:mid]

        # 자식 노드도 함께 분할
        if r.children:
            right.children = r.children[mid + 1:]
            r.children = r.children[:mid + 1]

            for child in right.children:
                child.parent = right

        # 루트 노드를 분할하는 경우
        if p is None:
            p = Node()
            p.keys = [middle_key]
            p.children = [r, right]

            r.parent = p
            right.parent = p
            self.root = p

        # 일반 노드를 분할하는 경우
        else:
            i = p.children.index(r)
            p.keys.insert(i, middle_key)
            p.children.insert(i + 1, right)
            right.parent = p

            # 부모 노드의 오버플로우 처리
            if len(p.keys) > self.K:
                self.clearOverflow(p)

    # Delete
    def BTreeDelete(self, x):
        v = self.BTreeSearch(x)

        # 삭제할 key가 없는 경우
        if v is None:
            return

        i = v.keys.index(x)

        # 삭제할 key가 내부 노드에 있는 경우
        if v.children:
            r = v.children[i + 1]

            # 직후 원소를 가진 리프 노드 탐색
            while r.children:
                r = r.children[0]

            # 삭제할 key와 직후 원소 교체
            v.keys[i], r.keys[0] = r.keys[0], v.keys[i]
            v = r
            i = 0

        # 리프 노드에서 key 삭제
        v.keys.pop(i)

        # 언더플로우 발생 시 처리
        if len(v.keys) < self.min_keys:
            self.clearUnderflow(v)

    # Underflow
    def clearUnderflow(self, r):
        # 루트 노드의 key가 모두 삭제된 경우
        if r == self.root:
            if len(r.keys) == 0 and r.children:
                self.root = r.children[0]
                self.root.parent = None
            return

        p = r.parent
        i = p.children.index(r)

        # 왼쪽 형제로부터 key를 받을 수 있는 경우
        if i > 0:
            left = p.children[i - 1]

            if len(left.keys) > self.min_keys:
                r.keys.insert(0, p.keys[i - 1])
                p.keys[i - 1] = left.keys.pop()

                if left.children:
                    child = left.children.pop()
                    r.children.insert(0, child)
                    child.parent = r
                return

        # 오른쪽 형제로부터 key를 받을 수 있는 경우
        if i < len(p.children) - 1:
            right = p.children[i + 1]

            if len(right.keys) > self.min_keys:
                r.keys.append(p.keys[i])
                p.keys[i] = right.keys.pop(0)

                if right.children:
                    child = right.children.pop(0)
                    r.children.append(child)
                    child.parent = r
                return

        # 재분배가 불가능하면 왼쪽 형제와 병합
        if i > 0:
            left = p.children[i - 1]
            left.keys.append(p.keys.pop(i - 1))
            left.keys.extend(r.keys)

            for child in r.children:
                left.children.append(child)
                child.parent = left

            p.children.pop(i)

        # 왼쪽 형제가 없으면 오른쪽 형제와 병합
        else:
            right = p.children[i + 1]
            r.keys.append(p.keys.pop(i))
            r.keys.extend(right.keys)

            for child in right.children:
                r.children.append(child)
                child.parent = r

            p.children.pop(i + 1)

        # 부모 노드의 언더플로우 처리
        if len(p.keys) < self.min_keys:
            self.clearUnderflow(p)

    # Print Tree
    def print_tree(self, node, depth=0):
        # 깊이에 따라 들여쓰기하여 트리 구조 출력
        print("    " * depth + str(node.keys))

        for child in node.children:
            self.print_tree(child, depth + 1)


if __name__ == "__main__":
    tree = BTree()

    # ex1. 삽입 연산
    data = [10, 20, 30, 40, 50, 60, 70,
            80, 90, 100, 110, 120, 130, 140]

    for x in data:
        tree.BTreeInsert(x)

    print("ex1) B-Tree 삽입")
    print("삽입 데이터:", data)
    tree.print_tree(tree.root)

    # ex2. 검색 연산
    print("\nex2) B-Tree 검색")

    for x in [30, 90, 150]:
        if tree.BTreeSearch(x) is not None:
            print(x, ": 검색 성공")
        else:
            print(x, ": 검색 실패")

    # ex3. 삭제 연산
    print("\nex3) B-Tree 삭제")

    for x in [10, 20, 30, 40, 50, 60]:
        tree.BTreeDelete(x)
        print("\n삭제한 key:", x)
        tree.print_tree(tree.root)