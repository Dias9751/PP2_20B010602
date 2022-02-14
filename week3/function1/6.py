def permutation(arr):
    arr.reverse()
    for x in arr:
        print(x, end =" ")

text = list(input().split())
permutation(text)