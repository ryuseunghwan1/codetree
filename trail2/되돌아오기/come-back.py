n = int(input())

dx = {
    'N': 0,
    'E': 1,
    'S': 0,
    'W': -1
}

dy = {
    'N': 1,
    'E': 0,
    'S': -1,
    'W': 0
}

x,y = 0,0
time = 0
answer = -1


for _ in range(n):
    d, dist = input().split()
    dist = int(dist)

    for _ in range(dist):
        x += dx[d]
        y += dy[d]
        time += 1

        if x == 0 and y == 0:
            answer = time
    if answer != -1:
        break

print(answer)
    
    