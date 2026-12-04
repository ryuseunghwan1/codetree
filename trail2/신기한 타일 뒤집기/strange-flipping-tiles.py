n = int(input())
commands = [tuple(input().split()) for _ in range(n)]
x = []
dir = []
for num, direction in commands:
    x.append(int(num))
    dir.append(direction)

# Please write your code here.

OFFSET = 100000
tiles = [0] * (2 * OFFSET + 1)   # 0: 회색, 1: 흰색, 2: 검은색
pos = OFFSET                     # 가운데에서 출발

for i in range(n):
    if dir[i] == 'R':
        for j in range(x[i]):
            tiles[pos + j] = 2       # 오른쪽 → 검은색
        pos = pos + x[i] - 1         # 마지막으로 칠한 칸에 서기
    else:
        for j in range(x[i]):
            tiles[pos - j] = 1       # 왼쪽 → 흰색
        pos = pos - x[i] + 1

print(tiles.count(1), tiles.count(2))

