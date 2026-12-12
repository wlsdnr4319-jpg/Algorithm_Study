import sys                       # 빠른 입력 도구를 불러와요
input = sys.stdin.readline       # 앞으로 input()은 빠른 입력이에요

n, m = map(int, input().split())          # A 지점 거래 수 N, B 지점 거래 수 M
a = list(map(int, input().split()))       # A 지점 시각 (오름차순)
b = list(map(int, input().split()))       # B 지점 시각 (오름차순)

i = 0            # a에서 아직 안 꺼낸 것 중 맨 앞 위치
j = 0            # b에서 아직 안 꺼낸 것 중 맨 앞 위치
out = []         # 합친 결과

while i < n and j < m:           # 두 리스트 모두 남아 있는 동안
    if a[i] <= b[j]:             # a의 맨 앞이 더 작거나 같으면
        out.append(a[i])         #   a의 값을 넣고
        i += 1                   #   a 포인터만 한 칸 앞으로
    else:                        # b의 맨 앞이 더 작으면
        out.append(b[j])         #   b의 값을 넣고
        j += 1                   #   b 포인터만 한 칸 앞으로

out.extend(a[i:])                # a에 남은 것을 통째로 뒤에 (다 꺼냈으면 빈 리스트라 아무 일 없음)
out.extend(b[j:])                # b에 남은 것도 통째로 뒤에

print(' '.join(map(str, out)))   # 숫자들을 문자열로 바꿔 공백으로 이어 한 번에 출력
