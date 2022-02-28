from datetime import *
inp = input()
inp = datetime.strptime(inp[:19], "%Y-%m-%d %H:%M:%S")
print (inp)