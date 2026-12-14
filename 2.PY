for k in range(1,5):
    for i in range(5,0,-1):
        if(i>k):
            print("$",end="")
        else:
            print("@",end='')
    print('')