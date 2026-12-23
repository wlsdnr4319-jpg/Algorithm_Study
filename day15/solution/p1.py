n, k = map(int, input().split())   # 보낼 금액 N, 한 번에 보낼 수 있는 한도 K


def split(v):                      # 금액 v를 처리한 (건수, 나눈 깊이)를 돌려줘요
    if v <= k:                     # 종료 조건: 한도 이하면
        return 1, 0                #   1건, 더 나누지 않음
    half = v // 2                  # 절반(몫)
    c1, d1 = split(half)           # 첫 덩어리를 같은 방법으로 처리
    c2, d2 = split(v - half)       # 나머지 덩어리 처리
    return c1 + c2, max(d1, d2) + 1   # 건수는 더하고, 깊이는 큰 쪽 + 1


count, depth = split(n)            # 처음 금액부터 시작
print(count, depth)                # "건수 횟수" 출력
