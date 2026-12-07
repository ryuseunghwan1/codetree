k, n = map(int, input().split())
games = [list(map(int, input().split())) for _ in range(k)]

ans = 0
for a in range(1, n + 1):
    for b in range(1, n + 1):
        if a == b:                       # 자기 자신은 제외
            continue

        always = True
        for game in games:
            if game.index(a) > game.index(b):   # 한 번이라도 a가 뒤에 있으면
                always = False
                break                           # 더 볼 필요 없이 탈락

        if always:
            ans += 1

print(ans)