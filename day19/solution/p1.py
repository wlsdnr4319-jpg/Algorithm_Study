import sys                         # 빠른 입력 도구를 불러와요
input = sys.stdin.readline         # 앞으로 input()은 빠른 입력이에요

s = 0                              # 권한 전체를 담는 정수 (처음엔 아무것도 없음)
out = []                           # 출력할 값들

for _ in range(int(input())):      # 명령 M개
    cmd = input().split()          # "add 3" -> ["add", "3"],  "count" -> ["count"]
    if cmd[0] == 'count':          # 개수 세기
        out.append(bin(s).count('1'))   # 켜진 비트의 수
        continue                   # 아래 코드는 건너뛰어요
    bit = 1 << (int(cmd[1]) - 1)   # x번 권한의 비트
    if cmd[0] == 'add':
        s |= bit                   # 켜기
    elif cmd[0] == 'remove':
        s &= ~bit                  # 끄기
    elif cmd[0] == 'toggle':
        s ^= bit                   # 뒤집기
    else:                          # check
        out.append(1 if s & bit else 0)   # 있으면 1, 없으면 0

print('\n'.join(map(str, out)))    # 한 번에 출력
