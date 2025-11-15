# def fact():
#     num1 = int(input("enter"))
#     i = 1
#     factorial = 1
#     while (i <= num1):
#         factorial *= i
#         i += 1
#     print(factorial)
# fact()


# def fact(num1):
#
#     i = 1
#     factorial = 1
#     while (i <= num1):
#         factorial *= i
#         i += 1
#     print(factorial)
# fact(7)


def fact(num1):

    i = 1
    factorial = 1
    while (i <= num1):
        factorial *= i
        i += 1
    return factorial
data=fact(7)
print(data)


