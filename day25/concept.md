# Day 25. 격자 BFS 최단거리

격자(표)도 **그래프**예요. 칸이 정점이고, 상하좌우로 붙은 칸 사이에 간선이 있어요.
한 칸 이동이 모두 1이니 **BFS(Day 24)**로 최단 거리를 구해요. (방향 배열은 Day 20, BFS는 Day 24)

| 상황 | 방법 |
| --- | --- |
| 한 곳에서 시작 | 시작 칸 하나를 큐에 |
| 여러 곳에서 동시에 퍼짐 | 시작 칸을 **전부** 큐에 (다중 시작 BFS) |
| 못 가는 칸 | 벽은 넣지 않기, 끝까지 `-1`이면 불가능 |

## 1. 기본 틀
```python
from collections import deque

g = ["..#",
     ".#.",
     "..."]
h, w = 3, 3
dist = [[-1] * w for _ in range(h)]
dist[0][0] = 0
q = deque([(0, 0)])
while q:
    r, c = q.popleft()
    for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
        if 0 <= nr < h and 0 <= nc < w and g[nr][nc] != '#' and dist[nr][nc] == -1:
            dist[nr][nc] = dist[r][c] + 1
            q.append((nr, nc))
print(dist[2][2])    # 4
```
- `dist = [[-1] * w for _ in range(h)]` → h행 w열 표를 만들어요. 행마다 새 리스트여야 해요.
- 큐에는 좌표 `(r, c)` 튜플을 넣어요.
- 네 방향을 튜플 목록으로 직접 적었어요. Day 20의 `dr`, `dc` 배열을 써도 돼요.
- 조건 4개: **범위 안 → 벽 아님 → 처음 방문**. 범위를 가장 먼저 확인해요.
- `print(dist[2][2])` → 못 갔으면 `-1`이 나와요.

## 2. 다중 시작 BFS (오늘 P2)
```python
from collections import deque
g = ["1..",
     "...",
     "..1"]
h, w = 3, 3
dist = [[-1] * w for _ in range(h)]
q = deque()
for r in range(h):
    for c in range(w):
        if g[r][c] == '1':
            dist[r][c] = 0
            q.append((r, c))
while q:
    r, c = q.popleft()
    for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
        if 0 <= nr < h and 0 <= nc < w and dist[nr][nc] == -1:
            dist[nr][nc] = dist[r][c] + 1
            q.append((nr, nc))
print(max(map(max, dist)))   # 2
```
- 시작점을 전부 거리 0으로 큐에 먼저 넣어요. 그러면 물결이 **동시에** 퍼져요.
- 시작점마다 BFS를 따로 돌리는 것보다 훨씬 빨라요. O(H×W) 한 번이에요.
- `max(map(max, dist))` → 각 행의 최댓값 중 가장 큰 값, 즉 **마지막으로 도착한 시간**이에요.

## 3. 입력과 출력
```python
h, w = map(int, input().split())
g = [input().strip() for _ in range(h)]
```
- `.strip()`을 빼면 줄바꿈 글자가 붙어요.
- 큰 격자(500×500 = 25만 칸)는 BFS 한 번이면 Python에서도 충분해요.

## 4. 흔한 실수
- 범위 확인 전에 `g[nr][nc]`를 읽기
- `[[-1] * w] * h`로 표 만들기 (모든 행이 같은 리스트)
- 시작 칸이 곧 목표일 때 0을 출력하지 않기
- 남은 `-1` 칸을 확인하지 않기

## 오늘 새로 나온 문법 정리
| 문법 | 뜻 | 예 |
| --- | --- | --- |
| `dist = [[-1] * w for _ in range(h)]` | 2차원 거리 표 | |
| `q = deque()` 후 `append((r, c))` | 좌표를 큐에 | |
| `r, c = q.popleft()` | 튜플 풀어 받기 | |
| `max(map(max, dist))` | 2차원 표의 최댓값 | |
| 다중 시작점 | 시작점을 모두 넣고 시작 | |

## 오늘의 문제
- `p1.md` 사무실 미로 (쉬움)
- `p2.md` 보안 패치 전파 (보통)
