class gnrt:
    def __iter__(self):
        self.x = 0
        return self
    
    def __next__(self):
        self.x +=2
        return self.x

mc = gnrt()
it = iter(mc)
n = int(input())
for i in range(int(n/2)):
    if i == int(n/2)-1:
        print(next(it))
    else:
        print(next(it), end = ", ")