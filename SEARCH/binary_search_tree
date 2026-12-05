
# 핵심 아이디어:
# 1. 현재 노드보다 작은 값은 왼쪽, 큰 값은 오른쪽에 저장
# 2. 검색할 값을 현재 노드의 key와 비교하며 탐색
# 3. 재귀 호출을 이용하여 삽입 및 삭제 수행
# 4. 삭제할 노드의 자식 수에 따라 삭제 방법을 구분
# 5. 중위 순회를 이용하여 데이터를 오름차순으로 출력

# 시간복잡도:
# 검색, 삽입, 삭제: O(h)
# 균형 트리: O(log n)
# 편향 트리: O(n)
# 중위 순회: O(n)


class TreeNode:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None


class BST:
    def __init__(self):
        self.root = None


    # --------------------------------
    # SEARCH
    # --------------------------------
    def search(self, key):
        return self._search_recursive(self.root, key)


    def _search_recursive(self, node, key):

        # 검색할 노드가 없거나 key가 일치하는 경우
        if node is None or key == node.key:
            return node

        # 현재 노드보다 작으면 왼쪽 subtree 탐색
        if key < node.key:
            return self._search_recursive(node.left, key)

        # 현재 노드보다 크면 오른쪽 subtree 탐색
        else:
            return self._search_recursive(node.right, key)


    # --------------------------------
    # INSERT
    # --------------------------------
    def insert(self, key):
        self.root = self._insert_recursive(self.root, key)


    def _insert_recursive(self, node, key):

        # 빈 위치에 새로운 노드 삽입
        if node is None:
            return TreeNode(key)

        if key < node.key:
            node.left = self._insert_recursive(node.left, key)

        elif key > node.key:
            node.right = self._insert_recursive(node.right, key)

        # 중복 key는 삽입하지 않음
        return node


    # --------------------------------
    # DELETE
    # --------------------------------
    def delete(self, key):
        self.root = self._delete_recursive(self.root, key)


    def _delete_recursive(self, node, key):

        # 삭제할 노드가 없는 경우
        if node is None:
            return None

        # 삭제할 key 탐색
        if key < node.key:
            node.left = self._delete_recursive(node.left, key)

        elif key > node.key:
            node.right = self._delete_recursive(node.right, key)

        # 삭제할 노드를 찾은 경우
        else:

            # Case 1: 왼쪽 자식이 없음
            if node.left is None:
                return node.right

            # Case 2: 오른쪽 자식이 없음
            if node.right is None:
                return node.left

            # Case 3: 자식이 두 개인 경우
            # 오른쪽 subtree에서 가장 작은 값(successor)을 찾음
            successor = self._find_min(node.right)

            # successor의 값을 현재 노드로 복사
            node.key = successor.key

            # successor 노드 삭제
            node.right = self._delete_recursive(
                node.right, successor.key
            )

        return node


    # --------------------------------
    # Minimum node
    # --------------------------------
    def _find_min(self, node):

        while node.left is not None:
            node = node.left

        return node


    # --------------------------------
    # Inorder Traversal
    # --------------------------------
    def inorder(self):
        self._inorder_recursive(self.root)
        print()


    def _inorder_recursive(self, node):

        # 왼쪽 subtree -> 현재 노드 -> 오른쪽 subtree
        if node is not None:
            self._inorder_recursive(node.left)
            print(node.key, end=" ")
            self._inorder_recursive(node.right)


if __name__ == "__main__":

    tree = BST()

    # ex1. 삽입 및 중위 순회
    data = [45, 25, 65, 15, 35, 55, 75]

    for key in data:
        tree.insert(key)

    print("ex1) 삽입 및 중위 순회")
    print("삽입 데이터:", data)
    print("중위 순회:", end=" ")
    tree.inorder()


    # ex2. 검색 연산
    print("\nex2) 검색 연산")

    for key in [35, 65, 90]:
        if tree.search(key) is not None:
            print(key, ": 검색 성공")
        else:
            print(key, ": 검색 실패")


    # ex3. 삭제 연산
    print("\nex3) 삭제 연산")

    tree.delete(15)
    print("자식이 없는 노드 15 삭제:", end=" ")
    tree.inorder()

    tree.delete(25)
    print("자식이 하나인 노드 25 삭제:", end=" ")
    tree.inorder()

    tree.delete(45)
    print("자식이 두 개인 노드 45 삭제:", end=" ")
    tree.inorder()