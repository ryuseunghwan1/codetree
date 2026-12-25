N, M = map(int, input().split())
arr = [input() for _ in range(N)]

# Please write your code here.

dxs = [-1, -1, -1, 0, 0, 1, 1, 1]
dys = [-1, 0, 1, -1, 1, -1, 0, 1]

word = "LEE"
cnt = 0

for i in range(n):
    for j in range(m):
        for d in range(8):
            ok = True

            for k in range(3):
                x = i + dxs[d] * k
                y = j + dys[d] * k
                if not (0 <= x < n and 0 <= y < m) or arr[x][y] != word[k]:
                    ok = False
                    break
            if ok:
                cnt += 1


print(cnt)
