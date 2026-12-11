import sys                       # 빠른 입력 도구를 불러와요
input = sys.stdin.readline       # 앞으로 input()은 빠른 입력이에요

n = int(input())                      # 첫 줄: 날짜 수 N
a = list(map(int, input().split()))   # 둘째 줄: 기온 N개를 리스트로

mx = max(a)                      # 가장 높은 기온 (리스트 전체를 한 번 훑음, O(N))
mn = min(a)                      # 가장 낮은 기온 (O(N))
total = sum(a)                   # 기온 합계 (O(N))

# a.index(x)는 x가 "처음" 나오는 위치를 0부터 세서 알려줘요.
# 문제는 1번째 날부터 세므로 +1 해요.
print(mx, a.index(mx) + 1)
print(mn, a.index(mn) + 1)

# 평균보다 높은 날 세기.
# x > total / n 을 실수로 계산하는 대신, 양쪽에 n을 곱한 x * n > total 로 비교하면
# 정수끼리만 계산해서 오차가 없어요.
count = 0
for x in a:                      # 기온을 하나씩 x에 넣으며 반복
    if x * n > total:            # 평균보다 높으면
        count += 1               # 개수를 1 늘려요
print(count)
