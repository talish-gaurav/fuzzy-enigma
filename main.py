def print1210(n):
    if(n>10):
        return
    print(n)

    print1210(n+1)

print1210(1)