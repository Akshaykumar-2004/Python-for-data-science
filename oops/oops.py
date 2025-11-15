# creating class
class Person:
    def printa(self): #>>>>self is a instance keyword used to create instance varibles
#>>>> instance variable can be used in various methods(normally nmk oru fn il ulla variables mattoru fn or methodil use akkan pattila)
        print("heeloo")
    def printb(self):
        print("heyy") #>>> multiple fn nmk classinte ullil ezhdan patum
obj1=Person() #>>>this is object syntax : objct_name=classe_name()
obj1.printa() #>>>object operation...this prints the method with name printa()
obj1.printb()