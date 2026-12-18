import sys                         # 빠른 입력 도구를 불러와요
import heapq                       # 힙(우선순위 큐) 도구
input = sys.stdin.readline         # 앞으로 input()은 빠른 입력이에요

n = int(input())                   # 명령 수 N
h = []                             # 대기 고객을 담는 힙
seq = 0                            # 들어온 순번 (IN이 나올 때마다 1씩 늘어요)
out = []                           # OUT마다 출력할 줄을 모아요

for _ in range(n):
    cmd = input().split()          # "IN kim 3" -> ["IN","kim","3"],  "OUT" -> ["OUT"]
    if cmd[0] == 'IN':             # 고객이 들어오면
        seq += 1                   #   순번을 하나 늘리고
        heapq.heappush(h, (int(cmd[2]), seq, cmd[1]))   # (등급, 순번, 이름)으로 힙에 넣어요
    else:                          # OUT이면
        if h:                      #   대기 중인 고객이 있으면
            out.append(heapq.heappop(h)[2])   # 가장 급한 고객을 꺼내 이름(3번째 칸)을 기록
        else:                      #   아무도 없으면
            out.append('NONE')

print('\n'.join(out))              # 한 줄에 하나씩, 한 번에 출력
