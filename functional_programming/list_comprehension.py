#listil cheyyunna programs ellaam oru step il thanne cheyamm...
# reduces code and optimizes the code

#syntaX of list comprehnion based on the need.

# 1.range of elements added to a list
#lst=[print range] >>>print means i, range means writing range using for loop
#examples
#adding 1 to 20 to a list
lst=[i for i in range(1,21)]
print(lst)
#adding 10 to 50
lst1=[j for j in range(10,51)]
print(lst1)
#adding squares of range from 1 to 5
lst2=[k**2 for k in range(1,6)]
print(lst2)
#adding squares and the element of range from 1 to 5
lst3=[(y,y**2) for y in range(1,6)]
print(lst3)


# 2.range of elements added to a list based on one condition
#lst=[print range condition] >>>here condition is witten by if
#examples
#adding 1 to 10 only even nos
lst4=[a for a in range(1,11) if(a%2==0)]
print(lst4)
#adding 1 to 10 only divisuble by 5
lst5=[b for b in range(1,11) if(b%5==0)]
print(lst5)
#adding 1 to 10 in that even nos and their square
lst6=[(c,c**2) for c in range(1,11) if(c%2==0)]
print(lst6)



