
def calcu():
    print("1 for add\n2 for sub\n3 for mul\n4 for div")
    choice = int(input("enter :"))
    num1 = int(input("enter : "))
    num2 = int(input("enter : "))
    if(choice==1):
        sum=num1+num2
        print(sum)
    elif(choice==2):
        sub=num1*num2
        print(sub)
    elif(choice==3):
        mul=num1*num2
        print(mul)
    else:
        div=num1/num2
        print(div)
calcu()
