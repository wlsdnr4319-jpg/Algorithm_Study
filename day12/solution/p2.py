import sys                         # 빠른 입력 도구를 불러와요
from bisect import bisect_left     # "X 이상인 첫 번호"를 구하는 도구
input = sys.stdin.readline         # 앞으로 input()은 빠른 입력이에요

n, m = map(int, input().split())   # 기준 환율 수 N, 질의 수 M
a = list(map(int, input().split()))   # 기준 환율 N개
a.sort()                           # 정렬은 한 번만

out = []                           # 질의마다 답을 모아요
for x in map(int, input().split()):   # 질의 X를 하나씩
    i = bisect_left(a, x)          # X 이상인 첫 번호 (없으면 N)
    cands = []                     # 후보: X 바로 왼쪽/오른쪽 이웃
    if i > 0:                      # 왼쪽 이웃이 있으면 (맨 앞이 아니면)
        cands.append(a[i - 1])     #   X보다 작은 값 중 가장 큰 값
    if i < n:                      # 오른쪽 이웃이 있으면 (맨 뒤를 넘지 않았으면)
        cands.append(a[i])         #   X 이상인 값 중 가장 작은 값
    # (차이, 값)이 가장 작은 후보: 차이가 같으면 값이 작은 쪽
    out.append(min(cands, key=lambda v: (abs(v - x), v)))

print('\n'.join(map(str, out)))    # 한 줄에 하나씩, 한 번에 출력
