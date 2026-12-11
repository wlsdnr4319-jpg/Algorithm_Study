import sys
input = sys.stdin.readline

n = int(input())                      # 날짜 수 N
a = list(map(int, input().split()))   # 종가 N개

best = 1     # 지금까지 본 가장 긴 상승 구간의 길이 (하루짜리도 길이 1)
cnt = 1      # 길이가 best인 구간의 개수
cur = 1      # "지금 이어지고 있는" 상승 구간의 길이

for i in range(1, n):            # 0번 날은 앞날이 없으니 1번 날부터 봐요
    if a[i] > a[i - 1]:          # 오늘이 어제보다 높으면
        cur += 1                 #   구간이 이어져요
    else:                        # 같거나 낮으면
        cur = 1                  #   구간이 끊기고 오늘부터 새로 시작해요

    if cur > best:               # 기록을 넘었으면
        best = cur               #   새 기록으로 바꾸고
        cnt = 1                  #   그 길이의 구간은 지금 이것 하나예요
    elif cur == best:            # 기록과 같은 길이에 "막 도달"했으면
        cnt += 1                 #   같은 길이의 구간이 하나 더 생긴 거예요

print(best, cnt)

# 왜 cur == best 일 때 세도 중복이 없을까?
# 하나의 상승 구간 안에서 cur는 1, 2, 3, ... 으로 커지기만 해요.
# 그래서 길이 best에 도달하는 순간은 구간마다 딱 한 번뿐이에요.
