N, T = map(int, input().split())
str = input()
board = [list(map(int, input().split())) for _ in range(N)]

# Please write your code here.

dxs = [-1, 0, 1, 0]
dys = [0, 1, 0 , -1]

x = y = N // 2
d= 0
total = board[x][y]

for c in str:
    if c == 'L':
        d = (d + 3) % 4
    elif c == 'R':
        d = (d + 1) % 4
    else:
        nx, ny = x + dxs[d], y + dys[d]
        if 0 <= nx < n and 0 <= ny < n:
            x,y = nx, ny
            total += grid[x][y]

print(total)