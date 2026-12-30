# Day 23. DFS (깊이 우선 탐색)

**DFS(Depth-First Search)**는 한 방향으로 **갈 수 있는 데까지 들어갔다가**, 막히면 돌아와 다른 길을 가는 탐색이에요.
미로에서 한쪽 벽을 따라 끝까지 가 보는 것과 비슷해요. 그래프(Day 22)의 모든 연결을 훑을 때 써요.

| 쓰임 | 설명 |
| --- | --- |
| 연결 요소 | 서로 이어진 덩어리가 몇 개인지 |
| 영역 크기 | 격자에서 붙어 있는 칸 묶음 |
| 2색 칠하기 | 이웃끼리 다른 색이 가능한지 |

방문한 정점은 `visited`에 표시해 **두 번 보지 않아요**. 그래서 시간은 O(N + M)이에요.

## 1. 재귀 DFS
```python
adj = [[], [2, 3], [4], [], []]
visited = [False] * 5

def dfs(u):
    visited[u] = True
    print(u)
    for v in adj[u]:
        if not visited[v]:
            dfs(v)

dfs(1)     # 1 2 4 3
```
- `visited[u] = True` → 들어오자마자 표시해요. 이걸 빼먹으면 순환에서 끝없이 돌아요.
- `for v in adj[u]` → 이웃을 차례로 봐요.
- `if not visited[v]` → 안 가 본 곳만 더 들어가요.
- 1 → 2 → 4까지 깊이 들어갔다가 돌아와 3을 봐요.

## 2. 스택 DFS (큰 그래프에서는 이것)
```python
adj = [[], [2, 3], [4], [], []]
visited = [False] * 5
stack = [1]
visited[1] = True
while stack:
    u = stack.pop()
    print(u)
    for v in adj[u]:
        if not visited[v]:
            visited[v] = True
            stack.append(v)
```
- 재귀 대신 **직접 만든 스택**(Day 8)에 갈 곳을 쌓아요.
- `stack.pop()` → 가장 최근에 넣은 것을 꺼내요.
- 넣을 때 바로 `visited`를 표시해야 같은 정점이 여러 번 들어가지 않아요.
- 방문 순서는 재귀와 다를 수 있어요(출력은 1 3 2 4). 개수·크기를 셀 때는 상관없어요.
- N이 10만이면 재귀는 `RecursionError`가 나거나 프로그램이 죽을 수 있어요. 스택 방식이 안전해요.

## 3. 연결 요소 세기 (오늘 P1)
```python
adj = [[], [2], [1], [], [5], [4]]
n = 5
visited = [False] * (n + 1)
count = 0
for s in range(1, n + 1):
    if visited[s]:
        continue
    count += 1
    visited[s] = True
    stack = [s]
    while stack:
        u = stack.pop()
        for v in adj[u]:
            if not visited[v]:
                visited[v] = True
                stack.append(v)
print(count)   # 3
```
- 아직 안 가 본 정점에서 DFS를 새로 시작할 때마다 덩어리가 하나예요.
- `continue` → 이미 방문한 정점은 건너뛰어요.
- 덩어리의 크기는 `pop`할 때마다 1씩 세면 돼요.

## 4. 2색 칠하기 (오늘 P2의 핵심)
```python
adj = [[], [2], [1, 3], [2]]
color = [-1] * 4
color[1] = 0
stack = [1]
ok = True
while stack:
    u = stack.pop()
    for v in adj[u]:
        if color[v] == -1:
            color[v] = 1 - color[u]
            stack.append(v)
        elif color[v] == color[u]:
            ok = False
print(ok, color[1:])   # True [0, 1, 0]
```
- `color`가 `visited` 역할도 해요. `-1`은 아직 안 칠한 상태예요.
- `1 - color[u]` → 0이면 1, 1이면 0으로 반대 색이에요.
- 이웃이 **같은 색**이면 두 색으로 나눌 수 없어요(홀수 길이 고리가 있어요).

## 5. 흔한 실수
- `visited` 표시 누락
- 한 정점에서만 시작해 다른 덩어리를 놓치기
- 무방향 간선을 한쪽만 저장하기
- 재귀 깊이 초과

## 오늘 새로 나온 문법 정리
| 문법 | 뜻 | 예 |
| --- | --- | --- |
| `visited = [False] * (n + 1)` | 방문 표시 | |
| `stack = [s]` + `while stack:` | 스택 DFS | |
| `stack.pop()` | 가장 최근 것 꺼내기 | |
| `continue` | 이번 반복 건너뛰기 | |
| `1 - color[u]` | 반대 색 | `1 - 0` → `1` |
| `list[1:]` | 1번부터 끝까지 | `color[1:]` |

## 오늘의 문제
- `p1.md` 협력 그룹 찾기 (쉬움)
- `p2.md` 두 조로 나누기 (보통)
