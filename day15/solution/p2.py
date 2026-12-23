import sys                         # 빠른 입력 도구를 불러와요
input = sys.stdin.readline         # 앞으로 input()은 빠른 입력이에요

s = input().strip()                # 압축 문자열 (줄바꿈 제거)
n = len(s)                         # 문자열 길이
MOD = 1_000_000_007                # 나머지를 구할 수


def length(i):                     # i부터 ')'나 끝까지의 (풀린 길이, 멈춘 위치)
    total = 0                      # 이번 층의 길이
    while i < n and s[i] != ')':   # 닫는 괄호나 끝이 나올 때까지
        if s[i].isdigit():         # 숫자면 "숫자(...)" 덩어리예요
            num = 0
            while s[i].isdigit():  # 여러 자리 숫자를 모아요
                num = num * 10 + int(s[i])
                i += 1             # 이제 s[i]는 '('
            inner, i = length(i + 1)   # '(' 다음부터 재귀. i는 ')' 위치
            total = (total + num * inner) % MOD   # 안쪽 길이를 num번 반복
        else:                      # 소문자 하나
            total += 1
        i += 1                     # 다음 글자로 (숫자 덩어리라면 ')'를 건너뜀)
    return total % MOD, i          # 길이와 멈춘 위치


print(length(0)[0])                # 처음부터 읽은 길이만 출력
