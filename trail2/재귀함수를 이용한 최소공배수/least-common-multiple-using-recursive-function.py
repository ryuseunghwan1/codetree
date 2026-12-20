n = int(input())
arr = list(map(int, input().split()))

# Please write your code here.
cnt = arr[0] * arr[1]
for i  in range(2, n):
    if (cnt % arr[i] == 0) or (arr[i] % cnt == 0):
        cnt = cnt
    else:
        cnt *= arr[i]

print(cnt)