N = int(input())

command = []
num = []

for _ in range(N):
    line = input().split()
    command.append(line[0])
    if line[0] == "push_back" or line[0] == "get":
        num.append(int(line[1]))
    else:
        num.append(0)

# Please write your code here.
arr = []   # 동적 배열

for i in range(N):
    if command[i] == "push_back":
        arr.append(num[i])        # 맨 뒤에 넣기

    elif command[i] == "pop_back":
        arr.pop()                 # 맨 뒤 삭제

    elif command[i] == "size":
        print(len(arr))           # 개수 출력

    elif command[i] == "get":
        print(arr[num[i] - 1])    # k번째 출력 (1번부터 세니까 -1)