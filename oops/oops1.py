class Person:
    def setValue(self,id,name,location): #>>>parameters
        self.id=id    #>>>>making the normal parameters(variables) into instance variebles
        self.name=name
        self.location=location
#now these had become instance variables...the name now is self.id etc.
    def printValue(self):
        print(self.id,self.name,self.location)
obj1=Person()
obj1.setValue(1,'ak','aak')
obj1.printValue()
