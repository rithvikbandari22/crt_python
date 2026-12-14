s=input()
i=0
j=len(s)
r=0
while(i<j):
    if(s[i]!=s[j-1]):
        r=1
        break
    else:
        i=i+1
        j=j-1
if r==0:
    print("palindrome")
else:
    print("not a palindrome")
