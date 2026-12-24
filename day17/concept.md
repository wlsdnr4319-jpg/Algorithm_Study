# Day 17. 백트래킹: 순열과 조합

**백트래킹(backtracking)**은 재귀(Day 15)로 선택을 하나씩 쌓아 가다가, **다 고르면 기록하고, 선택을 되돌린 뒤 다음 것을 시도**하는 방법이에요.

| 이름 | 뜻 | {1,2,3}에서 2개 | 경우의 수 |
| --- | --- | --- | --- |
| 순열 | **순서가 다르면 다른 것** | 12 13 21 23 31 32 | N!/(N-K)! |
| 조합 | 순서 없이 **무엇을 골랐나** | 12 13 23 | C(N, K) |

N = 8이면 순열 8! = 40,320이라 충분해요. N = 12면 약 4억 8천만이라 어려워요.

## 1. 기본 틀: 선택 → 재귀 → 되돌리기
```python
def pick(path):
    if len(path) == 2:
        print(path)
        return
    for x in [1, 2, 3]:
        path.append(x)
        pick(path)
        path.pop()

pick([])   # [1,1] [1,2] ... [3,3]  (같은 것도 다시 고름)
```
- `path` → 지금까지 고른 것을 담는 리스트예요.
- `if len(path) == 2:` → **종료 조건**이에요. 다 골랐으면 출력하고 끝내요.
- `path.append(x)` → 선택. `pick(path)` → 다음 자리를 고르러 들어가요.
- `path.pop()` → **되돌리기**예요. 안 하면 리스트가 계속 길어져요.

## 2. 순열: 이미 쓴 것은 건너뛰기
```python
a = [1, 2, 3]
used = [False] * len(a)
path = []

def perm():
    if len(path) == len(a):
        print(path)
        return
    for i in range(len(a)):
        if used[i]:
            continue
        used[i] = True
        path.append(a[i])
        perm()
        path.pop()
        used[i] = False

perm()   # [1,2,3] [1,3,2] [2,1,3] [2,3,1] [3,1,2] [3,2,1]
```
- `used[i]` → i번을 지금 경로에서 이미 썼는지 표시해요.
- `continue` → 이번 i는 건너뛰고 다음 반복으로 가요.
- 선택할 때 `True`, 되돌릴 때 `False`. **선택과 되돌리기는 항상 짝**이에요.
- `a`가 정렬되어 있으면 결과도 사전 순으로 나와요.

## 3. 조합: 시작 위치를 넘겨서 뒤에서만 고르기
```python
a = [1, 2, 3, 4]
path = []

def comb(start):
    if len(path) == 2:
        print(path)
        return
    for i in range(start, len(a)):
        path.append(a[i])
        comb(i + 1)
        path.pop()

comb(0)   # [1,2] [1,3] [1,4] [2,3] [2,4] [3,4]
```
- `comb(start)` → `start`번 이후에서만 골라요.
- `comb(i + 1)` → 다음 선택은 i **뒤**에서만 하니까 같은 묶음이 순서만 바뀌어 두 번 나오지 않아요.
- `comb(start + 1)`로 쓰면 틀려요. (흔한 실수)

## 4. 결과를 저장할 때는 복사해요
```python
result = []
path = [1, 2]
result.append(path[:])
path.pop()
print(result)   # [[1, 2]]
```
- `path[:]` → 리스트를 **복사**해요. `result.append(path)`로 쓰면 같은 리스트를 가리켜 나중에 바뀌어요.
- 문자열로 바꿔 저장해도 돼요: `' '.join(path)`.

## 5. 가장 좋은 답 찾기 (오늘 P2)
```python
best = [None, None]      # [비용, 경로]

def go(cost, path):
    if len(path) == 2:
        if best[0] is None or cost < best[0]:
            best[0] = cost
            best[1] = path[:]
        return
```
- 완성된 경우만 비교해요.
- `best[0] is None` → 아직 답이 없다는 뜻이에요. 사전 순으로 만들면서 `<`(작을 때만)로 갱신하면, **비용이 같을 때 먼저 나온(사전 순 앞) 것**이 남아요.
- 함수 안에서 바깥 변수를 **바꾸는** 대신 리스트 칸을 바꾸면 `global`이 필요 없어요.

## 6. 흔한 실수
- `pop()`이나 `used[i] = False`를 빼먹기
- 결과에 `path` 자체를 저장하기
- 조합에서 `start`를 잘못 넘기기
- 답이 하나도 없을 때(`-1`) 처리 빠뜨리기

## 오늘 새로 나온 문법 정리
| 문법 | 뜻 | 예 |
| --- | --- | --- |
| `path.append` / `path.pop()` | 선택 / 되돌리기 | 항상 짝 |
| `used = [False] * n` | 사용 표시 배열 | `used[i] = True` |
| `continue` | 이번 반복 건너뛰기 | `if used[i]: continue` |
| `path[:]` | 리스트 복사 | `res.append(path[:])` |
| `is None` | 값이 없음 확인 | `if x is None:` |
| 매개변수 `start` | 조합에서 고를 시작 위치 | `comb(i + 1)` |
| `' '.join(리스트)` | 문자열 이어 붙이기 | `' '.join(['a','b'])` |

## 오늘의 문제
- `p1.md` 프로젝트 팀 구성 (쉬움)
- `p2.md` 업무 배정 (보통)
