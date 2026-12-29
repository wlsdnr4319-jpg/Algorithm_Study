import sys                                     # 빠른 입력 도구를 불러와요
input = sys.stdin.readline                     # 앞으로 input()은 빠른 입력이에요

h, w = map(int, input().split())               # 격자 크기
g = [input().strip() for _ in range(h)]        # 격자

bit = {}                                       # 보물 좌표 -> 비트
need = 0                                       # 모든 보물이 켜진 값
for r in range(h):
    for c in range(w):
        if g[r][c] == 'S':                     # 시작 칸 위치 기억
            sr, sc = r, c
        if g[r][c] == '*':                     # 보물마다 비트 하나씩
            bit[(r, c)] = 1 << len(bit)
            need |= bit[(r, c)]

count = 0                                      # 찾은 경로 수
seen = {(sr, sc)}                              # 지금 경로에 들어 있는 칸


def dfs(r, c, got):                            # (r, c)에 있고, 모은 보물은 got
    global count
    if g[r][c] == 'E':                         # 도착하면 더 가지 않아요
        if got == need:                        # 보물을 다 모았을 때만
            count += 1
        return
    for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):   # 상하좌우
        if 0 <= nr < h and 0 <= nc < w and g[nr][nc] != '#' and (nr, nc) not in seen:
            seen.add((nr, nc))                 # 선택
            dfs(nr, nc, got | bit.get((nr, nc), 0))   # 보물이면 비트를 켜요
            seen.remove((nr, nc))              # 되돌리기


dfs(sr, sc, 0)
print(count)
