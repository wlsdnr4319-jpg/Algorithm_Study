import sys
input = sys.stdin.readline

n, k = map(int, input().split())          # 거래 수 N, 창문 길이 K
a = input().split()                       # 고객 ID들. 문자열 그대로 써요 (int로 안 바꿔요)

cnt = {}                         # 창문 안: 고객 ID -> 거래 수
for c in a[:k]:                  # 첫 창문의 고객들을
    cnt[c] = cnt.get(c, 0) + 1   #   개수 세기 패턴으로 넣어요

best = len(cnt)                  # 키 개수 = 창문 안 서로 다른 고객 수

for i in range(k, n):            # 창문을 한 칸씩 밀어요
    new = a[i]                   # 들어오는 고객
    cnt[new] = cnt.get(new, 0) + 1

    old = a[i - k]               # 빠지는 고객
    cnt[old] -= 1                # 거래 수 1 줄이기
    if cnt[old] == 0:            # 창문에 그 고객의 거래가 하나도 안 남았으면
        del cnt[old]             #   키를 지워요 (안 지우면 len(cnt)에 0개짜리까지 세어져요)

    if len(cnt) > best:          # 지금 창문이 기록보다 다양하면
        best = len(cnt)          #   기록 갱신

print(best)
