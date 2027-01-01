import sys                                 # 빠른 입력 도구를 불러와요
from collections import deque              # BFS에 쓰는 큐
input = sys.stdin.readline                 # 앞으로 input()은 빠른 입력이에요

n, m, k = map(int, input().split())        # 직원 수, 아는 사이 수, 단계 제한
adj = [[] for _ in range(n + 1)]           # 인접 리스트
for _ in range(m):
    u, v = map(int, input().split())
    adj[u].append(v)                       # 양방향
    adj[v].append(u)

dist = [-1] * (n + 1)                      # -1은 아직 못 간 사람
dist[1] = 0                                # 시작은 1번 (0단계)
q = deque([1])
while q:
    u = q.popleft()                        # 먼저 들어온 것부터
    for v in adj[u]:
        if dist[v] == -1:                  # 처음 도착하면
            dist[v] = dist[u] + 1          #   한 단계 더
            q.append(v)

print(sum(1 for d in dist if 1 <= d <= k)) # 1 ~ K단계인 사람 수
