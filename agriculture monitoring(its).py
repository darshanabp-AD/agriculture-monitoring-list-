list=[30,24,33,57,88,45,32,12,22,45,67,14]
l1=[]
l2=[]
for i in list:
    if i<30:
        l1.append(i)
    else:
        l2.append(i)
print("list 1:",l1)
print("length of list 1:",len(l1))
print("list 2:",l2)
print("length of list 2:",len(l2))
