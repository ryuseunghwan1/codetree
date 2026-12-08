n = int(input())
grid = [list(map(int, input().split())) for _ in range(n)]

def in_range(x, y):
    return 0 <= x < n and 0 <= y < n

dx, dy = [0, 1, 0, -1], [1, 0, -1, 0]    # 쉼표 추가

ans = 0

for i in range(n):
    for j in range(n):
        cnt = 0
        for a, b in zip(dx, dy):
            nx, ny = i + a, j + b         # i, j는 건드리지 않기
            if in_range(nx, ny) and grid[nx][ny] == 1:
                cnt += 1
        if cnt >= 3:
            ans += 1

print(ans)