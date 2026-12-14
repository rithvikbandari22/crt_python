r={1000: 'M', 900: 'CM', 500: 'D', 400: 'CD', 100: 'C', 90: 'XC', 50: 'L', 40: 'XL', 10: 'X', 9: 'IX', 5: 'V', 4: 'IV', 1: 'I'}
n=int(input())
s=''
for i in r.keys():
    if  n>0:
        q=n//i
        x=q*r[i]
        s+=x
        n=n%i

print(s)