#electricity bill is caluculated on the base of units.
#first 100 units free,then 101-200 vare, i unit = 5 rs then above 200, 1 unit = 10rs


unit=int(input("enter unit : "  ))
if(unit==100):
    print("FREE")
elif(unit<=200):
    bill = (unit-100)*5
    print(bill)
else:
    bill = (100 * 5) + (unit - 200) * 10
    print(bill)