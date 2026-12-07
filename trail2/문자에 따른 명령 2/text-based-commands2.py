command = input()
cnt = 3

x, y = 0, 0

dx = [1, 0, -1, 0]
dy = [0, -1, 0, 1]

for i in command:
    if i == 'L':
        cnt = (cnt -1 + 4) % 4
    elif i == 'R':
        cnt = (cnt +1) % 4
    elif i == 'F':
        x += dx[cnt]
        y += dy[cnt]

print(x, y)

