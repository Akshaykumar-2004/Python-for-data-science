sub1=int(input("enter : "))
sub2=int(input("enter : "))
sub3=int(input("enter : "))
sub4=int(input("enter : "))
sum = sub3+sub2+sub3+sub4
if(sum>=180):
    print("A+")
elif(sum>=160):
    print("A")
elif(sum>=140):
    print("b+")

elif(sum>=120):
    print("b")

elif(sum>=100):
    print("c+")

elif(sum>=80):
    print("c")
else:
    print("Fail")
