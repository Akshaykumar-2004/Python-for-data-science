price=int(input("enter orice"))
if(price>100000):
    tax = (price*15)/100
    print(tax)
elif(price>=50000) & (price<=100000):
    tax = (price * 10) / 100
    print(tax)
else:
    tax = (price * 5) / 100
    print(tax)

#oronnilum print statements kodkunnathinu pakaram after else block otu otta print statemnets kodkkam
