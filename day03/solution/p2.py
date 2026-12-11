import sys
input = sys.stdin.readline

n, k = map(int, input().split())          # 건수 N, 목표 합 K
a = list(map(int, input().split()))       # 금액 N개

seen = {}        # 지금까지 지나온 금액 -> 나온 횟수
ans = 0          # 합이 K인 쌍의 수

for x in a:                               # 금액을 앞에서부터 하나씩
    # x와 짝이 되려면 앞에서 (k - x)가 나왔어야 해요.
    # 앞에서 (k - x)가 나온 횟수만큼 새 쌍이 생겨요.
    ans += seen.get(k - x, 0)             # 없으면 0개
    # 확인이 끝난 "다음에" x를 기록해요.
    # 먼저 기록하면 x가 자기 자신과 짝이 돼요 (예: k=10, x=5일 때 5 하나로 5+5).
    seen[x] = seen.get(x, 0) + 1

print(ans)

# 예제 [3, 7, 5, 5, 2, 8], k = 10:
#  x=3: 7 없음 -> 0   / x=7: 3 있음(1) -> 1   / x=5: 5 없음 -> 1
#  x=5: 5 있음(1) -> 2 / x=2: 8 없음 -> 2      / x=8: 2 있음(1) -> 3
