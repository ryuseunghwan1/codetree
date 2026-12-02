n = int(input())
arr = list(map(int, input().split()))

# Please write your code here.
arr_f = []
for i in arr:
    arr_f.append(i)

arr_f.sort()

for j in arr_f:
    print(j, end=' ')