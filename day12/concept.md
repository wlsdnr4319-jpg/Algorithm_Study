# Day 12. 이분 탐색

**이분 탐색(binary search)**은 **정렬된 데이터**에서 가운데를 보고 "찾는 값은 왼쪽/오른쪽 절반에 있다"며
범위를 매번 **절반씩 줄여** 가는 방법이에요. 사전에서 단어를 찾을 때 가운데부터 펼쳐 보는 것과 같아요.

| 방법 | 한 번 찾는 시간 | N = 200,000일 때 비교 횟수 |
| --- | --- | --- |
| 처음부터 하나씩 (`in`, `for`) | O(N) | 최대 200,000번 |
| 이분 탐색 | O(log N) | 약 18번 |

질의가 M개면 선형 탐색은 O(N·M)이라 N = M = 200,000에서 시간 초과예요. 이분 탐색은 O(M log N)이라 아주 빨라요.
**전제 조건: 데이터가 정렬되어 있어야 해요.** (정렬은 Day 11, O(N log N) 한 번)

## 1. `bisect` 모듈 (코테에서는 이걸 써요)
```python
from bisect import bisect_left, bisect_right

a = [10, 20, 20, 20, 30, 40]
print(bisect_left(a, 20))    # 1
print(bisect_right(a, 20))   # 4
print(bisect_left(a, 25))    # 4
print(bisect_right(a, 5))    # 0
print(bisect_left(a, 99))    # 6
```
- `from bisect import ...` → 정렬된 리스트에서 위치를 찾아 주는 함수를 불러와요.
- `bisect_left(a, x)` → x를 넣어도 정렬이 유지되는 **가장 왼쪽 위치**예요. 곧 "x **이상**인 첫 원소의 번호"예요.
  20이 처음 나오는 번호 1을 돌려줘요.
- `bisect_right(a, x)` → 가장 **오른쪽 위치**예요. 곧 "x **초과**인 첫 원소의 번호"예요. 20 다음 원소 번호 4예요.
- 리스트에 없는 값(25)이면 둘 다 "넣을 자리"를 돌려줘요. 모든 원소보다 크면 `len(a)`(6)이에요.
- 인덱스는 0부터예요. 돌려주는 값은 "번호"이면서 "그 앞에 있는 원소의 개수"이기도 해요.

## 2. 자주 쓰는 세 가지 질문
```python
from bisect import bisect_left, bisect_right
a = [10, 20, 20, 20, 30, 40]

x = 20
print(bisect_right(a, x) - bisect_left(a, x))   # 3     x가 몇 개?
print(bisect_right(a, 25))                      # 4     25 이하는 몇 개?
print(len(a) - bisect_left(a, 25))              # 2     25 이상은 몇 개?
i = bisect_left(a, 25)
print(i < len(a) and a[i] == 25)                # False 25가 있나?
```
- **x의 개수** = `bisect_right - bisect_left`. 같은 값이 여러 번 있어도 돼요.
- **x 이하의 개수** = `bisect_right(a, x)`. (x 초과인 첫 번호 = 그 앞의 개수)
- **x 이상의 개수** = `len(a) - bisect_left(a, x)`.
- **x가 있는지**: `i = bisect_left(a, x)` 후 `i < len(a)`이고 `a[i] == x`이면 있어요. `i < len(a)`를 **먼저** 검사해야 해요.
  `i == len(a)`일 때 `a[i]`를 읽으면 `IndexError`예요. (`and`는 앞이 거짓이면 뒤를 보지 않아요.)

