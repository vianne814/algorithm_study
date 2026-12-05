
# Title: Stack - infix_to_postfix 
# 핵심 아이디어:
# 1. 스택의 LIFO(후입선출) 구조
# 2. 숫자를 만나면 스택에 삽입
# 3. 연산자를 만나면 스택에서 숫자 두 개를 꺼냄
# 4. op1과 op2를 연산한 결과를 다시 스택에 삽입

def eval_postfix(exp):
    stack = []  # 계산에 사용할 빈 스택 생성

    for ch in exp:

        # 숫자이면 정수로 변환하여 스택에 삽입
        if ch not in "+-*/":
            value = int(ch)
            stack.append(value)

        # 연산자이면 스택에서 숫자 두 개를 꺼냄
        else:
            op2 = stack.pop()
            op1 = stack.pop()

            # 연산을 수행한 결과를 다시 스택에 삽입
            if ch == "+":
                stack.append(op1 + op2)
            elif ch == "-":
                stack.append(op1 - op2)
            elif ch == "*":
                stack.append(op1 * op2)
            elif ch == "/":
                stack.append(op1 / op2)

    # 스택에 마지막으로 남은 계산 결과 반환
    return stack.pop()



# 중위 표기식: (2 + 3) * 4
ex1 = "23+4*"

print("ex1)")
print("후위 표기식:", ex1)
print("계산 결과:", eval_postfix(ex1))


# 중위 표기식: 8 / 2 + 3
ex2 = "82/3+"

print("ex2)")
print("후위 표기식:", ex2)
print("계산 결과:", eval_postfix(ex2))