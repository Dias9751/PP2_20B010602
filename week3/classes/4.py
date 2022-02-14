from math import sqrt
class Point:
    def __init__(self, first, second):
        self.first = first
        self.second = second

    def show(self):
        return self.first, self.second
    
    def move(self, third, fourth):
        self.first = third
        self.second = fourth

    def dist(self):
        ans = sqrt(self.first**2 + self.second**2)
        print(ans)

x, y = int(input()), int(input())
p = Point(x, y)
print(p.show())
p.move(4, 3)
p.dist()
