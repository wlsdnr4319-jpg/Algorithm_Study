n, k = map(int, input().split())   # 직원 수 N, 팀 인원 K
a = sorted(input().split())        # 이름을 사전 순으로 정렬 (결과도 사전 순이 돼요)

out = []                           # 완성된 팀(한 줄)들
path = []                          # 지금까지 고른 이름


def comb(start):                   # start번 이후에서 다음 사람을 골라요
    if len(path) == k:             # K명을 다 골랐으면
        out.append(' '.join(path))   # 이름을 공백으로 이어 저장
        return
    for i in range(start, n):      # start부터 뒤에서만 고르면 중복이 없어요
        path.append(a[i])          # 선택
        comb(i + 1)                # 다음 사람은 i 뒤에서
        path.pop()                 # 되돌리기


comb(0)                            # 0번부터 시작
print('\n'.join(out))              # 한 번에 출력
