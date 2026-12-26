n, t = map(int, input().split())            # 상품권 수 N, 목표 금액 T
a = sorted(map(int, input().split()))       # 작은 금액부터 정렬 (break를 쓰기 위해)

count = 0                                   # 찾은 방법의 수


def go(start, cur):                         # start번 이후에서 고르기, 지금 합 cur
    global count                            # 바깥의 count를 바꿔요
    for i in range(start, n):
        v = cur + a[i]                      # a[i]를 더한 합
        if v > t:                           # 목표를 넘으면
            break                           #   뒤의 값은 더 커서 볼 필요 없어요
        if v == t:                          # 정확히 맞으면
            count += 1                      #   하나 찾았어요
        go(i + 1, v)                        # 다음 장은 i 뒤에서


go(0, 0)
print(count)
