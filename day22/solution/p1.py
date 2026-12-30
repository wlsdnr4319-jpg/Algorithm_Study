import sys                                 # 빠른 입력 도구를 불러와요
input = sys.stdin.readline                 # 앞으로 input()은 빠른 입력이에요

n, m = map(int, input().split())           # 직원 수 N, 연락 쌍 수 M
adj = [[] for _ in range(n + 1)]           # 1번부터 쓰려고 N+1칸
for _ in range(m):
    u, v = map(int, input().split())
    adj[u].append(v)                       # 양방향이라 양쪽에 추가
    adj[v].append(u)

out = []                                   # 출력할 줄
for i in range(1, n + 1):                  # 1번부터 N번까지
    adj[i].sort()                          # 이웃을 번호 순으로
    out.append(' '.join(map(str, [len(adj[i])] + adj[i])))   # 차수 + 이웃들
print('\n'.join(out))                      # 한 번에 출력
