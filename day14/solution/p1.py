import sys                         # 빠른 입력 도구를 불러와요
from bisect import bisect_right    # "B 이하의 개수"를 구하는 이분 탐색 도구
from itertools import accumulate   # 누적합을 만드는 도구
input = sys.stdin.readline         # 앞으로 input()은 빠른 입력이에요

n, m = map(int, input().split())   # 상품 수 N, 질의 수 M
a = sorted(map(int, input().split()))   # 가격을 싼 것부터 한 번만 정렬

p = [0] + list(accumulate(a))      # p[k] = 가장 싼 k개를 사는 비용

out = []                           # 질의마다 답을 모아요
for b in map(int, input().split()):     # 예산 B를 하나씩
    out.append(bisect_right(p, b) - 1)  # p[k] <= B인 가장 큰 k (맨 앞 0 때문에 -1)

print('\n'.join(map(str, out)))    # 한 줄에 하나씩, 한 번에 출력
