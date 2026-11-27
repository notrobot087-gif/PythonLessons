def simple(n,d=2):
    if d*d>n:
        return True
    if n%d==0:
        return False
    return(simple(n,d+1))

a=int(input())
print(simple(a))

