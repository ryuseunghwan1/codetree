N, B = map(int, input().split())
gifts = [tuple(map(int, input().split())) for _ in range(N)]
P = [gift[0] for gift in gifts]
S = [gift[1] for gift in gifts]

# Please write your code here.

cnt = 0

for i in range(N):
    ans = 0
    ans_sub = 0
    
    for j in range(N):
        if i == j:
            gifts[j][0] //= 2

        ans += sum(gifts[j])
        ans_sub += 1
        
        if ans > B:
            cnt = max(cnt, ans_sub)

print(cnt)