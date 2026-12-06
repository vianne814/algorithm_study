# 핵심 아이디어:
# 1. 세 가지 검색 트리에 동일한 데이터 삽입
# 2. 각 트리의 삽입 실행시간 측정 및 비교
# 3. 데이터 삭제 후 결과 확인

# 시간복잡도:
# Binary Tree: 평균 O(log n), 최악 O(n)
# AVL Tree: 삽입 및 삭제 O(log n)
# Red-Black Tree: 삽입 및 삭제 O(log n)

import time
from bintrees import RBTree
from bintrees import AVLTree
from bintrees import BinaryTree


if __name__ == '__main__':

    bi_tree = BinaryTree()
    rb_tree = RBTree()
    avl_tree = AVLTree()

    data = [50, 30, 70, 20, 40, 60, 80]
    delete_data = [20, 30, 50]


    # Binary Tree
    print("ex1) Binary Tree")

    # 데이터 삽입 및 실행시간 측정
    start_time = time.time() start_time = time.time() # time.time(): 1970.01.01 부터 현재까지의 시간을 초 단위로 반환

    for key in data:
        bi_tree.insert(key, key)

    end_time = time.time()

    print("Binary Tree:", end_time - start_time, "seconds")
    print("삽입 결과:", list(bi_tree.keys()))

    # 데이터 삭제
    for key in delete_data:
        bi_tree.remove(key)

    print("삭제 결과:", list(bi_tree.keys()))


    # AVL Tree
    print("\nex2) AVL Tree")

    # 데이터 삽입 및 실행시간 측정
    start_time = time.time()

    for key in data:
        avl_tree.insert(key, key)

    end_time = time.time()

    print("AVL Tree:", end_time - start_time, "seconds")
    print("삽입 결과:", list(avl_tree.keys()))

    # 데이터 삭제
    for key in delete_data:
        avl_tree.remove(key)

    print("삭제 결과:", list(avl_tree.keys()))


    # Red-Black Tree
    print("\nex3) Red-Black Tree")

    # 데이터 삽입 및 실행시간 측정
    start_time = time.time()

    for key in data:
        rb_tree.insert(key, key)

    end_time = time.time()

    print("RB Tree:", end_time - start_time, "seconds")
    print("삽입 결과:", list(rb_tree.keys()))

    # 데이터 삭제
    for key in delete_data:
        rb_tree.remove(key)

    print("삭제 결과:", list(rb_tree.keys()))
