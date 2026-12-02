def simple_of_num(n,d=2):
    if d*d>n:
        if n>1:
            print(n)

    if n%d==0:
        print(d," ")
        simple_of_num(n//d,d)
    else:
        return simple_of_num(n,d+1)

a=int(input())
print(simple_of_num(a))
