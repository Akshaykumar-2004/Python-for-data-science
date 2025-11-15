
#USING NESTED IF

num1=int(input("enter: "))
num2=int(input("enter: "))
num3=int(input("enter: "))
if(num1>num2) & (num1>num3):
    if(num2>num3):
        print("num2 is large")
    else:
        print("num3 is large")
elif(num2>num1) & (num2>num3):
    if(num1>num3):
        print("num1 is large")
    else:
        print("num3 is large")
elif(num3>num1) & (num3>num2):
    if(num1>num2):
        print("num1 is large")
    else:
        print("num2 is large")
else:
    print("nums are equal")