# 핵심 아이디어: 기존 방식에서 거듭제곱 오른쪽부터 계산 가능하도록 수정
# 기존 코드는 우선순위가 같으면 왼쪽 결합으로 처리해서 ^가 잘못된 결과 발

class Infix2Postfix:

    # 수식을 토큰 단위로 분리
    def tokenization(self, expression):
        tokens = []
        number = ''

        for ch in expression:

            # 숫자 또는 소수점이면 하나의 숫자로 연결
            if ch.isdigit() or ch == '.': # isdigit(): 문자열이 숫자로만 이루어져 있으면 True
                number += ch
            else:
                # 저장된 숫자를 토큰 리스트에 추가
                if number:
                    tokens.append(number)
                    number = ''

                # 연산자 또는 괄호를 토큰 리스트에 추가
                if ch in '+-*/^()':
                    tokens.append(ch)

        # 마지막에 남은 숫자 추가
        if number:
            tokens.append(number)

        return tokens

    # 피연산자인지 확인
    def is_operand(self, token):
        return token.replace('.', '', 1).isdigit()

    # 연산자의 우선순위 
    def precedence(self, op):
        if op in ('+', '-'):
            return 1
        elif op in ('*', '/'):
            return 2
        elif op == '^':
            return 3
        return 0

    # 중위 표기식을 후위 표기식으로 변환
    def infix_to_postfix(self, expression):

        self.stack = []   # 연산자 저장
        self.output = []  # 후위 표기식 저장

        expression = self.tokenization(expression)

        for token in expression:

            # 피연산자는 출력 리스트에 바로 추가
            if self.is_operand(token):
                self.output.append(token)

            # 여는 괄호는 스택에 삽입
            elif token == '(':
                self.stack.append(token)

            # 닫는 괄호는 여는 괄호가 나올 때까지 pop
            elif token == ')':
                while self.stack and self.stack[-1] != '(':
                    self.output.append(self.stack.pop())
                self.stack.pop()  # 여는 괄호 제거

            # 연산자의 우선순위 및 결합 방향 비교
            else:
                # 우선순위가 높으면 pop
                # 우선순위가 같으면 ^를 제외하고 pop
                while self.stack and (
                    self.precedence(self.stack[-1]) > self.precedence(token)
                    or (
                        self.precedence(self.stack[-1]) == self.precedence(token)
                        and token != '^'
                    )
                ):
                    self.output.append(self.stack.pop())
                self.stack.append(token)

        # 스택에 남은 연산자를 모두 출력
        while self.stack:
            self.output.append(self.stack.pop())

        return ' '.join(self.output)


postfix = Infix2Postfix()


# 괄호가 있는 수식
ex1 = "(117.32 + 83) * 49"

print("ex1)")
print("중위 표기식:", ex1)
print("후위 표기식:", postfix.infix_to_postfix(ex1))


# 연산자의 우선순위
ex2 = "117.32 + 83 * 49"

print("ex2)")
print("중위 표기식:", ex2)
print("후위 표기식:", postfix.infix_to_postfix(ex2))


# 거듭제곱의 오른쪽 결합
ex3 = "2 ^ 3 ^ 2"

print("ex3)")
print("중위 표기식:", ex3)
print("후위 표기식:", postfix.infix_to_postfix(ex3))
