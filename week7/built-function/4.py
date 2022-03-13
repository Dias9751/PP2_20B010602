from time import sleep
import math
inp = open("input.txt", "r")
out = open("output.txt", "w")
s = list(map(int, inp.read().split()))

def delay(ms : int, arg: int):
  sleep(ms / 1000)
  return math.sqrt(arg)
x = delay(s[1], s[0])
out.write(f"Square root of {s[0]} after {s[1]} miliseconds is ")
out.write(str(x))

