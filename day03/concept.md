# Day 3. 해시 (dict, set)

"이 값이 전에 나왔나?", "몇 번 나왔나?"를 **O(1)**에 답해 주는 자료구조가 해시예요.
Python에서는 `dict`(딕셔너리)와 `set`(셋)이 해시예요. 기초는 `day00/concept.md` 8번에 있어요.

## 1. 왜 해시가 필요할까?
```python
a = [5, 3, 9, 1]
print(9 in a)        # True, 하지만 리스트를 처음부터 훑어서 O(N)

s = {5, 3, 9, 1}
print(9 in s)        # True, 바로 찾아서 O(1)
```
- 리스트에서 `in`은 앞에서부터 하나씩 비교해요. N개면 최대 N번이에요.
- 셋은 값을 넣을 때 **위치를 계산해서** 저장해 두기 때문에, 찾을 때도 바로 그 위치를 봐요.
- 반복문 안에서 `x in 리스트`를 쓰면 O(N²)이 돼요. 이럴 때 셋으로 바꾸면 O(N)이 돼요.

| 연산 | 리스트 | 셋 / 딕셔너리 |
| --- | --- | --- |
| `x in 모음` | O(N) | O(1) |
| 추가 | O(1) (`append`) | O(1) (`add`, `d[k] = v`) |
| 삭제 | O(N) (`remove`) | O(1) (`discard`, `del d[k]`) |
| 순서 / 번호로 접근 | 가능 (`a[0]`) | 불가 |

## 2. 딕셔너리 기본: 키 → 값
```python
bal = {}
bal["kim"] = 1000
bal["lee"] = 500
bal["kim"] = bal["kim"] - 300
print(bal)             # {'kim': 700, 'lee': 500}
print(bal["lee"])      # 500
print("park" in bal)   # False
print(len(bal))        # 2
```
- `bal = {}` → 빈 딕셔너리를 만들어요. (빈 셋은 `set()`이에요. `{}`는 딕셔너리!)
- `bal["kim"] = 1000` → 키 `"kim"`에 값 1000을 저장해요. 키가 없으면 새로 만들어요.
- `bal["kim"] = bal["kim"] - 300` → 저장된 값을 꺼내 300을 뺀 뒤 다시 저장해요.
- `bal["lee"]` → 키로 값을 꺼내요.
- `"park" in bal` → **키**가 있는지 검사해요 (값이 아니라 키!).
- 주의: 없는 키를 `bal["park"]`처럼 꺼내면 `KeyError` 에러가 나요.

## 3. 개수 세기 패턴 (가장 많이 씀)
```python
words = ["A", "B", "A", "C", "A"]
cnt = {}
for w in words:
    cnt[w] = cnt.get(w, 0) + 1
print(cnt)             # {'A': 3, 'B': 1, 'C': 1}
```
- `cnt.get(w, 0)` → 키 `w`가 있으면 그 값, **없으면 0**을 돌려줘요. 그래서 KeyError가 안 나요.
- `+ 1` 해서 다시 `cnt[w]`에 저장 → 처음 나온 글자는 1, 두 번째는 2, …
- 이 한 줄 `cnt[w] = cnt.get(w, 0) + 1`을 외워 두세요. 해시 문제의 절반은 이걸로 시작해요.

같은 걸 `if`로 쓰면 이렇게 돼요.
```python
if w in cnt:
    cnt[w] += 1
else:
    cnt[w] = 1
```
- 키가 이미 있으면 1을 더하고, 없으면 1로 새로 만들어요. 결과는 같아요.

## 4. 딕셔너리 훑기: `keys`, `values`, `items`
```python
cnt = {"A": 3, "B": 1, "C": 2}
for k in cnt:
    print(k)                 # A B C
for v in cnt.values():
    print(v)                 # 3 1 2
for k, v in cnt.items():
    print(k, v)              # A 3 / B 1 / C 2
print(max(cnt.values()))     # 3
print(sorted(cnt))           # ['A', 'B', 'C']
```
- `for k in cnt:` → 키를 하나씩 꺼내요. (`cnt.keys()`와 같아요)
- `.values()` → 값만 꺼내요. `max(cnt.values())`로 가장 많이 나온 횟수를 구할 수 있어요.
- `.items()` → `(키, 값)` 쌍을 꺼내요. `k, v`로 나눠 받으면 둘 다 쓸 수 있어요.
- `sorted(cnt)` → 키를 정렬한 리스트예요.
- Python 3.7부터 딕셔너리는 **처음 넣은 순서**를 기억해요. 그래서 "처음 나온 순서대로 출력"이 쉬워요.

