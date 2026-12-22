n = int(input())
grid = [[0] * n for _ in range(n)]

# Please write your code here.
dxs = [0, -1, 0, 1]
dys = [1, 0, -1, 0]

x = y = n // 2
num = 1
grid[x][y] = num

d= 0
length = 1

while num < n * n:
    for _ in range(2):
        for _ in range(length):
            x += dxs[d]
            y += dys[d]
            if not (0 <= x < n and 0 <= y < n):
                break
            num += 1
            grid[x][y] = num
        d = (d + 1) % 4
    length += 1

for row in grid:
    print(*row)
    
        