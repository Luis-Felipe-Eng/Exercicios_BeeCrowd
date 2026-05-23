N = int(input())
for _ in range(N):
    a, b = input().split()
    m = min(len(a), len(b))
    r = ""
    for i in range(m):
        r += a[i] + b[i]
    r += a[m:] + b[m:]
    print(r)
