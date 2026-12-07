n = int(input())
moves = [tuple(input().split()) for _ in range(n)]
dir = [move[0] for move in moves]
dist = [int(move[1]) for move in moves]

# Please write your code here.
x, y = 0, 0
dx , dy = [1, -1, 0, 0], [0, 0, -1, 1]

for i, j in moves:
    if i == 'E':
        x += dx[0] * int(j)
    elif i == 'W':
        x += dx[1] * int(j)
    elif i == 'S':
        y += dy[2] * int(j)
    elif i == 'N':
        y += dy[3] * int(j)

print(x, y)