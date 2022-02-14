def solve(numheads, numlegs):
    y = (numlegs - 2*numheads)/2
    x = numheads - y
    return "Sum of chickens is {:0.0f}, sum of rabbits is {:0.0f}".format(x, y)


head, leg = map(int, input().split())
print(solve (head, leg))