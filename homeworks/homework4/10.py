items = [1, 1, 2, 2, 2, 3, 1, 1, 4, 4, 4, 4]
k=0
for i in range(0,len(items)):
    if items[i-k]==items[i-k-1]:
        items.pop(i-k)
        k+=1

print(items)