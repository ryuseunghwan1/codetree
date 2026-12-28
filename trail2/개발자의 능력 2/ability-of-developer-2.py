ability = list(map(int, input().split()))

# Please write your code here.

ability.sort()
n = len(ability)
sums = []

for i in range(n // 2):
    sums.append(ability[i] + ability[n - 1 - i])


print(max(sums) - min(sums))