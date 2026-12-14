t=int(input())
c=0
n=2
while(True):
    f=0
    for i in range(2,int(n**(0.5))+1):
        if n%i==0:
            f=1
            break
    if f==0:
        c=c+1
        if(c==t):
            print(n)
            break
    n=n+1