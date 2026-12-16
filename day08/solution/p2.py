import sys
input = sys.stdin.readline

n = int(input())                 # 토큰 수 N
tokens = input().split()         # 토큰 리스트 (문자열)

st = []                          # 숫자를 쌓는 스택
ok = True                        # 식이 올바른지 기억하는 플래그

for t in tokens:
    if t in ('+', '-', '*'):     # 연산자면
        if len(st) < 2:          #   계산할 숫자가 2개 미만이면
            ok = False           #     잘못된 식
            break                #     더 볼 필요 없이 반복 종료
        b = st.pop()             #   먼저 꺼낸 것 = 오른쪽 숫자
        a = st.pop()             #   나중에 꺼낸 것 = 왼쪽 숫자
        if t == '+':
            st.append(a + b)
        elif t == '-':
            st.append(a - b)     #   순서 주의: a - b (b - a 아님)
        else:
            st.append(a * b)
    else:                        # 숫자면
        st.append(int(t))        #   정수로 바꿔 쌓아요

if ok and len(st) == 1:          # 올바르게 계산됐고 숫자가 정확히 하나 남았으면
    print(st[0])                 #   그게 결과
else:                            # 중간에 실패했거나, 숫자가 0개 또는 2개 이상 남았으면
    print('ERROR')
