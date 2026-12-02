import sys
sys.setrecursionlimit(10000)


def func_acer(m,n):
    if m==0:
        return n+1
    if n==0:
        return func_acer(m-1,1)
    if m != 0 and n!=0:
        return func_acer(m-1,func_acer(m,n-1))

a=int(input())
b=int(input())
print(func_acer(a,b))