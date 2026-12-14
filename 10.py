p=4
q=4
for i in range(0,9):
    for j in range(0,9):
        if(j<=p):
            print("*",end='')
        elif(i>p and i<q):
            print("@",end='')
        elif(i>=q):
            print('*',end='')
    if(i<p):
        p=p-1
        q=q+1
    else:
        q=q-1
        p=p+1
    print('')