# Title: Doubly Linked List - Version 1
# 핵심 아이디어:
# 1. HEAD 더미 노드 없이 head와 tail로 관리
# 2. prev와 next로 이전 노드와 다음 노드를 연결
# 3. 빈 리스트에서는 head와 tail이 모두 None
# 4. 삽입 및 삭제 시 양쪽 링크와 head, tail을 갱신

class Node:
    def __init__(self, data): # 노드 구조 초기화
        self.data = data
        self.prev = None
        self.next = None


class DoublyLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None

    # 1. 맨 앞 삽입
    def insert_first(self, data):
        newnode = Node(data)

        if self.head is None:
            self.head = newnode
            self.tail = newnode
        else:
            newnode.next = self.head
            self.head.prev = newnode
            self.head = newnode


    # 2. 맨 뒤 삽입
    def insert_last(self, data):
        newnode = Node(data)

        if self.tail is None:
            self.head = newnode
            self.tail = newnode
        else:
            newnode.prev = self.tail
            self.tail.next = newnode
            self.tail = newnode


    # 3. 특정 값 뒤에 삽입
    def insert_after(self, target, data):
        p = self.search(target)

        if p is None:
            return

        newnode = Node(data)
        newnode.prev = p
        newnode.next = p.next

        if p.next is None:
            self.tail = newnode
        else:
            p.next.prev = newnode

        p.next = newnode


    # 4. 맨 앞 삭제
    def delete_first(self):
        if self.head is None:
            return

        self.head = self.head.next

        if self.head is None:
            self.tail = None
        else:
            self.head.prev = None


    # 5. 맨 뒤 삭제
    def delete_last(self):
        if self.tail is None:
            return

        self.tail = self.tail.prev

        if self.tail is None:
            self.head = None
        else:
            self.tail.next = None
  

    # 6. 특정 값 삭제
    def delete(self, data):
        p = self.search(data)

        if p is None:
            return

        if p == self.head:
            self.delete_first()
        elif p == self.tail:
            self.delete_last()
        else:
            p.prev.next = p.next
            p.next.prev = p.prev
    # 시간복잡도: O(n)

    # 7. 특정 값 탐색
    def search(self, data):
        p = self.head

        while p is not None:
            if p.data == data:
                return p
            p = p.next

        return None
    # 시간복잡도: O(n)

    # 8. 앞부터 출력
    def print_forward(self):
        p = self.head

        while p is not None:
            print(p.data, end=" ")
            p = p.next

        print()
    # 시간복잡도: O(n)

    # 9. 뒤부터 출력
    def print_backward(self):
        p = self.tail

        while p is not None:
            print(p.data, end=" ")
            p = p.prev

        print()
    # 시간복잡도: O(n)

L = DoublyLinkedList()

# 삽입 테스트
L.insert_first(20)
L.insert_first(10)
L.insert_last(30)
L.insert_last(40)

print("Forward:")
L.print_forward()

print("Backward:")
L.print_backward()

# 중간 삽입 테스트
L.insert_after(20, 25)
print("After insert:")
L.print_forward()

# 삭제 테스트
L.delete_first()
L.delete_last()
L.delete(25)

print("After delete:")
L.print_forward()

# 탐색 테스트
node = L.search(30)

if node is not None:
    print("Found:", node.data)
else:
    print("Not found")

# Title: Doubly Linked List - Version 2
# 핵심 아이디어:
# 1. HEAD 더미 노드를 사용
# 2. llink와 rlink로 이전 노드와 다음 노드를 연결
# 3. 빈 리스트에서는 HEAD의 양쪽 링크가 자기 자신을 가리킴
# 4. 마지막 노드가 HEAD와 연결되는 원형 구조
#
# 구현 차이점:
# 버전 1: HEAD 노드 없이 head와 tail을 직접 관리
# 버전 2: HEAD 더미 노드를 사용하여 원형으로 연결

class DListNode:
    def __init__(self, data=None):
        self.data = data
        self.llink = None
        self.rlink = None


class DoublyLinkedList:
    def __init__(self):
        self.head = DListNode()

        self.head.llink = self.head
        self.head.rlink = self.head

    # 1. 특정 노드 뒤에 삽입
    def insert(self, before, data):
        newnode = DListNode(data)

        newnode.llink = before
        newnode.rlink = before.rlink
        before.rlink.llink = newnode
        before.rlink = newnode

        return newnode

    # 2. 특정 노드 삭제
    def delete(self, removed):
        if removed == self.head:
            return

        removed.llink.rlink = removed.rlink
        removed.rlink.llink = removed.llink

    # 3. 정방향 출력
    def print_list(self):
        p = self.head.rlink

        while p != self.head:
            print(p.data, end=" ")
            p = p.rlink

        print()


L = DoublyLinkedList()

n1 = L.insert(L.head, 10)
n2 = L.insert(n1, 20)
n3 = L.insert(n2, 30)

print("After insert:")
L.print_list()

L.delete(n2)

print("After delete:")
L.print_list()