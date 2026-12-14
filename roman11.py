r={ 'M':1000, 'D':500, 'CD':400, 'C':100, 'XC':90, 'L':50, 'XL':40, 'X':10, 'IX':9, 'V':5, 'IV':4, 'I':1 }
s=input()
n=0
for i in range(len(s)-1):
    if r[s[i]]>=r[s[i+1]]:
        n+=r[s[i]]
    else:
        n-=r[s[i]]
n+=r[s[len(s)-1]]
print(n)
