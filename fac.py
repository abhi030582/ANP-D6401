for a in range(2):
    print("hai") # hai

#nested for loop
import time
for row in range(5): #0 1
    for col in range(5):
        print("*",end=' ')
        #print(row,col)
    print()
print()

for i in range(1,6):
    for j in range(i):
        print("*",end=' ')
    print()    
print()        
    
for i in range(5,0,-1):
    for j in range(i):
        print("*",end=' ')
    print()
print()

for k in range(3):
    for i in range(1,6):
        for j in range(i):
            print("*",end=' ')
        print()    
print()  
    

name ="Amit"
for c in name:
    print(c)

program =["C++","Java","JavaScript","Python"]
for p in program:
    print(p)
          
