n = int(input())
arr = [int(input()) for _ in range(n)]

# Please write your code here.

def no_carry(a, b, c):
    while a > 0 or b > 0 or c > 0:
        if a % 10 + b % 10 + c % 10 >= 10:
            return False
        a//= 10
        b//=10
        c//=10
        return True

ans = -1
for i in range(n):
    for j in range(i + 1, n):
        for k in range(j + 1, n):
            if no_carry(arr[i], arr[j], arr[k]):
                ans = max(ans, arr[i] + arr[j] + arr[k])

print(ans)