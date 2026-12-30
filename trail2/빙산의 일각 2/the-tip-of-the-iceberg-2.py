n = int(input())
h = [int(input()) for _ in range(n)]

cnt = 0

for i in range(max(h) + 1):               # 해수면 높이 s = i
    ans = 0
    for j in range(n):
        if h[j] > i:                      # j번 빙산이 물 위에 있고
            if j == 0 or h[j - 1] <= i:   # 바로 앞 빙산은 잠겨 있으면
                ans += 1                  # 새 덩어리 시작
    cnt = max(cnt, ans)

print(cnt)