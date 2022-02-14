def histogram(a):
    for i in range(len(a)):
        for j in range(a[i]):
            print('*', end ="")
        print()

array = list(map(int, input().split()))
histogram(array)