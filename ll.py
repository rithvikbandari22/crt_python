l=[1,0,0,2,0,3,0,4]
l1=[]
for i in l:
    if i!=0:
        l1.append(i)
for i in l:
    if i==0:
        l1.append(i)
print(l1)