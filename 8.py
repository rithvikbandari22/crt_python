p=5
n=4
for i in range(1,n*2):
    for j in range(1,6):
        if(j<p):
            print(" ",end='')
        elif(j>=p):
            print("*",end='')
    if(i<n):
        p=p-1
    else:
        p=p+1
    print('')