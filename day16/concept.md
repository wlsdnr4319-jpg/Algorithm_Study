# Day 16. 브루트포스

**브루트포스(brute force, 완전탐색)**는 **가능한 경우를 전부 해 보는** 방법이에요. 가장 단순하지만, 정확해요.
핵심은 두 가지예요. **(1) 경우의 수를 세어 시간 안에 되는지 확인하기, (2) 빠짐없이, 중복 없이 만들기.**

| 반복 모양 | 경우의 수 | N이 이 정도면 가능 (Python) |
| --- | --- | --- |
| for 1겹 | N | 약 1,000,000 ~ 10,000,000 |
| for 2겹 (쌍) | N² | N ≤ 약 2,000 |
| for 3겹 (세 개) | N³ | N ≤ 약 200 |
| 모든 부분집합 | 2^N | N ≤ 약 20 |
| 모든 순서 | N! | N ≤ 약 9 |

Python은 1초에 대략 **수백만 ~ 천만 번**의 단순한 연산을 해요. 문제의 N을 보고 먼저 곱셈을 해 보세요.

## 1. 모든 쌍 보기
```python
a = [3, 8, 2]
n = len(a)
for i in range(n):
    for j in range(i + 1, n):
        print(a[i], a[j])
# 3 8 / 3 2 / 8 2
```
- `range(n)` → `0, 1, …, n-1`이에요. 0부터 세요.
- `range(i + 1, n)` → j는 i **다음**부터예요. 그래서 같은 것을 두 번 고르거나 (i, j)와 (j, i)를 중복으로 보지 않아요.
- `for j in range(n)`으로 쓰면 자기 자신과의 쌍과 중복 쌍이 생겨요. (흔한 실수)

## 2. `itertools`로 쉽게 만들기
```python
from itertools import combinations, product

for x, y in combinations([3, 8, 2], 2):
    print(x, y)            # 3 8, 3 2, 8 2

for c in product(range(2), repeat=3):
    print(c)               # (0, 0, 0) (0, 0, 1) ... (1, 1, 1)
```
- `combinations(목록, k)` → **순서 없이** k개 고르는 모든 방법이에요. 위의 두 겹 for와 같아요.
- `product(range(2), repeat=3)` → 0/1을 3번 고르는 **모든 조합(8가지)**이에요. "각 항목을 넣을까 말까"에 써요.
- `for x, y in ...` → 튜플의 두 값을 바로 나눠 받아요.
- 순서가 중요한 모든 배열은 `permutations`예요. 내일(Day 17)은 직접 만드는 법을 배워요.

## 3. 반복 하나 줄이기 (오늘 P2의 핵심)
셋 중 둘을 정하면 **마지막 하나는 계산으로 정해지는** 경우가 많아요.
```python
x, a, b, c = 1300, 500, 300, 200
for i in range(x // a + 1):
    for j in range((x - i * a) // b + 1):
        rest = x - i * a - j * b
        if rest % c == 0:
            print(i, j, rest // c)
```
- `x // a + 1` → a짜리를 0장부터 최대 장수까지 써요. `+ 1`이 없으면 최대 장수를 빼먹어요.
- `rest % c == 0` → 남은 금액이 c로 나누어떨어지면 가능해요. `%`는 나머지예요.
- `rest // c` → c짜리의 장수예요. 세 번째 for가 필요 없어요.

## 4. `any` / `all`로 조건 확인하기 (오늘 P1)
```python
busy = [(10, 20), (30, 40)]
s, e = 18, 25
print(any(a < e and s < b for a, b in busy))   # True
print(all(b <= s or e <= a for a, b in busy))  # False
```
- `any(...)` → 하나라도 참이면 `True`, `all(...)` → 모두 참이어야 `True`예요.
- 구간 `[s, e)`와 `[a, b)`가 **겹치는** 조건은 `a < e and s < b`예요. 끝점이 딱 붙는 것(`b == s`)은 겹치지 않아요.
- 괄호 안의 `식 for ...`는 하나씩 만들어 검사하고, 결과가 정해지면 바로 멈춰요.

## 5. 가장 좋은 답 저장하기
```python
best = -1
for v in [3, 9, 4]:
    if v > best:
        best = v
print(best)    # 9
```
- `best`를 "아직 없음"을 뜻하는 값(`-1` 등)으로 시작해요. 최솟값을 찾을 땐 아주 큰 값으로 시작해요.
- 더 좋은 것을 만나면 갱신해요.

## 6. 흔한 실수
- 경우의 수를 안 세고 3중 for → 시간 초과
- `range`의 끝을 빠뜨림(`x // a`까지 **포함**하려면 `+ 1`)
- 가능한 답이 없을 때 처리(`-1`) 잊기
- 반복 중인 리스트를 지우거나 늘리기 → 결과가 이상해져요

## 오늘 새로 나온 문법 정리
| 문법 | 뜻 | 예 |
| --- | --- | --- |
| `range(i + 1, n)` | i 다음부터 | 쌍을 중복 없이 |
| `combinations(a, k)` | 순서 없이 k개 고르기 | `combinations([1,2,3], 2)` → 3가지 |
| `product(x, repeat=k)` | k번 고르는 모든 방법 | `product(range(2), repeat=3)` → 8가지 |
| `any(...)` / `all(...)` | 하나라도 / 모두 참 | `any(v > 2 for v in a)` |
| `float('inf')` | 무한대 (최솟값 초깃값) | `best = float('inf')` |
| `for ... else` | break 없이 끝나면 else 실행 | 못 찾았을 때 `-1` |

## 오늘의 문제
- `p1.md` 회의 시간 찾기 (쉬움)
- `p2.md` 최소 지폐 수 (보통)
