import sys                       # 빠른 입력 도구를 불러와요
input = sys.stdin.readline       # 앞으로 input()은 빠른 입력이에요

t = int(input())                 # 첫 줄: 계좌번호 개수 T
for _ in range(t):               # 계좌번호 T개를 하나씩 처리
    s = input().strip()          # 계좌번호 한 줄. strip()으로 끝의 줄바꿈(\n)을 지워요

    # 1단계: 숫자가 모두 몇 개인지 세요 (하이픈은 빼고)
    digits = 0
    for c in s:
        if c.isdigit():          # 이 글자가 숫자(0~9)면
            digits += 1          # 숫자 개수 +1

    # 2단계: 다시 앞에서부터 훑으며 결과 글자를 만들어요
    out = []                     # 결과 글자들을 모을 리스트
    seen = 0                     # 지금까지 지나온 숫자 개수
    for c in s:
        if c.isdigit():                  # 숫자면
            if seen < digits - 4:        #   마지막 4개에 아직 못 들어왔으면
                out.append('*')          #     가려요
            else:                        #   마지막 4개 안이면
                out.append(c)            #     그대로 보여줘요
            seen += 1                    #   숫자를 하나 지나왔어요
        else:                            # 하이픈이면
            out.append(c)                #   그대로 둬요

    print(''.join(out))          # 글자 리스트를 하나의 문자열로 합쳐 출력

# 숫자가 4개 이하이면 digits - 4가 0 이하라서 seen < digits - 4가 한 번도 참이 안 돼요.
# 그래서 따로 처리하지 않아도 자동으로 원본 그대로 출력돼요.
