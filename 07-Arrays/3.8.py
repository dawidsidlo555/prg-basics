def star(n):
    arr = [2, 6, 4, 9, 7]
    for i in arr:
        if n < i:
            i += "*"
            n+=1
    print(arr)