# 2 employee details of same company
class Employee:
    company='TCS' #>>>>static variable
    def detailes(self,id,name,prof):
        self.id=id
        self.name=name
        self.prof=prof
    def print(self):
        print(self.id,self.name,self.prof,Employee.company)
employe1=Employee()
employe1.detailes(1,'akhay','analyst')
employe1.print()
employe2=Employee()
employe2.detailes(1,'ay','tester')
employe2.print()