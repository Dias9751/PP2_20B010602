from datetime import *
inp1 = input()
inp2 = input()
inp1 = datetime.strptime(inp1[:19], "%Y-%m-%d %H:%M:%S")
inp2 = datetime.strptime(inp2[:19], "%Y-%m-%d %H:%M:%S")
print((inp2-inp1).total_seconds())