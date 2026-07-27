class Calculator:
    # def add(self):
    #     print("Calculator add method called")
    # def add(self,a,b):
    #     return a + b
    # def __init__(self,n1,n2):
    #     self.n1 = n1
    #     self.n2 = n2
    def __init__(self,n1=0,n2=0,n3=0):
        self.n1 = n1
        self.n2 = n2
        self.n3 = n3    
    def add(self,a=0,b=0,c=0):
        return a+ b +c    

obj = Calculator(10,20,10)
print(obj.add(10,20,20))
print(obj.add())
