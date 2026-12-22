n , m = map(int, input().split())

pos_a = [0]
for _ in range(n):
    v, t = map(int, input().split())
    for _ in range(t):
        pos_a.append(pos_a[-1] + v)

pos_b = [0]
for _ in range(m):
    v1, t1 = map(int,input().split())
    for _ in range(t1):
        pos_b.append(pos_b[-1] + v1)

count = 0
prev = None

for i in range(1, len(pos_a)):
    if pos_a[i] > pos_b[i]:
        curl = 'A'
    elif pos_a[i] < pos_b[i]:
        curl = 'B'
    else:
        curl = 'AB'

    if prev != curl:
        count += 1
        prev = curl

print(count)