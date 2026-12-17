import sys
from collections import deque
input = sys.stdin.readline

n, q = map(int, input().split())          # 작업 수 N, 한 번에 처리하는 최대 시간 Q
t = list(map(int, input().split()))       # 작업별 처리 시간

# 덱의 한 칸 = (작업번호, 남은 시간). 작업번호는 1부터 세요.
dq = deque()
for i in range(n):
    dq.append((i + 1, t[i]))

now = 0          # 지금 시각
out = []         # 끝나는 순서대로 "작업번호 끝난시각"

while dq:                         # 대기 줄에 작업이 남아 있는 동안
    job, left = dq.popleft()      # 맨 앞 작업을 꺼내 (번호, 남은 시간)으로 나눠 받기
    run = min(q, left)            # 최대 Q초, 남은 게 더 적으면 남은 만큼만
    now += run                    # 그만큼 시간이 흘러요
    left -= run                   # 남은 시간 줄이기
    if left > 0:                  # 아직 안 끝났으면
        dq.append((job, left))    #   줄 맨 뒤로 다시 보내요
    else:                         # 끝났으면
        out.append(f"{job} {now}")   # 완료 기록

print('\n'.join(out))
