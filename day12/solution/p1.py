import sys                         # 빠른 입력 도구를 불러와요
from bisect import bisect_right    # "X 이하의 개수"를 이분 탐색으로 구하는 도구
input = sys.stdin.readline         # 앞으로 input()은 빠른 입력이에요

n, m = map(int, input().split())   # 거래 수 N, 질의 수 M
a = list(map(int, input().split()))   # 거래 금액 N개
a.sort()                           # 이분 탐색 전에 딱 한 번만 정렬해요

out = []                           # 질의마다 답을 모아요
for x in map(int, input().split()):   # 질의 X를 하나씩
    out.append(bisect_right(a, x))    # X 초과인 첫 번호 = X 이하인 거래의 개수

print('\n'.join(map(str, out)))    # 한 줄에 하나씩, 한 번에 출력
