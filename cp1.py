n=int(input())
n1=n
d=0

while(n>0):
    d=d+1
    n=n//10

n=n1

def prime(n):
    if n<2:
        return 0
    for i in range(2,int(n**0.5)+1):
        if n%i==0:
            return 0
    return 1

p=0

for i in range(1,d+1):
    t1=n%10
    t2=n//10
    t3=t1*(10**(d-1))+t2

    b=prime(n)

    if(b==1):
        p=p+1

    n=t3

if(p==d):
    print("Circular Prime")
else:
    print("Not Circular Prime")