## 3. 가장 가까운 값 찾기 (오늘 P2)
```python
from bisect import bisect_left
a = [10, 20, 30, 50]
x = 34
i = bisect_left(a, x)        # 34 이상인 첫 번호 = 3 (50)
cands = []
if i > 0:
    cands.append(a[i - 1])   # 바로 왼쪽 후보 (30)
if i < len(a):
    cands.append(a[i])       # 바로 오른쪽 후보 (50)
print(min(cands, key=lambda v: (abs(v - x), v)))   # 30
```
- x와 가장 가까운 값은 x 바로 왼쪽 원소 아니면 바로 오른쪽 원소예요. 두 후보만 비교하면 돼요.
- `i > 0`일 때만 왼쪽 후보가 있고, `i < len(a)`일 때만 오른쪽 후보가 있어요. 맨 앞/맨 뒤에서 범위를 벗어나지 않게 해요.
- `min(cands, key=lambda v: (abs(v - x), v))` → 거리가 가까운 쪽을, 거리가 같으면 값이 작은 쪽을 골라요. (Day 11의 튜플 key)
- `abs(v - x)`는 두 수의 거리(절댓값)예요.

## 4. 직접 짜 보기 (원리 이해용)
```python
def lower_bound(a, x):
    lo, hi = 0, len(a)
    while lo < hi:
        mid = (lo + hi) // 2
        if a[mid] < x:
            lo = mid + 1
        else:
            hi = mid
    return lo
```
- `lo`, `hi` → 답이 있을 수 있는 범위 `[lo, hi)`예요. 처음엔 리스트 전체 `0 ~ len(a)`예요.
- `while lo < hi:` → 범위에 후보가 남아 있는 동안 반복해요.
- `mid = (lo + hi) // 2` → 가운데 번호예요. `//`는 몫(정수 나눗셈)이에요.
- `a[mid] < x` → 가운데가 x보다 작으면 답은 **오른쪽**이에요. `lo = mid + 1`(mid도 제외).
- 아니면(`a[mid] >= x`) 답은 mid이거나 **왼쪽**이에요. `hi = mid`(mid는 남겨 둬요).
- 범위가 한 칸 줄어들 때마다 절반이 되니 최대 `log₂ N`번 반복해요. 끝나면 `lo`가 "x 이상인 첫 번호"예요.
- `bisect_left`와 똑같은 결과예요. 시험에서는 `bisect`를 쓰면 되지만, 내일(Day 13) 배울 "매개변수 탐색"은 이 틀을 직접 써요.

## 5. 흔한 실수
- **정렬 안 하고 `bisect`** → 에러 없이 이상한 값이 나와요. `a.sort()`를 먼저 해요.
- `bisect_left`와 `bisect_right` 헷갈림 → "이상 / 초과"로 기억해요. 같은 값이 없으면 둘은 같아요.
- 반복문 안에서 매번 `a.sort()` → 느려요. 정렬은 한 번만 해요.
- `while lo <= hi`와 `hi = mid`를 섞어 쓰면 무한 반복이 돼요. 틀을 하나 정해 통째로 외워요.
- 질의마다 `x in a` (리스트) → O(N)이에요. "있는지"만 알면 되고 순서가 필요 없으면 `set`이 O(1)이에요 (Day 3).

## 오늘 새로 나온 문법 정리
| 문법 | 뜻 | 예 |
| --- | --- | --- |
| `from bisect import bisect_left, bisect_right` | 이분 탐색 도구 불러오기 | |
| `bisect_left(a, x)` | x 이상인 첫 번호 O(log N) | `[1,2,2,3]`에서 x=2 → 1 |
| `bisect_right(a, x)` | x 초과인 첫 번호 O(log N) | `[1,2,2,3]`에서 x=2 → 3 |
| `bisect_right(a, x) - bisect_left(a, x)` | x의 개수 | → 2 |
| `abs(v)` | 절댓값 (거리) | `abs(-3)` → `3` |
| `lo, hi = 0, len(a)` | 두 변수를 한 줄에 대입 | |
| `(lo + hi) // 2` | 가운데 번호 (몫) | `(0+7)//2` → `3` |
| `while lo < hi:` | 범위가 남아 있는 동안 반복 | |

## 오늘의 문제
- `p1.md` 한도 이하 거래 건수 (쉬움)
- `p2.md` 가장 가까운 환율 찾기 (보통)
