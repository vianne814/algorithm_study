# 핵심 아이디어:
# 1. Greedy 방식은 가장 큰 단위의 동전부터 선택
# 2. DP 방식은 이전에 계산한 최소 동전 개수를 이용
# 3. 거스름돈을 만들 수 없는 경우 -1 반환

# 시간복잡도:
# Greedy 방식: O(k log k)
# DP 방식: O(n)


# Greedy 
def coin_change_greedy(n, coins):
    coins = sorted(coins, reverse=True)
    count = 0

    # 가장 큰 단위의 동전부터 선택
    for c in coins:
        count += n // c
        n %= c

    if n != 0:
        return -1

    return count


# DP
def coin_change_dp(n):

    coin = [-1] * (n+1)
    coin[0] = 0

    for i in range(1, n+1):
        candidates = []

        # 2원짜리 동전을 사용하는 경우
        if i >= 2 and coin[i-2] != -1:
            candidates.append(coin[i-2] + 1)

        # 5원짜리 동전을 사용하는 경우
        if i >= 5 and coin[i-5] != -1:
            candidates.append(coin[i-5] + 1)

        # 가능한 경우 중 최소 동전 개수 저장
        if candidates:
            coin[i] = min(candidates)

    return coin[n]


# Greedy 방식으로 거스름돈 800원 계산
coins = [500, 100, 50, 10]

print("ex1)")
print("거스름돈:", 800)
print("Greedy:", coin_change_greedy(800, coins))


# DP 방식과 비교
coins = [2, 5]

print("ex2)")
print("거스름돈:", 8)
print("Greedy:", coin_change_greedy(8, coins))
print("DP:", coin_change_dp(8))


# 거스름돈 12원 계산
print("ex3)")
print("거스름돈:", 12)
print("Greedy:", coin_change_greedy(12, coins))
print("DP:", coin_change_dp(12))
