N, B = map(int, input().split())
gifts = [tuple(map(int, input().split())) for _ in range(N)]
P = [gift[0] for gift in gifts]
S = [gift[1] for gift in gifts]

# Please write your code here.

cnt = 0

for i in range(N):                      # i번 학생에게 쿠폰 사용
    costs = []
    for j in range(N):
        if i == j:
            costs.append(P[j] // 2 + S[j])   # 쿠폰 적용
        else:
            costs.append(P[j] + S[j])
    costs.sort()                        # 싼 선물부터

    ans = 0
    ans_sub = 0
    for c in costs:
        if ans + c > B:                 # 예산을 넘으면 멈춤
            break
        ans += c
        ans_sub += 1

    cnt = max(cnt, ans_sub)

print(cnt)
