def findLargest(n1,n2):
    #n1=10
    #n2=20
    if n1 > n2:
        #print("Largest No",n1)
        return n1
    else:
        #print("Largest No",n2)
        return n2
def validate(largest):
    if largest % 2==0:
        print("largest number is even")
    else:
        print("Largest number is odd")
    

largest=findLargest(20,100)
validate(largest)



