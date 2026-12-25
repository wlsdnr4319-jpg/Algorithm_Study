# Day 18. 백트래킹: 가지치기

백트래킹(Day 17)은 모든 경우를 만들어요. **가지치기(pruning)**는 "이 길은 더 가 봐야 **답이 될 수 없다**"는 것을 알면
**그 아래를 통째로 건너뛰는** 방법이에요. 답은 같고, 속도만 훨씬 빨라져요.

| 가지치기 종류 | 생각 | 예 |
| --- | --- | --- |
| 한도 초과 | 합이 이미 목표를 넘음 (모두 양수일 때) | 부분집합의 합 |
| 최선보다 나쁨 | 지금 비용이 이미 지금까지의 최선 이상 | 최소 비용 찾기 |
| 대칭 제거 | 똑같은 상황을 다른 이름으로 또 시도 | 빈 상자 여러 개 |
| 도달 불가 | 남은 것을 다 더해도 모자람 | 목표 합 채우기 |

## 1. 정렬 + 한도 초과 (오늘 P1)
```python
a = sorted([4, 1, 3, 2])
target = 5

def go(start, cur, path):
    for i in range(start, len(a)):
        v = cur + a[i]
        if v > target:
            break
        if v == target:
            print(path + [a[i]])
        go(i + 1, v, path + [a[i]])

go(0, 0, [])   # [1, 4] [2, 3]
```
- `sorted(...)` → 작은 것부터 정렬해야 아래의 `break`가 맞아요.
- `v > target` → 값이 모두 양수라 더해 갈수록 커져요. **a[i]가 넘으면 그 뒤의 더 큰 값도 전부 넘으니** `continue`가 아니라 `break`예요.
- `path + [a[i]]` → 새 리스트를 만들어 넘겨요. `append`/`pop` 되돌리기가 필요 없지만 조금 느려요.

## 2. 최선보다 나쁘면 그만두기
```python
best = [float('inf')]

def go(i, cost):
    if cost >= best[0]:
        return
    if i == 3:
        best[0] = cost
        return
    for extra in [5, 2, 7]:
        go(i + 1, cost + extra)

go(0, 0)
print(best[0])   # 6
```
- `if cost >= best[0]: return` → 비용이 음수가 아니면 더 가 봐야 늘기만 해요. 이미 최선 이상이면 버려요.
- **좋은 답을 빨리 찾을수록** 많이 잘려요. 그래서 유망한 것부터 시도하면 좋아요.

## 3. 대칭 제거 (오늘 P2)
상자 3개가 모두 비어 있을 때, 첫 물건을 1번, 2번, 3번 상자에 넣는 것은 **이름만 다른 같은 상황**이에요.
```python
bins = [0, 0, 0]
tried = set()
for j in range(3):
    if bins[j] in tried:
        continue
    tried.add(bins[j])
    print(j)        # 0 만 출력
```
- `tried` → 이번 물건을 **이미 넣어 본 "현재 담긴 양"**을 기억해요.
- 담긴 양이 같은 상자는 어느 것에 넣어도 결과가 같으니 한 번만 해 봐요.

## 4. 큰 것부터 처리하기
```python
weights = [2, 7, 3, 6]
weights.sort(reverse=True)
print(weights)     # [7, 6, 3, 2]
```
- 큰 물건은 넣을 곳이 적어서 **실패를 일찍 발견**해요. 가지치기 효과가 커져요.

## 5. 하한(lower bound)으로 시작하기
```python
total, C = 23, 10
k = (total + C - 1) // C
print(k)     # 3
```
- 상자 용량이 `C`이고 총무게가 `total`이면 아무리 잘 넣어도 최소 `ceil(total / C)`개가 필요해요.
- 그 값부터 하나씩 늘려 가며 "k개로 되나?"를 시도하면 불필요한 탐색을 줄여요.
- `(total + C - 1) // C`는 올림 나눗셈이에요 (Day 13).

## 6. 흔한 실수
- `break`와 `continue` 혼동 → 정렬 전에 `break`를 쓰면 답이 빠져요.
- 되돌리기를 빼먹기
- 음수가 있는데 "한도 초과"로 자르기 → 나중에 줄어들 수 있어서 틀려요.
- 가지치기 조건을 `>`로 할지 `>=`로 할지: 최솟값 **하나만** 필요하면 `>=`로 더 많이 잘라도 돼요.

## 오늘 새로 나온 문법 정리
| 문법 | 뜻 | 예 |
| --- | --- | --- |
| `break` | 반복문을 바로 끝냄 | 정렬 후 한도 초과 |
| `path + [x]` | x를 붙인 새 리스트 | `[1] + [2]` → `[1, 2]` |
| `tried = set()` | 이미 해 본 값 기억 | `if v in tried: continue` |
| `nonlocal x` | 바깥 함수의 변수 바꾸기 | 중첩 함수 안에서 |
| `return True / False` | 성공 여부를 위로 알리기 | `if go(i+1): return True` |

## 오늘의 문제
- `p1.md` 정확히 맞추는 상품권 조합 (쉬움)
- `p2.md` 필요한 서버 최소 대수 (보통)
