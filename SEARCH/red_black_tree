
# 핵심 아이디어:
# 1. 각 노드는 Red 또는 Black의 색상을 가짐
# 2. 루트 노드는 항상 Black
# 3. 새로운 노드는 Red로 삽입
# 4. Red 노드의 자식은 반드시 Black
# 5. 색상 변경과 좌회전, 우회전을 통해 트리의 균형 유지
# 6. 루트에서 NIL 노드까지의 모든 경로에서 Black 노드 수는 동일

# 시간복잡도:
# 삽입: O(log n)
# 좌회전, 우회전: O(1)
# 삽입 후 균형 조정: O(log n)
# 중위 순회: O(n)


class Node:
    def __init__(self, value, color='B'):
        self.value = value
        self.color = color
        self.parent = None
        self.left = None
        self.right = None


class RBTree:
    def __init__(self):
        self.root = None
        self.NIL = Node('NIL', 'B')


    # Get Sibling
    def get_sibling(self, node):

        # 부모가 없는 경우
        if node.parent is None:
            return self.NIL

        # 현재 노드가 왼쪽 자식이면 오른쪽 형제 반환
        if node == node.parent.left:
            return node.parent.right

        else:
            return node.parent.left


    # Right Rotation
    def rotate_right(self, tree):

        leftchild = tree.left

        # 왼쪽 자식의 오른쪽 subtree 이동
        tree.left = leftchild.right

        if leftchild.right and leftchild.right.value != 'NIL':
            leftchild.right.parent = tree

        leftchild.parent = tree.parent

        # 회전한 노드를 기존 부모와 연결
        if tree.parent == None:
            self.root = leftchild

        elif tree == tree.parent.right:
            tree.parent.right = leftchild

        else:
            tree.parent.left = leftchild

        leftchild.right = tree
        tree.parent = leftchild


    # Left Rotation
    def rotate_left(self, tree):

        rightchild = tree.right

        # 오른쪽 자식의 왼쪽 subtree 이동
        tree.right = rightchild.left

        if rightchild.left and rightchild.left.value != 'NIL':
            rightchild.left.parent = tree

        rightchild.parent = tree.parent

        # 회전한 노드를 기존 부모와 연결
        if tree.parent == None:
            self.root = rightchild

        elif tree == tree.parent.left:
            tree.parent.left = rightchild

        else:
            tree.parent.right = rightchild

        rightchild.left = tree
        tree.parent = rightchild


    # INSERT
    def insert(self, value):

        # 새로운 노드를 Red로 생성
        new_node = Node(value, 'R')
        new_node.left = self.NIL
        new_node.right = self.NIL

        self.root = self._insert(new_node, self.root)

        # 삽입 후 트리의 균형 조정
        self.fix_tree(new_node)


    def _insert(self, node, tree):

        # 빈 트리에 루트 노드 삽입
        if tree == None and self.root == None:
            return node

        # 현재 노드보다 크면 오른쪽 subtree에 삽입
        if tree.value < node.value:

            if tree.right == None or tree.right.value == 'NIL':
                tree.right = node
                node.parent = tree

            else:
                self._insert(node, tree.right)

        # 현재 노드보다 작거나 같으면 왼쪽 subtree에 삽입
        else:

            if tree.left == None or tree.left.value == 'NIL':
                tree.left = node
                node.parent = tree

            else:
                self._insert(node, tree.left)

        return tree

    # Fix Tree
    def fix_tree(self, node):

        # 부모 노드가 Red인 경우 균형 조정
        while node.parent and node.parent.color == 'R':

            uncle = self.get_sibling(node.parent)

            # Case 1: 삼촌 노드가 Red인 경우
            if uncle.color == 'R':

                node.parent.color = 'B'
                uncle.color = 'B'
                node.parent.parent.color = 'R'

                node = node.parent.parent

            # Case 2: 삼촌 노드가 Black인 경우
            else:

                if node.parent == node.parent.parent.left:

                    # Case 2-1: LR 형태
                    if node == node.parent.right:
                        node = node.parent
                        self.rotate_left(node)

                    # Case 2-2: LL 형태
                    node.parent.color = 'B'
                    node.parent.parent.color = 'R'

                    self.rotate_right(node.parent.parent)

                else:

                    # Case 2-3: RL 형태
                    if node == node.parent.left:
                        node = node.parent
                        self.rotate_right(node)

                    # Case 2-4: RR 형태
                    node.parent.color = 'B'
                    node.parent.parent.color = 'R'

                    self.rotate_left(node.parent.parent)

        # 루트 노드는 항상 Black
        self.root.color = 'B'

    def inorder(self):
        self._inorder(self.root)
        print()


    def _inorder(self, node):

        # 왼쪽 subtree -> 현재 노드 -> 오른쪽 subtree
        if node is not None and node.value != 'NIL':

            self._inorder(node.left)

            print(f"{node.value}({node.color})", end=" ")

            self._inorder(node.right)


if __name__ == "__main__":

    # ex1. 오름차순 데이터 삽입
    tree1 = RBTree()
    data1 = [10, 20, 30, 40, 50]

    for value in data1:
        tree1.insert(value)

    print("ex1) 오름차순 데이터 삽입")
    print("삽입 데이터:", data1)
    print("루트 노드:", tree1.root.value)
    print("중위 순회:", end=" ")
    tree1.inorder()


    # ex2. 내림차순 데이터 삽입
    tree2 = RBTree()
    data2 = [50, 40, 30, 20, 10]

    for value in data2:
        tree2.insert(value)

    print("\nex2) 내림차순 데이터 삽입")
    print("삽입 데이터:", data2)
    print("루트 노드:", tree2.root.value)
    print("중위 순회:", end=" ")
    tree2.inorder()


    # ex3. 임의의 데이터 삽입
    tree3 = RBTree()
    data3 = [40, 20, 30, 60, 50, 70, 10]

    for value in data3:
        tree3.insert(value)

    print("\nex3) 임의의 데이터 삽입")
    print("삽입 데이터:", data3)
    print("루트 노드:", tree3.root.value)
    print("중위 순회:", end=" ")
    tree3.inorder()