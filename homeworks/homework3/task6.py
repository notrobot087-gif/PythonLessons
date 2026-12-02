def f(curr,target):
    if curr > target or curr==15:
        return 0
    elif curr==target:
        return 1
    else:
        return f(curr+1,target)+f(curr*2,target)
print(f(2,20))