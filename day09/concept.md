# Day 9. 큐와 덱

**큐(queue)**는 은행 번호표 줄처럼 **먼저 들어온 것을 먼저 꺼내는** 자료구조예요. 영어로 FIFO(First In, First Out).
Day 8의 스택(마지막에 넣은 것 먼저)과 반대예요.

| | 스택 (Day 8) | 큐 (오늘) |
| --- | --- | --- |
| 꺼내는 쪽 | 맨 뒤 (가장 최근) | 맨 앞 (가장 오래된) |
| 예 | 되돌리기, 괄호 짝 | 대기 줄, 차례대로 처리, BFS (Day 24) |
| Python | `list`의 `append` / `pop()` | `deque`의 `append` / `popleft()` |

## 1. 리스트로 큐를 만들면 느려요
```python
q = [1, 2, 3]
q.append(4)       # 뒤에 넣기: O(1)
x = q.pop(0)      # 앞에서 꺼내기: O(N)
```
- `q.pop(0)`은 맨 앞을 꺼낸 뒤 **나머지를 전부 한 칸씩 앞으로 당겨요.** 그래서 길이가 N이면 O(N)이에요.
- 오늘 P1의 큰 테스트(15만 명이 줄 선 상태에서 5만 번 호출)로 재 보면:
  `list.pop(0)` 약 1.26초, `deque.popleft()` 약 0.10초예요. 제한 시간 2초에서 리스트는 아슬아슬해요.

## 2. `deque` 기본 사용법
`deque`(덱, double-ended queue)는 **앞과 뒤 양쪽 모두** O(1)로 넣고 뺄 수 있어요.
```python
from collections import deque

q = deque()
q.append('kim')
q.append('lee')
q.append('park')
print(q[0])           # kim  (맨 앞 보기)
print(q.popleft())    # kim  (맨 앞 꺼내기)
print(q)              # deque(['lee', 'park'])
print(len(q))         # 2
```
- `from collections import deque` → 파이썬에 들어 있는 `collections` 도구 상자에서 `deque`를 가져와요. 파일 맨 위에 한 번 써요.
- `q = deque()` → 빈 덱. `deque([1, 2, 3])`처럼 리스트로 시작할 수도 있어요.
- `q.append(x)` → 맨 **뒤**에 넣기 (줄 서기).
- `q.popleft()` → 맨 **앞**을 꺼내기 (차례 부르기). O(1).
- `q[0]` → 맨 앞 보기, `q[-1]` → 맨 뒤 보기.
- `len(q)`, `if q:` → 리스트와 똑같이 써요. 빈 덱에서 `popleft()` 하면 `IndexError`예요.

## 3. 양쪽 다 쓰기
```python
from collections import deque
d = deque([2, 3])
d.appendleft(1)   # deque([1, 2, 3])
d.append(4)       # deque([1, 2, 3, 4])
d.pop()           # 4 꺼냄 -> deque([1, 2, 3])
d.popleft()       # 1 꺼냄 -> deque([2, 3])
```
- `appendleft(x)` → 맨 앞에 넣기. `pop()` → 맨 뒤 꺼내기.
- 덱 하나로 스택(`append` + `pop`)도, 큐(`append` + `popleft`)도 할 수 있어요.
- 단, `d[i]`로 **가운데** 칸을 읽는 건 느려요 (O(N)). 덱은 양 끝 전용이에요.

## 4. 큐로 "차례대로 돌아가며 처리하기" (오늘 P2의 핵심)
작업을 조금씩 돌아가며 처리하는 방식을 **라운드 로빈**이라고 해요. 운영체제가 여러 프로그램을 번갈아 실행할 때 쓰는 방식이에요.
```python
from collections import deque
q = deque([('A', 5), ('B', 2)])
slice_ = 3
now = 0
while q:
    name, left = q.popleft()
    run = min(slice_, left)
    now += run
    left -= run
    if left > 0:
        q.append((name, left))
    else:
        print(name, now)
```
출력: `B 5`, `A 7`
- `deque([('A', 5), ('B', 2)])` → 덱의 각 칸에 `(이름, 남은 시간)` **튜플**을 넣었어요. 두 값을 한 칸에 묶어 다닐 수 있어요.
- `while q:` → 줄에 작업이 남아 있는 동안 반복해요.
- `name, left = q.popleft()` → 맨 앞 작업을 꺼내 튜플을 두 변수로 나눠 받아요.
- `run = min(slice_, left)` → 한 번에 최대 `slice_`만큼, 남은 게 더 적으면 남은 만큼만 처리해요.
- `now += run` → 흐른 시간을 더해요.
- `left > 0`이면 아직 안 끝났으니 줄 **맨 뒤**로 다시 보내요(`append`). 끝났으면 완료 시각을 출력해요.
- 변수 이름 `slice_` → `slice`는 파이썬에 이미 있는 이름이라, 겹치지 않게 뒤에 `_`를 붙였어요.

| 꺼낸 작업 | 처리 | now | 줄 상태 |
| --- | --- | --- | --- |
| A (5) | 3 | 3 | [B 2, A 2] |
| B (2) | 2 | 5 → **B 끝** | [A 2] |
| A (2) | 2 | 7 → **A 끝** | [] |

## 오늘 새로 나온 문법 정리
| 문법 | 뜻 | 예 |
| --- | --- | --- |
| `from collections import deque` | 덱 불러오기 | |
| `deque()`, `deque(리스트)` | 빈 덱, 리스트로 시작하는 덱 | |
| `q.append(x)` / `q.appendleft(x)` | 뒤에 / 앞에 넣기 | |
| `q.popleft()` / `q.pop()` | 앞에서 / 뒤에서 꺼내기 | |
| `q[0]`, `q[-1]` | 맨 앞, 맨 뒤 보기 | |
| `(a, b)` 튜플을 칸에 넣기 | 값 두 개를 묶어 한 칸에 | `q.append((1, 5))` |
| `x, y = 튜플` | 튜플을 두 변수로 나누기 | `i, r = (1, 5)` |
| `min(a, b)` | 둘 중 작은 값 | `min(3, 2)` → `2` |
| `f"{i} {now}"` | f-문자열로 출력 줄 만들기 (Day 2) | `f"{1} {5}"` → `"1 5"` |

## 오늘의 문제
- `p1.md` 창구 번호표 (쉬움)
- `p2.md` 작업 스케줄러 (보통)
