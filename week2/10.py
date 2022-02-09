n = int(input())
b = [ [0]*n for i in range(n) ]
indexi = indexj = 0
for i in range(n):
    for j in range(n):
        if i==0:
            b[i][j] = indexi
            indexi += 1
        
        if j==0:
            b[i][j] = indexj
            indexj += 1

        if i == j:
            b[i][j] = i*j
            
for i in range(n):
    for j in range(n):
        print (b[i][j], end = " ")
    print()