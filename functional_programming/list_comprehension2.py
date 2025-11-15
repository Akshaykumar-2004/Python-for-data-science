# 3.range of elements added to a list based on more than one condition
#lst=[print1 if condition else print2 range]>>> print1 only works if condtion is true otherwise the else part"s print2 will work
#this is normally a if else

#lst=[print1 if condition else print2 if condition2 else print3 range]
#>>> this is normally a if elif else...list comprehension doesnt have if elif else so the syntax is like that
#examples
#1 to 10 range even aanenkil square print akka odd ahnenkil cube print akka
lst=[i**2 if(1%2==0) else i**3  for i in range(1,11)]
print(lst)


