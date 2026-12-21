grades = [5, 4, 3, 5, 2, 5, 4, 3, 5]
g5=0
i4=0
l=[]
for grade in grades:
    if grade == 5:
        g5+=1
    elif grade == 4:
        a=grades.index(grade)
        l.append(a)
print(g5)
print(l[0])