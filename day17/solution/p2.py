import sys                         # 빠른 입력 도구를 불러와요
input = sys.stdin.readline         # 앞으로 input()은 빠른 입력이에요

n = int(input())                   # 직원 수(=업무 수)
c = [list(map(int, input().split())) for _ in range(n)]   # 비용 표

best = [None, None]                # [최소 비용, 그때의 배정]
used = [False] * n                 # 이미 맡겨진 업무 표시
path = []                          # 직원 순서대로 맡은 업무 번호


def go(i, cost):                   # i번 직원의 업무를 정해요 (지금까지 비용 cost)
    if i == n:                     # 모두 정했으면
        if best[0] is None or cost < best[0]:   # 처음이거나 더 싸면
            best[0] = cost         #   비용 저장
            best[1] = path[:]      #   배정은 복사해서 저장
        return
    for j in range(n):             # 업무를 번호가 작은 것부터
        if used[j] or c[i][j] == -1:   # 이미 맡겼거나 맡을 수 없으면
            continue               #   건너뛰어요
        used[j] = True             # 선택
        path.append(j + 1)         # 업무 번호는 1부터
        go(i + 1, cost + c[i][j])  # 다음 직원
        path.pop()                 # 되돌리기
        used[j] = False


go(0, 0)
if best[0] is None:                # 완성된 배정이 하나도 없으면
    print(-1)
else:
    print(best[0])                 # 최소 비용
    print(*best[1])                # 배정 (공백으로 구분)
