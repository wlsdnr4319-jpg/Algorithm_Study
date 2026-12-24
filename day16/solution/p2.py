x, a, b, c = map(int, input().split())   # 금액 X, 지폐 A, B, C

best = float('inf')                # 지금까지의 최소 장수 (처음엔 무한대)
for i in range(x // a + 1):        # A를 i장 (0장 ~ 최대)
    left = x - i * a               # A를 쓰고 남은 금액
    for j in range(left // b + 1): # B를 j장
        rest = left - j * b        # 남은 금액은 C로만 만들어요
        if rest % c == 0:          # C로 나누어떨어지면 가능
            total = i + j + rest // c   # 총 장수
            if total < best:       # 더 적으면 갱신
                best = total

if best == float('inf'):           # 한 번도 갱신이 안 됐으면
    print(-1)                      #   만들 수 없어요
else:
    print(best)
