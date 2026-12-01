str1=input("Enter a string")
suff=str1[-3:]
if suff == 'ing':
    str1 = str1[:-3] + 'ly'
else:
    str1=str1+'ing'

print(str1)
    