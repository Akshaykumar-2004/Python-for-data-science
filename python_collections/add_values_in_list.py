#APPEND METHOD FOR ADDING ONE VALUE AT A TIME
lst=[]
lst.append(1)
lst.append(1)
lst.append(3)
print(lst)


#EXTEND METHOD FOR ADDING MULTIPLE VALUES
lst.extend([3,5,8,6])
print(lst)
#when using these methods the values are added to the last.


#INSERT METHOD FOR ADDING TO THE LIST IN AN EXACT LOCATION
lst.insert(2,"hello")
print(lst)
#syntax listname.insert(index number,value to added)

