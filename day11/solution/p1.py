import sys                         # 빠른 입력 도구를 불러와요
input = sys.stdin.readline         # 앞으로 input()은 빠른 입력이에요

n = int(input())                   # 고객 수 N
p = []                             # (이름, 금액) 목록
for _ in range(n):
    name, money = input().split()  # "kim 300" -> name="kim", money="300"
    p.append((name, int(money)))   # 금액은 숫자(int)로 바꿔서 저장

p.sort(key=lambda x: (-x[1], x[0]))   # 금액 큰 순(-금액), 같으면 이름 사전 순

print('\n'.join(x[0] for x in p))  # 정렬된 순서대로 이름만 한 줄씩 출력
