N, K = map(int, input().split())
candy = []
pos = []

for _ in range(N):
    c, p = map(int, input().split())
    candy.append(c)
    pos.append(p)

arr = [0] * (max(pos) + 1)          # ① 위치를 그대로 인덱스로 쓰기

for i, j in zip(pos, candy):
    arr[i] += j                     # ② = 대신 +=

cnt = 0
ans = 2 * K + 1

for k in range(max(pos) + 1):       # ③ 범위를 끝까지
    cnt = max(cnt, sum(arr[k:ans + k]))   # ④ max → sum, ⑤ 괄호 닫기

print(cnt)