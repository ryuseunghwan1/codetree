a = list(map(int, input().split()))

# Please write your code here.

a, b, c = sorted(map(int, input().split()))

gap1 = b - a
gap2 = c - b

print(max(gap1, gap2) - 1)