import sys                         # 빠른 입력 도구를 불러와요
import heapq                       # 힙(우선순위 큐) 도구
input = sys.stdin.readline         # 앞으로 input()은 빠른 입력이에요

n, w = map(int, input().split())   # 고객 수 N, 최대 대기 시간 W
c = [tuple(map(int, input().split())) for _ in range(n)]   # (도착 시각, 상담 시간)


def ok(k):                         # 창구 k개로 모두 W분 이하로 기다리나?
    h = [0] * k                    # 창구마다 "비는 시각" (전부 0이면 이미 힙)
    for a, d in c:                 # 도착 순서대로
        f = h[0]                   # 가장 일찍 비는 창구의 시각
        s = a if a > f else f      # 상담 시작 시각 = 도착과 비는 시각 중 늦은 쪽
        if s - a > w:              # 기다림이 W를 넘으면
            return False           #   k개로는 부족해요
        heapq.heapreplace(h, s + d)   # 그 창구는 s+d에 비어요
    return True                    # 모두 통과


lo, hi = 1, n                      # 창구 수의 범위: 1 ~ N
while lo < hi:                     # 최솟값 찾는 이분 탐색
    mid = (lo + hi) // 2           # 가운데 창구 수
    if ok(mid):                    # 가능하면
        hi = mid                   #   더 적게도 되는지 봐요
    else:                          # 불가능하면
        lo = mid + 1               #   창구를 더 늘려요

print(lo)                          # 최소 창구 수
