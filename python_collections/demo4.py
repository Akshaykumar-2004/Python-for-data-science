lst=[]
evn=[]
odd=[]
for i in range(1,101):
     lst.append(i)
print(lst)
for x in lst:
    if(x%2==0):
        evn.append(x)
print(evn)
for y in lst:
    if(y%2!=0):
        odd.append(y)
print(odd)
