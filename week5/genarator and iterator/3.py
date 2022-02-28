class gnrt:
    def __iter__(self):
        self.x = 2
        return self
    
    def __next__(self):
        if (self.x+1)%3==0 or (self.x+1)%4==0:
            self.x +=1
        elif (self.x+2)%3==0 or (self.x+2)%4==0:
            self.x +=2
        else:
            self.x +=3
        return self.x

mc = gnrt()
it = iter(mc)
n = int(input())
for i in range(int(n/2)):
    if i == int(n/2)-1:
        print(next(it))
    else:
        print(next(it), end = ", ")