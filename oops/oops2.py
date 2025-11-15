#details of 2 students

class Student:
    def details(self,id,name,course,age):
        print(id,name,course,age)
obj1=Student()
obj1.details(1,'akshay','bca',21)
obj2=Student()
obj2.details(2,'ak','bca',23)
#course is same does not change so we can use static variable
