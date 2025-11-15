#square of numbers of list
lst=[1,2,3,4,5,6,7]
def square(num):
    sq=num**2
    return sq
#map fn
f=list(map(square,lst))
print(f)

#same program using lambda
lst=[1,2,3,4,5,6,7]
#map fn
f=list(map(lambda num:num**2,lst))
print(f)