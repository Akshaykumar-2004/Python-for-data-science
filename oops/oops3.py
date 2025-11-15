#details of 2 students of same course

class Student:
    course='bca' #>>>>static variable..it is used inside the class not the methods
    def details(self,id,name,age):
         self.id=id
         self.name=name
         self.age=age
    def print(self):
        print(self.id,self.name,self.age,Student.course) #>>>static variable
obj1=Student()
obj1.details(1,'akshay',21)
obj1.print()
obj2=Student()
obj2.details(2,'ak',23)
obj2.print()
#course is same does not change so we can use static variable
#doesnt need to pass the value in method call.