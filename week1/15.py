cnt = int(input())
while cnt>0:
    x = input()
    if x[len(x)-10:len(x)] == '@gmail.com':
        print(x[0:len(x)-10])
    cnt -=1
