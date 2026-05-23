leds = {0: 6, 1: 2, 2: 5, 3: 5, 4: 4, 5: 5, 6: 6, 7: 3, 8: 7, 9: 6}
N = int(input())
arr = []
som = 0
for i in range(N):
    L = input()
    arr = [int(i) for i in L]
    for i in range(len(arr)):
        som += (leds[arr[i]])
    print(f"{som} leds")
    som = 0
