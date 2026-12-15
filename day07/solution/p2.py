import sys
input = sys.stdin.readline

s = input().strip()              # 진열 상품 문자열 (strip으로 줄바꿈 제거!)
k = int(input())                 # 허용되는 최대 종류 수 K

cnt = {}         # 창문 안: 상품 종류 -> 개수
l = 0            # 창문의 왼쪽 끝
best = 0         # 조건을 만족한 가장 긴 창문 길이

for r in range(len(s)):          # 오른쪽 끝을 한 칸씩 늘려요
    c = s[r]
    cnt[c] = cnt.get(c, 0) + 1   # 들어온 상품 +1

    while len(cnt) > k:          # 종류가 K개를 넘으면 (조건 위반)
        out = s[l]               #   왼쪽 끝 상품을
        cnt[out] -= 1            #   창문에서 빼고
        if cnt[out] == 0:        #   그 종류가 하나도 안 남았으면
            del cnt[out]         #     종류 목록에서 지워요
        l += 1                   #   왼쪽 끝을 한 칸 앞으로

    # 여기서 창문 s[l..r]은 종류가 K개 이하예요
    if r - l + 1 > best:         # 지금 창문 길이가 기록보다 길면
        best = r - l + 1         #   기록 갱신

print(best)
