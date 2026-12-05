
# 핵심 아이디어:
# 1. 배낭의 최대 무게를 초과하지 않도록 물건을 선택
# 2. 물건을 포함하는 경우와 포함하지 않는 경우의 이익을 비교
# 3. 최대 이익을 DP 테이블 B에 저장
# 4. DP 테이블을 역추적하여 실제 선택된 물건을 확인

# 시간복잡도:
# DP 테이블 생성: O(nW)
# 물건 역추적: O(n)


def knapsack(weights, benefits, W):
    n = len(weights)

    # 최대 이익을 저장할 DP 테이블 생성
    B = [[0] * (W+1) for _ in range(n+1)]

    # 초기화
    for w in range(W+1):
        B[0][w] = 0

    for i in range(1, n+1):
        B[i][0] = 0

    # 물건을 하나씩 추가
    for i in range(1, n+1):
        wi = weights[i-1]
        bi = benefits[i-1]

        # 배낭의 허용 무게를 하나씩 증가
        for w in range(W+1):

            # 현재 물건을 넣을 수 있는 경우
            if wi <= w:

                # 물건을 포함하는 경우의 이익이 더 크면 선택
                if bi + B[i-1][w-wi] > B[i-1][w]:
                    B[i][w] = bi + B[i-1][w-wi]

                else:
                    B[i][w] = B[i-1][w]

            # 현재 물건을 넣을 수 없는 경우
            else:
                B[i][w] = B[i-1][w]

    # 선택된 물건 역추적
    selected = []
    total_weight = 0

    i = n
    k = W

    while i > 0:

        # 이전 행과 값이 다르면 현재 물건이 선택된 것
        if B[i][k] != B[i-1][k]:
            selected.append(i)

            total_weight += weights[i-1]
            k -= weights[i-1]

        i -= 1

    selected.reverse()

    return B[n][W], selected, total_weight


# 1. 물건 4개, 최대 무게 5
weights = [2, 3, 4, 5]
benefits = [3, 4, 5, 6]
W = 5

benefit, selected, total_weight = knapsack(weights, benefits, W)

print("ex1)")
print("최대 이익:", benefit)
print("선택된 물건:", selected)
print("총무게:", total_weight)


# 2. 물건 4개, 최대 무게 10
weights = [3, 5, 3, 4]
benefits = [15, 20, 9, 14]
W = 10

benefit, selected, total_weight = knapsack(weights, benefits, W)

print("ex2)")
print("최대 이익:", benefit)
print("선택된 물건:", selected)
print("총무게:", total_weight)


# 3. 물건 3개, 최대 무게 7
weights = [2, 4, 5]
benefits = [10, 20, 25]
W = 7

benefit, selected, total_weight = knapsack(weights, benefits, W)

print("ex3)")
print("최대 이익:", benefit)
print("선택된 물건:", selected)
print("총무게:", total_weight)