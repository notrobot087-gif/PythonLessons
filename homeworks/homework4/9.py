nums = [45, 12, 89, 34, 89, 67, 23]
a=sorted(nums)
l=list(dict.fromkeys(a))
print(l[-2])