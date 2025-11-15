# Input 3 numbers
#logic 2nd large kndupidikanamenkil 3 numberil 2 ennam noknama athayath 1 matooninekkal veluthum matonn adhinekkal cherudh avanam


a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))
#a de case
if (a > b and a < c) or (a < b and a > c):
    second_largest = a
#b de case
elif (b > a and b < c) or (b < a and b > c):
    second_largest = b
else:
    second_largest = c
print("Second largest number is:", second_largest)

#2 ennam satisfy aavenel and use akkaam....2 ennathil onn satify avaanel or  use akkam

#another method...using nested if(we can use if elif and else inside another if(

