from itertools import combinations             # 조합을 만들어 주는 도구

n, k, d = map(int, input().split())            # 상품 수 N, 고를 개수 K, 배수 D
a = list(map(int, input().split()))            # 가격 N개

count = 0                                      # 조건에 맞는 묶음 수
for c in combinations(a, k):                   # K개를 고르는 모든 방법
    if sum(c) % d == 0:                        # 합이 D의 배수면
        count += 1                             # 하나 세요
print(count)
