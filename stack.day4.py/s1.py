l=[6,7,11,8,9,10,17,5]
# t=l[0]
# for i in range(len(l)-1):
#     l[i]=l[i+1]
# l[len(l)-1]=t
# print(l)
t=l[-1]
for i in range(len(l)-1,0,-1):
    l[i]=l[i-1]
l[0]=t
print(l)