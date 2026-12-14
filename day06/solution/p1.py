import sys                       # 빠른 입력 도구를 불러와요
input = sys.stdin.readline       # 앞으로 input()은 빠른 입력이에요

n, k, x = map(int, input().split())       # 일수 N, 창문 길이 K, 기준 평균 X
a = list(map(int, input().split()))       # 일별 매출

target = k * x                   # "평균 >= X"는 "합 >= K * X"와 같아요 (나눗셈 없이 비교)

s = sum(a[:k])                   # 첫 창문(0번 ~ K-1번)의 합은 직접 한 번만 더해요
count = 0
if s >= target:                  # 첫 창문도 세야 해요
    count += 1

for i in range(k, n):            # i = 새로 들어오는 칸 (K번부터 끝까지)
    s += a[i] - a[i - k]         # 들어온 값 더하고, K칸 앞(빠지는 칸) 값을 빼요
    if s >= target:              # 이 창문의 합이 기준 이상이면
        count += 1

print(count)
