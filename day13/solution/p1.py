import sys                         # 빠른 입력 도구를 불러와요
input = sys.stdin.readline         # 앞으로 input()은 빠른 입력이에요

n, h = map(int, input().split())   # 작업 수 N, 제한 시간 H
a = list(map(int, input().split()))   # 작업 양 N개


def ok(x):                         # 속도 x로 H시간 이내에 끝낼 수 있나?
    total = 0                      # 걸리는 총 시간
    for v in a:                    # 작업을 하나씩
        total += (v + x - 1) // x  # 올림 나눗셈 = ceil(v / x) 시간
    return total <= h              # H 이하면 가능(True)


lo, hi = 1, max(a)                 # 답의 범위: 속도 1 ~ 가장 큰 작업 양
while lo < hi:                     # 범위가 한 점이 될 때까지
    mid = (lo + hi) // 2           # 가운데 속도
    if ok(mid):                    # mid로 가능하면
        hi = mid                   #   답은 mid이거나 더 작아요 (mid는 남겨 둬요)
    else:                          # 불가능하면
        lo = mid + 1               #   답은 mid보다 커요

print(lo)                          # 가능한 가장 작은 속도
