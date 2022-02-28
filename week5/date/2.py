from datetime import *
y, m, d = map(int, input().split('-'))
tdt = date.today()
itm = date(y, m, d)
if itm > tdt:
    print("Tomorrow")
elif itm < tdt:
    print("Yesterday")
else:
    print("Today")
