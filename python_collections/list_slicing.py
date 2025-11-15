#want to extract a specfic part from elemenets we use SLICING
lst=[1,2,66,87,90,34,1,2,5,7,]
print(lst[1:4])
print(lst[3:]) #start from 3rd index to end of list
#here the stop number 4 is not included stop-1 vare aahnu display akka
print(lst[::-1]) #reverses the list...can be applied for strings ,palindrome etc.
print(lst[:6]) # start from 0 to 5th index(6-1)
print(lst[:]) #displays the entire list
print(lst[1:6:4]) #step means increments by 4

#syntax>>> var_name[start:stop:step]

#slicing is only possible left to right
print(lst[-1:-6]) #only gaves empty list
print(lst[-6:-1]) #corect order from left to right