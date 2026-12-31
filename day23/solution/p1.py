import sys                                 # 빠른 입력 도구를 불러와요
input = sys.stdin.readline                 # 앞으로 input()은 빠른 입력이에요

n, m = map(int, input().split())           # 직원 수 N, 협업 쌍 수 M
adj = [[] for _ in range(n + 1)]           # 인접 리스트
for _ in range(m):
    u, v = map(int, input().split())
    adj[u].append(v)                       # 양방향
    adj[v].append(u)

visited = [False] * (n + 1)                # 방문 표시
groups = 0                                 # 그룹 수
best = 0                                   # 가장 큰 그룹 인원

for s in range(1, n + 1):                  # 모든 사람을 확인
    if visited[s]:                         # 이미 어느 그룹에 속했으면
        continue                           #   건너뛰어요
    groups += 1                            # 새 그룹 시작
    visited[s] = True
    stack = [s]
    size = 0
    while stack:                           # 스택 DFS
        u = stack.pop()
        size += 1                          # 꺼낼 때마다 1명
        for v in adj[u]:
            if not visited[v]:
                visited[v] = True          # 넣을 때 바로 표시
                stack.append(v)
    best = max(best, size)

print(groups, best)
