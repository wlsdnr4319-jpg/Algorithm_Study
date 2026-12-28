import sys                         # 빠른 입력 도구를 불러와요
input = sys.stdin.readline         # 앞으로 input()은 빠른 입력이에요

h, w, q = map(int, input().split())        # 행, 열, 명령 수
g = [input().strip() for _ in range(h)]    # 창고 모양
r, c, d = input().split()                  # 시작 행, 열, 방향
r, c = int(r) - 1, int(c) - 1              # 0부터 세는 좌표로
d = 'NESW'.index(d)                        # 방향을 0~3 번호로
dr = [-1, 0, 1, 0]                         # N, E, S, W의 행 이동
dc = [0, 1, 0, -1]                         # N, E, S, W의 열 이동

visited = {(r, c)}                         # 지나간 칸 (시작 칸 포함)

for _ in range(q):
    cmd = input().split()                  # ["L"] / ["R"] / ["F", "3"]
    if cmd[0] == 'L':
        d = (d - 1) % 4                    # 왼쪽으로 돌기
    elif cmd[0] == 'R':
        d = (d + 1) % 4                    # 오른쪽으로 돌기
    else:
        for _ in range(int(cmd[1])):       # 최대 k칸
            nr, nc = r + dr[d], c + dc[d]  # 다음 칸
            if not (0 <= nr < h and 0 <= nc < w) or g[nr][nc] == '#':
                break                      # 밖이거나 벽이면 멈춤 (k가 커도 여기서 끝나요)
            r, c = nr, nc                  # 이동
            visited.add((r, c))            # 지나간 칸 기록

print(r + 1, c + 1, 'NESW'[d])             # 1부터 세는 좌표로 출력
print(len(visited))                        # 지나간 칸의 수
