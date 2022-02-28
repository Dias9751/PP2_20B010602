class gnrt:
    def __init__(self, x):      
        self.x = x

    def __iter__(self):
        return self
    
    def __next__(self):
        self.x -=1
        return self.x

a = int(input())
mc = gnrt(a)
it = iter(mc)
for i in range(a):
    if i == a-1:
        print(next(it))
    else:
        print(next(it), end = ", ")