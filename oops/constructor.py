#object create aakumbothanne values pass akkam.

#details of 2 students of same course

class Student:
    course='bca' #>>>>static variable..it is used inside the class not the methods
    def __init__(self,id,name,age): #>>>init is constructor
         self.id=id
         self.name=name
         self.age=age
    def print(self):
        print(self.id,self.name,self.age,Student.course) #>>>static variable
obj1=Student(1,'ak',22) #>>> object create aaakumbo values pass aakkunnu..no need of calling the method.
obj1.print()

#baaki okke same as normal ..just constructor use aaakiinstead of method name