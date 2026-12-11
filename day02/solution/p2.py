import sys
input = sys.stdin.readline

s = input().strip()              # 상태 로그 문자열. strip()으로 줄바꿈 제거
n = len(s)                       # 원본 길이

parts = []                       # 압축 조각들을 모을 리스트 (예: "A4", "B3", "D")
i = 0                            # 지금 묶음의 시작 위치
while i < n:                     # 문자열 끝까지
    j = i                        # 묶음의 끝을 찾을 위치를 시작에서 출발
    while j < n and s[j] == s[i]:    # 범위 안이고 같은 글자인 동안 (j < n을 먼저 검사!)
        j += 1                       #   j를 앞으로
    length = j - i                   # 묶음 길이

    if length == 1:              # 한 번만 나왔으면
        parts.append(s[i])       #   글자만
    else:                        # 여러 번이면
        parts.append(s[i] + str(length))   # 글자 + 횟수 (숫자는 str()로 바꿔야 이어 붙일 수 있어요)

    i = j                        # 다음 묶음의 시작으로 건너뛰기

compressed = ''.join(parts)      # 조각들을 한 문자열로

if len(compressed) < n:          # 압축이 원본보다 "짧을 때만"
    print(compressed)            #   압축 결과 출력
else:                            # 같거나 길면
    print(s)                     #   원본 출력
