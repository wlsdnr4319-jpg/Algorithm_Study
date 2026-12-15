import sys                       # 빠른 입력 도구를 불러와요
input = sys.stdin.readline       # 앞으로 input()은 빠른 입력이에요

n = int(input())                 # 기록 수 N

cnt = {}                         # 아이디 -> 로그인 성공 횟수
for _ in range(n):
    # "kim,09:01,OK\n" -> strip -> "kim,09:01,OK" -> split -> ["kim", "09:01", "OK"]
    user, time, result = input().strip().split(',')
    if result == 'OK':                    # 성공한 기록만
        cnt[user] = cnt.get(user, 0) + 1  #   개수 세기 패턴

if not cnt:                      # 성공 기록이 하나도 없으면 (빈 딕셔너리)
    print("NONE")
else:
    best = max(cnt.values())     # 가장 많은 성공 횟수
    # 그 횟수인 아이디만 모아서, 사전 순으로 가장 앞(min)을 골라요
    names = [u for u, c in cnt.items() if c == best]
    print(min(names), best)
