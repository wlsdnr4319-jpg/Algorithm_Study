n, cap = map(int, input().split())          # 작업 수 N, 서버 메모리 C
w = sorted(map(int, input().split()), reverse=True)   # 큰 작업부터


def fit(k):                                 # 서버 k대에 모두 담을 수 있나?
    bins = [0] * k                          # 서버마다 담긴 양

    def place(i):                           # i번 작업을 어느 서버에 넣을까
        if i == n:                          # 모두 담았으면 성공
            return True
        x = w[i]
        tried = set()                       # 이번 작업을 넣어 본 "담긴 양"
        for j in range(k):
            if bins[j] + x <= cap and bins[j] not in tried:   # 들어가고, 처음 보는 상황
                tried.add(bins[j])
                bins[j] += x                # 넣기
                if place(i + 1):            # 나머지도 성공하면
                    return True
                bins[j] -= x                # 되돌리기
        return False                        # 어디에도 못 넣음

    return place(0)


k = (sum(w) + cap - 1) // cap               # 최소한 필요한 대수 (하한)
while not fit(k):                           # 안 되면 한 대씩 늘려요
    k += 1
print(k)