## 5. 셋 기본: 중복 없는 모음
```python
s = set()
s.add("TX1")
s.add("TX2")
s.add("TX1")
print(len(s))          # 2
print("TX2" in s)      # True
s.discard("TX2")
print(s)               # {'TX1'}
```
- `s = set()` → 빈 셋. 반드시 `set()`으로 만들어요.
- `s.add(x)` → 추가. 이미 있으면 아무 일도 안 일어나요. 그래서 `TX1`을 두 번 넣어도 크기는 2예요.
- `s.discard(x)` → 삭제. 없어도 에러가 안 나요. (`remove`는 없으면 에러)
- 셋은 순서가 없어요. 출력 순서가 중요하면 정렬하거나 딕셔너리를 쓰세요.

```python
nums = [3, 1, 3, 2, 1]
print(len(set(nums)))  # 3 (서로 다른 값의 개수)
a = {1, 2, 3}
b = {2, 3, 4}
print(a & b)           # {2, 3} 교집합
print(a | b)           # {1, 2, 3, 4} 합집합
print(a - b)           # {1} 차집합
```
- `set(리스트)` → 리스트를 셋으로 바꾸며 중복을 없애요. `len`과 같이 쓰면 "서로 다른 값 개수"가 돼요.
- `&`, `|`, `-` → 교집합, 합집합, 차집합.

## 6. "짝 찾기" 패턴: 지금까지 본 값을 해시에 기억하기 (오늘 P2의 핵심)
"합이 K가 되는 두 수"처럼 **짝**을 찾는 문제는 이중 반복문(O(N²)) 대신 이렇게 풀어요.
```python
a = [2, 7, 4, 5]
k = 9
seen = set()
for x in a:
    if k - x in seen:
        print("짝 찾음:", k - x, x)
    seen.add(x)
```
출력: `짝 찾음: 2 7`, `짝 찾음: 4 5`
- `seen` → **지금까지 지나온** 값들을 담아 두는 셋.
- `k - x in seen` → x의 짝이 될 값은 `k - x`예요. 그게 앞에서 나왔는지 O(1)에 확인해요.
- `seen.add(x)` → 확인이 **끝난 뒤에** x를 넣어요. 먼저 넣으면 x가 자기 자신과 짝이 되는 실수가 생겨요
  (예: k = 10, x = 5일 때 5 하나로 5 + 5를 만들어 버림).
- 리스트를 한 번만 훑으니 O(N)이에요.
- 짝의 **개수**를 세려면 셋 대신 딕셔너리로 "그 값이 몇 번 나왔는지"를 기억하면 돼요.
  같은 값이 여러 번 나올 수 있기 때문이에요. 이게 오늘 P2예요.

## 7. 참고: `Counter`
```python
from collections import Counter
c = Counter(["A", "B", "A"])
print(c["A"])          # 2
print(c["Z"])          # 0
print(c.most_common(1))   # [('A', 2)]
```
- `from collections import Counter` → 개수 세기 전용 딕셔너리를 불러와요.
- `Counter(리스트)` → 3번의 개수 세기 패턴을 한 줄로 해줘요.
- 없는 키를 꺼내도 에러 없이 0이에요. `most_common(n)`은 많이 나온 순으로 n개를 줘요.
- 편하지만, 먼저 3번 패턴을 직접 쓸 줄 알아야 응용할 수 있어요.

## 오늘 새로 나온 문법 정리
| 문법 | 뜻 | 예 |
| --- | --- | --- |
| `d = {}` | 빈 딕셔너리 | |
| `d[k] = v` | 키 k에 값 v 저장 (없으면 새로 만듦) | `d["a"] = 1` |
| `d.get(k, 기본값)` | 값 꺼내기, 없으면 기본값 | `d.get("z", 0)` → `0` |
| `k in d` | 키가 있는지 | `"a" in d` → `True` |
| `d.keys()`, `d.values()`, `d.items()` | 키들, 값들, (키, 값) 쌍들 | `for k, v in d.items():` |
| `del d[k]` | 키 삭제 | |
| `s = set()` | 빈 셋 | |
| `s.add(x)`, `s.discard(x)` | 추가, 삭제 | |
| `set(리스트)` | 중복 제거한 셋 | `set([1, 1, 2])` → `{1, 2}` |
| `a & b`, `a \| b`, `a - b` | 교집합, 합집합, 차집합 | |
| `Counter(리스트)` | 개수 세기 딕셔너리 | `Counter("aab")["a"]` → `2` |
| `if not 리스트:` | 리스트가 비었으면 | `not []` → `True` |

## 오늘의 문제
- `p1.md` 중복 거래 탐지 (쉬움)
- `p2.md` 정산 금액 짝 찾기 (보통)
