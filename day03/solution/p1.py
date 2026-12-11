import sys                       # 빠른 입력 도구를 불러와요
input = sys.stdin.readline       # 앞으로 input()은 빠른 입력이에요

n = int(input())                 # 첫 줄: 기록 수 N

cnt = {}                         # 거래번호 -> 나온 횟수
for _ in range(n):               # N줄을 하나씩
    t = input().strip()          # 거래번호 (strip으로 줄바꿈 제거. 안 하면 "TX1\n"이 키가 돼요)
    cnt[t] = cnt.get(t, 0) + 1   # 개수 세기 패턴: 없으면 0에서 시작해 +1

found = False                    # 중복을 하나라도 출력했는지 기억
for t, c in cnt.items():         # (거래번호, 횟수)를 "처음 넣은 순서대로" 꺼내요
    if c >= 2:                   # 2번 이상 나왔으면
        print(t, c)              #   출력
        found = True             #   하나 찾았다고 표시

if not found:                    # 하나도 없었으면
    print("NONE")
