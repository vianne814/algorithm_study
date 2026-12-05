
# Title: Python List Copy
# 핵심 아이디어:
# 1. b = a는 같은 리스트를 참조
# 2. b = a[:]의 바깥 리스트는 독립적
# 3. 2차원 리스트를 슬라이싱하면 바깥 리스트만 복사
# 4. 내부 리스트는 공유되므로 내부 요소를 변경하면 양쪽에 반영


# 1. 같은 리스트 참조
a = [1, 2, 3]
b = a
b.append(5)

print("ex1)")
print("a:", a)
print("b:", b)
# 시간복잡도: O(1) 


# 2. 리스트 슬라이싱 복사
a = [1, 2, 3]
b = a[:]
b.append(5)

print("ex2)")
print("a:", a)
print("b:", b)
# 시간복잡도: O(n) 


# 3. 2차원 리스트 슬라이싱 후 b에 추가
a = [[1, 2], [3, 4]]
b = a[:]
b.append(5)

print("ex3)")
print("a:", a)
print("b:", b)
# 시간복잡도: O(n) 


# 4. 2차원 리스트 내부 요소 변경
a = [[1, 2], [3, 4]]
b = a[:]
a[1].append(5)

print("ex4)")
print("a:", a)
print("b:", b)
# 시간복잡도: O(n) 

# 5. 심화 문제 - 얕은 복사와 깊은 복사 비교
import copy

a = [[1, 2], [3, 4]]
b = a[:]
c = copy.deepcopy(a)

a[0][0] = 10
a[1].append(5)

print("ex5)")
print("a:", a)
print("b:", b)
print("c:", c)
# 시간복잡도: O(n)