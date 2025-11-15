#ANOTHER SEARCHING ALGORITHM

#to overcome the drawback of linear search(time complexity issue)
#lst=[1,5,8,9,2,4,3,7,6,10,11]

#BINARY SEARCH
#step 1
#sort the given list to asc order
#[1,2,3,4,5,6,7,8,9,10,11]

#step 2
# create varieble low=0 and upper=len(lst)-1

#step 3
# find mid value using the low and upper values of list
#create a loop inside that
# mid=(low+upper)//2
# means (0+10)//2=5 >>> 5th position of lst

#step 4
# condition : if saerch item > lst[mid]:
#               low=mid+1
# condition : elif search item < lst[mid]:
#               upper=mid-1
# condition : elif search item==lst[mid]:
#              print("element found")
# condition: else:
#              print("not found")

lst=[1,5,8,9,2,4,3,7,6,10,11]
num = int(input("enter num to search : "))
lst.sort()
low=0
upper=len(lst)-1
for i in lst:
    mid=(low+upper)//2
    if(num>lst[mid]):
       low=mid+1
    elif(num<lst[mid]):
       upper=mid-1
    elif(num==lst[mid]):
       print("element found")
       break
else:
   print("not found")







