arr = list(map(int, input().split()))

# Please write your code here.

total = sum(arr)

ans = float('inf')

for i in range(5):
    for j in range(i+1 , 5):
        for k in range(5):
            for l in range(k+1, 5):
                if k in (i, j) or l in (i, j):
                    continue

                t1 = arr[i] + arr[j]
                t2 = arr[k] + arr[l]
                t3 = total - t1 - t2

                if t1 == t2 or t2 == t3 or t1 == t3:
                    continue

                ans = min(ans, max(t1,t2,t3)- min(t1, t2, t3))

print(ans if ans != float('inf') else -1)
