n = int(input())
people = []
for _ in range(n):
    p ,c = input().split()
    people.append((int(p), c))

people.sort()

ans = 0
for i in range(n):
    g = h = 0

    for j in range(i, n):
        if people[j][1] == 'G':
            g += 1
        else:
            h += 1

        if g == 0 or h == 0 or g == h:
            ans = max(ans, people[j][0] - people[i][0])

print(ans)