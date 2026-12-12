import sys
input = sys.stdin.readline

n, m = map(int, input().split())          # 일수 N, 목표 합 M
a = list(map(int, input().split()))       # 일별 매출 (모두 양수)

l = 0            # 창문(구간)의 왼쪽 끝
s = 0            # 창문 안 매출의 합 = a[l] + ... + a[r]
count = 0        # 합이 정확히 M인 구간 수

for r in range(n):               # 오른쪽 끝 r을 0부터 N-1까지 한 칸씩 늘려요
    s += a[r]                    # 새로 들어온 날의 매출을 더해요

    while s > m:                 # 합이 M보다 크면
        s -= a[l]                #   왼쪽 끝 날의 매출을 빼고
        l += 1                   #   왼쪽 끝을 한 칸 앞으로 (창문을 줄여요)

    if s == m:                   # 지금 창문의 합이 정확히 M이면
        count += 1               #   구간 하나 찾음

print(count)

# 왜 O(N)일까?
# r은 N번 움직이고, l도 앞으로만 가서 전부 합쳐 최대 N번 움직여요.
# while이 for 안에 있어도 전체 반복 횟수는 2N 이하예요.
#
# 왜 r마다 "합이 M인 구간"을 최대 하나만 셀까?
# 매출이 모두 양수라서, 오른쪽 끝이 r로 같을 때 왼쪽 끝이 다르면 합도 달라요.
# 그래서 r로 끝나는 구간 중 합이 M인 것은 많아야 하나예요.
