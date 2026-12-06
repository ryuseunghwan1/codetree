import sys

def main():
    data = sys.stdin.read().split()
    n, k = int(data[0]), int(data[1])
    a = data[2:2 + n]

    last = {}      # 번호 → 마지막으로 나온 위치
    answer = -1

    for i in range(n):
        x = int(a[i])
        if x in last and i - last[x] <= k:
            answer = max(answer, x)
        last[x] = i

    print(answer)

main()