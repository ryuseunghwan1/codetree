N, K = map(int, input().split())
candy = []
pos = []

for _ in range(N):
    c, p = map(int, input().split())
    candy.append(c)
    pos.append(p)

# Please write your code here.


arr = [0] * max(pos)

for i, j in zip(pos,candy):
    arr[i-1] = j

cnt = 0 
ans = 2*K + 1

for k in range(max(pos) - ans):
    cnt = max(cnt , max(arr[k:ans+k])

print(cnt)
