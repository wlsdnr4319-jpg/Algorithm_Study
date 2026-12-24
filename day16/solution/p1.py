import sys                         # 빠른 입력 도구를 불러와요
input = sys.stdin.readline         # 앞으로 input()은 빠른 입력이에요

n, L = map(int, input().split())   # 바쁜 시간 개수 N, 회의 길이 L
busy = [tuple(map(int, input().split())) for _ in range(n)]   # (시작, 끝)

for t in range(0, 1440 - L + 1):   # 가능한 시작 시각을 빠른 것부터
    # [t, t+L)과 겹치는 바쁜 시간이 하나라도 있으면 안 돼요
    if not any(s < t + L and t < e for s, e in busy):
        print(t)                   # 처음 찾은 시각이 가장 빨라요
        break                      # 더 볼 필요 없이 멈춰요
else:                              # for가 break 없이 끝나면 (못 찾음)
    print(-1)
