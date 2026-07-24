class Employee:
    def __init__(self,eid,name,salary):
        self.eid = eid
        self.name =name
        self.__salary = salary #private
    def getDetails(self):
        print("Employee ID",self.eid)
        print("Employee Name",self.name)
        print("Employee Salary",self.__salary)    

obj1 = Employee(111,"Rohan",65765)
# print("Employee ID",obj1.eid)
# print("Employee Name",obj1.name)
#print("Employee Salary",obj1.__salary)
obj1.getDetails()
