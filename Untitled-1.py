def bin(x):
    res=""
    while x!=0:
        res=str(x%2)+res
        x=x//2
    return(res)
for i in range(64):
    print(i,bin(i))

