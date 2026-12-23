n, t = map(int, input().split())
cmds = input()
grid = [list(map(int, input().split())) for _ in range(n)]

# 방향: 북, 동, 남, 서 (시계 방향 순서)
dxs = [-1, 0, 1, 0]
dys = [0, 1, 0, -1]

x = y = n // 2          # 가운데에서 시작
d = 0                   # 0 = 북쪽
total = grid[x][y]      # 시작 위치 숫자도 더함

for c in cmds:
    if c == 'L':
        d = (d + 3) % 4         # 왼쪽 90도 = 반시계로 한 칸
    elif c == 'R':
        d = (d + 1) % 4         # 오른쪽 90도 = 시계로 한 칸
    else:                       # 'F'
        nx, ny = x + dxs[d], y + dys[d]
        if 0 <= nx < n and 0 <= ny < n:   # 격자 안일 때만 이동
            x, y = nx, ny
            total += grid[x][y]

print(total)