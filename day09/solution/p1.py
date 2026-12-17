import sys                       # 빠른 입력 도구를 불러와요
from collections import deque    # 양 끝을 O(1)로 넣고 빼는 덱
input = sys.stdin.readline       # 앞으로 input()은 빠른 입력이에요

n = int(input())                 # 명령 수 N
q = deque()                      # 대기 줄 (맨 앞 = 가장 먼저 온 손님)
out = []                         # CALL마다 출력할 줄을 모아요

for _ in range(n):
    cmd = input().split()        # "ARRIVE kim" -> ["ARRIVE", "kim"],  "CALL" -> ["CALL"]
    if cmd[0] == 'ARRIVE':       # 손님이 오면
        q.append(cmd[1])         #   줄 맨 뒤에 세워요
    else:                        # CALL이면
        if q:                    #   줄에 손님이 있으면
            out.append(q.popleft())   # 맨 앞 손님을 꺼내 이름을 기록
        else:                    #   줄이 비었으면
            out.append('NONE')

print('\n'.join(out))            # 한 줄에 하나씩, 한 번에 출력
