import sys

def main():
    data = sys.stdin.buffer.read().split()
    n = int(data[0])
    segs = sorted((int(data[1 + 2*i]), int(data[2 + 2*i])) for i in range(n))

    if n < 3:
        print(0)
        return

    INF = float('inf')
    A = [-INF] + [a for a, b in segs] + [INF]   # 시작점 (양 끝 가짜 선분 포함)
    B = [-INF] + [b for a, b in segs] + [INF]   # 끝점

    f = [[0] * 4 for _ in range(n + 2)]
    f[0][0] = 1

    for p in range(1, n + 2):
        for d in range(4):            # 건너뛴(버린) 개수
            q = p - 1 - d             # 직전에 남긴 선분
            if q < 0:
                break
            if B[q] < A[p]:           # 경계에서 닿아도 겹침이므로 '<'
                for r in range(d, 4):
                    f[p][r] += f[q][r - d]

    print(f[n + 1][3])

main()