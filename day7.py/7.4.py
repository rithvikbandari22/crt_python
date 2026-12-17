l=[3,5,1,2,0,0,1,3,4,0]
r=[]
for i in range(len(l)-2):
    s=0
    s=l[i]+l[i+1]+l[i+2]
    r.append(s)
print(r)