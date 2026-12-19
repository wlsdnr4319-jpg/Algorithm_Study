import sys                         # 빠른 입력 도구를 불러와요
input = sys.stdin.readline         # 앞으로 input()은 빠른 입력이에요

n = int(input())                   # 작업 수 N
jobs = []                          # (처리 시간, 중요도, 작업 번호)
for i in range(1, n + 1):          # 작업 번호는 1번부터
    t, w = map(int, input().split())
    jobs.append((t, w, i))

# t/w가 작은 작업부터, 같으면 번호가 작은 작업부터
jobs.sort(key=lambda j: (j[0] / j[1], j[2]))

now = 0                            # 지금 시각 (지금까지 처리한 시간의 합)
total = 0                          # 총 대기 비용
for t, w, i in jobs:               # 정렬된 순서대로 실행
    now += t                       # 이 작업이 끝나는 시각
    total += w * now               # 중요도 x 끝나는 시각을 비용에 더해요

print(total)                       # 첫째 줄: 최소 총 비용
print(' '.join(str(j[2]) for j in jobs))   # 둘째 줄: 실행 순서(작업 번호)
