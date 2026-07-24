class Test_num:
    def __init__(self,num):
        self.num = num
    def __str__(self):
        return self.num
    def __add__(self,other):
        return self.num + other.num

t1=Test_num(10) #num =10
t2 =Test_num(20) #num =20

print(t1 + t2)