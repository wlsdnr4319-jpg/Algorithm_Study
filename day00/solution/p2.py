import sys
input = sys.stdin.readline

n = int(input())                        # 첫 줄: 개수 N (여기서는 안 써도 되지만 읽어야 다음 줄로 넘어가요)
arr = list(map(int, input().split()))   # 둘째 줄: 숫자들을 리스트로

total = 0                # 짝수의 합을 담을 변수. 0에서 시작
for x in arr:            # 리스트의 숫자를 하나씩 x에 넣으며 반복
    if x % 2 == 0:       # 2로 나눈 나머지가 0이면 짝수
        total += x       # total = total + x
print(total)
