num1=10
num2=20
print("before")
print(num1, "is num1")
print(num2,"is num2")

#USING TEMP VARIABLE(3RD VARIABLE)
#temp = num1
#num1 = num2
#num2 = temp

#USING ADD SUB OPERATORS
#num1 = num1 + num2 #30
#num2 = num1 - num2 #10
#num1= num1 - num2 #20

#NORMAL METHOD
num1,num2=num2,num1 #makes a tuple and then unpacks the tuple

print("after")
print(num1,num2)