
# 핵심 아이디어
# 1. 큐를 이용하여 이진 트리의 노드를 레벨 순서대로 탐색
# 2. 루트 노드는 배열의 0번 인덱스에 저장
# 3. 왼쪽 자식은 2 * index + 1 위치에 저장
# 4. 오른쪽 자식은 2 * index + 2 위치에 저장
# 5. 비어 있는 노드의 위치는 None으로 처리


# 이진 트리의 노드 생성
class TreeNode:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None


# 이진 트리를 배열로 변환
def tree_to_array(root):

    # 빈 트리이면 빈 배열 반환
    if root is None:
        return []

    array = []
    queue = [(root, 0)]

    while queue:

        # 큐에서 노드와 인덱스를 꺼냄
        node, index = queue.pop(0)

        # 배열의 크기가 부족하면 None으로 확장
        if index >= len(array):
            array.extend([None] * (index - len(array) + 1))

        # 해당 인덱스에 노드의 데이터 저장
        array[index] = node.key

        # 왼쪽 자식과 해당 인덱스를 큐에 삽입
        if node.left:
            queue.append((node.left, 2*index + 1))

        # 오른쪽 자식과 해당 인덱스를 큐에 삽입
        if node.right:
            queue.append((node.right, 2*index + 2))

    return array


# 1. 완전 이진 트리 만들기
binary_tree_root = TreeNode(2)
binary_tree_root.left = TreeNode(7)
binary_tree_root.right = TreeNode(52)

binary_tree_root.left.left = TreeNode(13)
binary_tree_root.left.right = TreeNode(8)
binary_tree_root.right.left = TreeNode(67)
binary_tree_root.right.right = TreeNode(161)

binary_tree_root.left.left.left = TreeNode(17)
binary_tree_root.left.left.right = TreeNode(43)
binary_tree_root.left.right.left = TreeNode(88)
binary_tree_root.left.right.right = TreeNode(37)

print("ex1)")
array_representation = tree_to_array(binary_tree_root)
print(array_representation)


# 2. 일부 노드가 비어 있는 이진 트리
binary_tree_root = TreeNode(10)
binary_tree_root.left = TreeNode(20)
binary_tree_root.right = TreeNode(30)

binary_tree_root.left.right = TreeNode(40)
binary_tree_root.right.right = TreeNode(50)

print("ex2)")
array_representation = tree_to_array(binary_tree_root)
print(array_representation)


# 3. 빈 이진 트리
binary_tree_root = None

print("ex3)")
array_representation = tree_to_array(binary_tree_root)
print(array_representation)
