class Employee:
    #create attributes
    def __init__(self,empid,name,age,salary):
        self.empid = empid
        self.name = name
        self.age = age
        self.salary = salary
    #methods
    def getDetails(self):
        print("Employee ID",self.empid)
        print("Employee Name",self.name)
        print("Age",self.age)
        print("Salary",self.salary)    

manager =Employee("E001","Amit Kumar",32,65434)  
accountant =Employee("E002","Rohit Kumar",34,65434)  
Trainer = Employee("E003","Abhishek",38,87686)
manager.getDetails()      
emplist =[manager,accountant,Trainer]
for obj in emplist:
    obj.getDetails()
    print("=============================")

