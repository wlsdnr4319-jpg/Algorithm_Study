from collections import deque              # BFS에 쓰는 큐

s, t, a, b, limit = map(int, input().split())   # 시작, 목표, +a, -b, 상한 L

dist = [-1] * (limit + 1)                  # 각 숫자까지 누른 횟수
dist[s] = 0                                # 시작 숫자는 0번
q = deque([s])
while q:
    x = q.popleft()
    for y in (x + a, x - b, x * 2):        # 버튼 세 개의 결과
        if 0 <= y <= limit and dist[y] == -1:   # 범위 안이고 처음 가는 숫자
            dist[y] = dist[x] + 1
            q.append(y)

print(dist[t])                             # 못 갔으면 -1 그대로
