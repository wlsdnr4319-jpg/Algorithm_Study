import sys                         # 빠른 입력 도구를 불러와요
input = sys.stdin.readline         # 앞으로 input()은 빠른 입력이에요

h, w, k = map(int, input().split())        # 행, 열, 회전 횟수
g = [input().strip() for _ in range(h)]    # 이미지 (줄바꿈은 빼요)

for _ in range(k % 4):                     # 4번이면 제자리라 나머지만 돌려요
    g = [''.join(col) for col in zip(*g[::-1])]   # 시계 방향 90도 회전

print('\n'.join(g))                        # 한 줄씩 출력
