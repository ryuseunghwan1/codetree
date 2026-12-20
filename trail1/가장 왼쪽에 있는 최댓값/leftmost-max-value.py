n = int(input())
arr = list(map(int, input().split()))

end = n          # 탐색 범위: arr[0] ~ arr[end-1]
result = []

while True:
    max_idx = 0
    for i in range(1, end):
        if arr[i] > arr[max_idx]:   # >= 가 아니라 > 를 써야 가장 왼쪽이 유지됨
            max_idx = i

    result.append(max_idx + 1)      # 출력은 1번부터 세므로 +1

    if max_idx == 0:                # 첫 번째 원소가 뽑히면 종료
        break
    end = max_idx                   # 다음엔 찾은 위치보다 왼쪽만 탐색

print(*result)