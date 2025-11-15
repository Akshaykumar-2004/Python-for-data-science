f=open('D:\sample4.txt','r')
for i in f:
    data=i.rstrip('\n').split(',')
    age=data[3]
    # if age>'21': #>>>string value aaahn 21 so quotes use aaki
    #     print(data)
    # if age=='24':
    #      print(data)
    loc=data[5]
    # if loc=='Chennai':
    #    print(data)
    if (age>'22') and (loc=='Chennai'):
        print(data)

        # 1. Age above 50 fname,lname,age,prof

        # 2. Age 25 to 40 fname,age,loc

        # 3. india work fname,lname,age,prof

        # 4. india and age above 50 fname,lname,age

        # 5. Doctor prof work fname,lname,age,prof

        # 6. uk work fname,lname,age,prof

        # 7. us and age below 30 fname,lname,age,prof

        # 8. india and prof Doctor fname,lname,age,prof

        # 9. Each prof count

        # 10. Each location count

