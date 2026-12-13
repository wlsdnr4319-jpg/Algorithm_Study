import sys                       # 빠른 입력 도구를 불러와요
input = sys.stdin.readline       # 앞으로 input()은 빠른 입력이에요

n, q = map(int, input().split())          # 일수 N, 질문 수 Q
a = list(map(int, input().split()))       # 일별 순입금액 N개

# 누적합 만들기: p[k] = a[0] + ... + a[k-1] (앞에서부터 k개의 합)
p = [0] * (n + 1)                # N+1칸. p[0] = 0 (아무것도 안 더한 합)
for i in range(n):
    p[i + 1] = p[i] + a[i]       # 앞까지의 합 + 지금 값

out = []                         # 답을 모을 리스트 (마지막에 한 번에 출력)
for _ in range(q):
    l, r = map(int, input().split())      # l번째 ~ r번째 날 (1부터 셈)
    out.append(p[r] - p[l - 1])           # (1~r번째 합) - (1~l-1번째 합) = l~r번째 합

print('\n'.join(map(str, out)))  # 한 줄에 하나씩, 한 번에 출력
