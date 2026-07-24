class A:
    def __init__(self,info):
        self.info = info
        print("A class init called")
class B(A):
    def __init__(self,msg):
        self.msg = msg
        super().__init__("Hai i am A class")
        print("B class init called")
class C(B):
    def __init__(self):
        super().__init__("Hai i am B class")
        print("C class init called")
    def disp(self):
        print("Message",self.msg)# parent
        print("Info",self.info) # grand parent
obj =C()
obj.disp()

