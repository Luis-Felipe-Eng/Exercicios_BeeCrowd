while True:
    D, N = input().split()
    D = int(D)
    if D == 0:
        if N == '0':
            break
    arr = [int(i) for i in str(N)]
    new_arr = []
    for i in range(len(arr)):
        if D != arr[i]:
            new_arr.append(arr[i])
    if sum(new_arr) == 0:
        print("0")
    else:
        out = "".join(map(str, new_arr))
        print(out.lstrip("0"))
