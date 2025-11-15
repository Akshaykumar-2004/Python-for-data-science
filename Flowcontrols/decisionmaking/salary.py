salary = float(input("enter salary : "))
exp = float(input("enter years of expereince : "))
if(exp>=5):
    bonus = salary *0.05
    print("you are eligible for bonus rs", bonus)
else:
    print("you are not eligible")