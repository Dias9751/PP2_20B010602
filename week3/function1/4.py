def filter_prime(a):
    cnt =0
    for i in range(len(a)):
        for j in range(2, a[i]): 
            if a[i]%j == 0: 
                cnt += 1

        if cnt == 0 and a[i] != 1:
            print(a[i], end =" ")
        else:
            cnt = 0

x = list(map(int, input().split()))
filter_prime(x)