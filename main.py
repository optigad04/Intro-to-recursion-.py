def print1_10(n):
    if(n>10):
        return
    print(n)

    print1_10(n+1)
print1_10(1)