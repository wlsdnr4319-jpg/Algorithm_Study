import sys                                 # 빠른 입력 도구를 불러와요
input = sys.stdin.readline                 # 앞으로 input()은 빠른 입력이에요


def main():                                # return으로 끝내려고 함수로 감싸요
    n, m = map(int, input().split())
    adj = [[] for _ in range(n + 1)]
    for _ in range(m):
        u, v = map(int, input().split())
        adj[u].append(v)
        adj[v].append(u)

    color = [-1] * (n + 1)                 # -1은 아직 안 칠함
    total = 0                              # A조 최대 인원
    for s in range(1, n + 1):
        if color[s] != -1:                 # 이미 칠한 덩어리면 건너뛰어요
            continue
        color[s] = 0
        stack = [s]
        cnt = [1, 0]                       # 색 0, 색 1의 인원
        while stack:
            u = stack.pop()
            for v in adj[u]:
                if color[v] == -1:
                    color[v] = 1 - color[u]   # 반대 색
                    cnt[color[v]] += 1
                    stack.append(v)
                elif color[v] == color[u]:    # 이웃이 같은 색이면 불가능
                    print(-1)
                    return
        total += max(cnt)                  # 더 많은 색을 A조로
    print(total)


main()
