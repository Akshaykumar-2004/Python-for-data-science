#filter using lambda and then using map to find the square of that filtered list

lst=[1,2,3,4,5,6,7]
#filter fn
f=list(filter(lambda num:num%2==0,lst))
print(f)
#map fn
rslt=list(map(lambda no:no**2,f))
print(rslt)