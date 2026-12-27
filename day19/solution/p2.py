import sys                         # 빠른 입력 도구를 불러와요
input = sys.stdin.readline         # 앞으로 input()은 빠른 입력이에요

n, k = map(int, input().split())   # 직원 수 N, 필요한 기술 수 K

cover = [0]                        # cover[m] = 부분집합 m이 덮는 기술 (처음: 공집합)
cnt = [0]                          # cnt[m] = 부분집합 m의 인원수

for _ in range(n):
    v = list(map(int, input().split()))   # [개수, 기술들...]
    s = 0
    for x in v[1:]:                # 첫 칸은 개수라서 건너뛰어요
        s |= 1 << (x - 1)          # x번 기술 켜기
    cover += [c | s for c in cover]   # 기존 부분집합에 이 직원을 추가한 것들
    cnt += [c + 1 for c in cnt]       # 인원은 1명 늘어요

full = (1 << k) - 1                # 기술 K개가 모두 켜진 값
best = -1
for c, m in zip(cover, cnt):       # 두 리스트를 나란히 보기
    if c == full and (best == -1 or m < best):   # 전부 덮고 인원이 더 적으면
        best = m
print(best)
