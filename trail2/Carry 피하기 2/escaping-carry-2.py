n = int(input())
arr = [int(input()) for _ in range(n)]

def no_carry(a, b, c):
    # 일의 자리부터 한 자리씩 떼어내며 검사
    while a > 0 or b > 0 or c > 0:
        if a % 10 + b % 10 + c % 10 >= 10:   # 이 자리에서 carry 발생
            return False
        a //= 10                              # 다음 자리로 이동
        b //= 10
        c //= 10
    return True

ans = -1
for i in range(n):
    for j in range(i + 1, n):
        for k in range(j + 1, n):
            if no_carry(arr[i], arr[j], arr[k]):
                ans = max(ans, arr[i] + arr[j] + arr[k])

print(ans)