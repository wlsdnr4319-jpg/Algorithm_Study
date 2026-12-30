import sys                                 # 빠른 입력 도구를 불러와요
input = sys.stdin.readline                 # 앞으로 input()은 빠른 입력이에요

n, m, q = map(int, input().split())        # 회사 수, 거래 쌍 수, 질의 수
adj = [set() for _ in range(n + 1)]        # 이웃을 집합으로
for _ in range(m):
    u, v = map(int, input().split())
    adj[u].add(v)                          # 양방향
    adj[v].add(u)

out = []
for _ in range(q):
    a, b = map(int, input().split())
    direct = 1 if b in adj[a] else 0       # 직접 거래하는가 (O(1))
    common = len(adj[a] & adj[b])          # 두 이웃 집합의 교집합 크기
    out.append(f"{direct} {common}")
print('\n'.join(out))
