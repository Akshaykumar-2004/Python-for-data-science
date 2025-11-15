f=open('numbers','r')
li=[]
for i in f:
    li.append(int(i.rstrip('\n'))) # >>> used int beacuse to find sum
print(li)
total =sum(li)
print(total)

#reading file and appending the contents to list and finding the sum of list.
#for striping means removing>>>
# rstrip() >>> for removing a charcator from right side
# lstrip() >>> for removng from left side
