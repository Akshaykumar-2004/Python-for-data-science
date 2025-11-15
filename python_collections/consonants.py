str='luminartechnolab'
lst=['a','e','i','o','u']
ls=[]
for i in str:
     if i not in lst:
         ls.append(i)
print(ls)
print(len(ls))