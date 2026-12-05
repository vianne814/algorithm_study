
# Title: Stack(스택을 이용한 괄호검사)
# 핵심 아이디어:
# 1. 스택의 LIFO(후입선출)
# 2. 여는 괄호 (, {, [ 를 만나면 스택에 삽입(push)
# 3. 닫는 괄호 ), }, ] 를 만나면 스택의 마지막 괄호와 비교(pop)
# 4. 괄호의 종류가 일치하지 않거나 스택이 비어 있으면 오류
# 5. 모든 문자를 검사한 뒤 스택이 비어 있으면 올바른 괄호
#
# 시간복잡도: O(n)

def check_parentheses(expression):
    stack = []  # 괄호를 저장할 빈 스택 

    for ch in expression:

        # 여는 괄호이면 스택에 삽입
        if ch in "({[":
            stack.append(ch)

        # 닫는 괄호이면 스택에서 꺼내 비교
        elif ch in ")}]":

            if len(stack) == 0:
                return False

            top = stack.pop() 

            # 여는 괄호와 닫는 괄호의 종류 비교
            if ch == ")" and top != "(":
                return False
            elif ch == "}" and top != "{":
                return False
            elif ch == "]" and top != "[":
                return False

    # 여는 괄호가 남아 있지 않으면 올바른 수식
    return len(stack) == 0


ex1 = "A[(i+1])=0;"

print("ex1)")
print("수식:", ex1)
print("결과:", check_parentheses(ex1))


ex2 = ")A+B("

print("ex2)")
print("수식:", ex2)
print("결과:", check_parentheses(ex2))

ex3 = "{[(A+B)*(C-D)]}"

print("ex3)")
print("수식:", ex3)
print("결과:", check_parentheses(ex3))

