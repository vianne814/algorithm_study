
# 핵심 아이디어:
# 1. 패턴의 접두사와 접미사가 일치하는 길이를 border 테이블에 저장
# 2. 문자가 일치하지 않으면 border 테이블을 이용하여 이동
# 3. 이미 일치한 문자의 중복 비교를 줄임
# 4. 패턴을 찾으면 시작 인덱스를 반환하고, 찾지 못하면 -1 반환

# 시간복잡도:
# border 테이블 생성: O(m)
# 문자열 검색: O(n)
# 전체 시간복잡도: O(n + m)


# KMP 테이블 생성
def make_kmp_table(pattern):
    m = len(pattern)
    border = [-1] * (m+1)
    i = 0
    j = -1

    while i < m:

        # 문자가 일치하지 않으면 이전 border 값으로 이동
        while j >= 0 and pattern[i] != pattern[j]:
            j = border[j]

        i += 1
        j += 1
        border[i] = j

    return border


# KMP 문자열 검색
def kmp_search(pattern, border, text):
    m = 0
    i = 0
    t_len = len(text)
    p_len = len(pattern)

    while m+i < t_len:

        # 문자가 일치하는 경우
        if pattern[i] == text[m+i]:

            # 패턴 전체가 일치하면 시작 위치 반환
            if i == p_len-1:
                return m
            i += 1

        # 문자가 일치하지 않는 경우
        else:

            # border 테이블을 이용하여 비교 위치 이동
            if border[i] > -1:
                m = m + i - border[i]
                i = border[i]

            else:
                i = 0
                m += 1

    return -1


# 1. 반복되는 문자열에서 패턴 검색
text = "ABABABAC"
pattern = "ABABAC"
border = make_kmp_table(pattern)

print("ex1)")
print("문자열:", text)
print("패턴:", pattern)
print("Border:", border)
print("검색 결과:", kmp_search(pattern, border, text))


# 2. 동일한 문자가 반복되는 문자열 검색
text = "AAAAAAAB"
pattern = "AAAB"
border = make_kmp_table(pattern)

print("ex2)")
print("문자열:", text)
print("패턴:", pattern)
print("Border:", border)
print("검색 결과:", kmp_search(pattern, border, text))


# 3. 패턴이 존재하지 않는 경우
text = "ABCDEF"
pattern = "XYZ"
border = make_kmp_table(pattern)

print("ex3)")
print("문자열:", text)
print("패턴:", pattern)
print("Border:", border)
print("검색 결과:", kmp_search(pattern, border, text))