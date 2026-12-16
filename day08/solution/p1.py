import sys                       # 빠른 입력 도구를 불러와요
input = sys.stdin.readline       # 앞으로 input()은 빠른 입력이에요

n = int(input())                 # 명령 수 N
st = []                          # 문서의 단어들을 쌓는 스택 (맨 뒤 = 가장 최근 단어)

for _ in range(n):
    cmd = input().split()        # "TYPE kim" -> ["TYPE", "kim"],  "UNDO" -> ["UNDO"]
    if cmd[0] == 'TYPE':         # 단어 추가 명령이면
        st.append(cmd[1])        #   스택 맨 위에 쌓아요
    else:                        # UNDO 명령이면
        if st:                   #   지울 단어가 있을 때만 (빈 스택에서 pop하면 에러)
            st.pop()             #   가장 최근 단어를 꺼내 버려요

if st:                           # 남은 단어가 있으면
    print(' '.join(st))          #   아래(처음)부터 순서대로 공백으로 이어 출력
else:
    print('EMPTY')
