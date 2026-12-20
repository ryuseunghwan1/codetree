n = int(input())
arr = list(map(int, input().split()))

# Please write your code here.
cnt = 1
for i  in range(n-1):
    cnt *= arr[i]

if cnt % arr[-1] != 0:
    cnt *= arr[-1]

print(cnt)