import sys                         # 빠른 입력 도구를 불러와요
input = sys.stdin.readline         # 앞으로 input()은 빠른 입력이에요

n, m = map(int, input().split())   # 날짜 수 N, 최대 배치 수 M
a = list(map(int, input().split()))   # 하루 거래 건수 N개


def groups(limit):                 # 한 배치의 합이 limit을 넘지 않게 묶으면 배치가 몇 개?
    cnt = 1                        # 배치 수 (처음 배치 하나)
    cur = 0                        # 지금 배치의 합
    for v in a:                    # 날짜를 순서대로
        if cur + v > limit:        # 이번 날을 넣으면 한도를 넘으면
            cnt += 1               #   새 배치를 시작해요
            cur = v                #   새 배치는 이번 날부터
        else:                      # 안 넘으면
            cur += v               #   지금 배치에 계속 담아요
    return cnt


lo, hi = max(a), sum(a)            # 한도의 범위: 하루 최댓값 ~ 전체 합
while lo < hi:                     # 범위가 한 점이 될 때까지
    mid = (lo + hi) // 2           # 가운데 한도
    if groups(mid) <= m:           # mid 한도로 M개 이하의 배치가 되면
        hi = mid                   #   더 줄여 볼 수 있어요 (mid는 남겨 둬요)
    else:                          # 배치가 M개를 넘으면
        lo = mid + 1               #   한도를 키워야 해요

print(lo)                          # 가능한 가장 작은 한도
