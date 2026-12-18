import sys                         # 빠른 입력 도구를 불러와요
import heapq                       # 힙(우선순위 큐) 도구
input = sys.stdin.readline         # 앞으로 input()은 빠른 입력이에요

n, k = map(int, input().split())   # 거래 수 N, 순위 K
a = list(map(int, input().split()))   # 거래 금액 N개

h = []                             # 지금까지 "큰 금액 K개"만 담는 최소 힙
res = []                           # 거래마다의 답을 모아요

for x in a:
    if len(h) < k:                 # 아직 K개가 안 찼으면
        heapq.heappush(h, x)       #   그냥 넣어요
    elif x > h[0]:                 # 찼는데 새 금액이 힙의 최솟값보다 크면
        heapq.heapreplace(h, x)    #   최솟값을 빼고 x를 넣어요 (pop + push를 한 번에)
    if len(h) == k:                # K개가 모였으면
        res.append(h[0])           #   힙의 최솟값 = K번째로 큰 금액
    else:                          # 아직 K개 미만이면
        res.append(-1)             #   답은 -1

print(' '.join(map(str, res)))     # 공백으로 이어서 한 번에 출력
