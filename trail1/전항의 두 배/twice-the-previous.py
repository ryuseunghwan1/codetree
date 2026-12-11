a, b = map(int, input().split())
arr = []

arr.append(a)
arr.append(b)
for i in range(2, 10):
    arr.append( 2* arr[i-2] + arr[i-1])

for elem in arr:
    print(elem, end=' ')