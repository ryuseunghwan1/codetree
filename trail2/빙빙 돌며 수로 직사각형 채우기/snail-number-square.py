n, m = map(int, input().split())

answer = [[0] * m for _ in range(n) ]

def in_range(x, y):
    return 0 <= x < n and 0 <= y < m

dx = [0, 1, 0, -1]
dy = [1, 0, -1, 0]

x, y = 0, 0
cnt = 0

for i in range(1, n * m + 1):
    answer[x][y] = i

    nx , ny = x + dx[cnt], y + dy[cnt]

    if not in_range(nx, ny) or answer[nx][ny] != 0:
        cnt = (cnt + 1) % 4
        nx , ny = x + dx[cnt]  , y + dy[cnt]

    x, y = nx, ny

for row in answer:
    print(*row)