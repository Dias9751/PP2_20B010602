n = int(input())
b = [ ['.']*n for i in range(n) ]
indexi = indexj = 0
for i in range(n):
    for j in range(n):
        if i >= j and n%2==0:
            b[i][j] = '#'
        elif n%2!=0 and i + j >= n-1:
            b[i][j] ="#"
        
            
for i in range(n):
    for j in range(n):
        print (b[i][j], end = "")
    print()