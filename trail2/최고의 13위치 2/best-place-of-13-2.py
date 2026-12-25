n = int(input())
arr = [list(map(int, input().split())) for _ in range(n)]

# Please write your code here.

ans = 0

def coins(r, c):
    return arr[r][c] + arr[r][c+1] + arr[r][c+2]

for r1 in range(n):
    for c1 in range(n-2):
        for r2 in range(n):
            for c2 in range(n-2):
                if r1 == r2 and abs(c1 - c2) < 3:
                    continue

                ans = max(ans, coins(r1, c1) + coins(r2, c2))

print(ans)