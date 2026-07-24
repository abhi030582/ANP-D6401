tuple1 = (1,9,6,8,"hello",2,9,6)
print(type(tuple1))
print(tuple1)
print(tuple1[3])
for data in tuple1:
    print(data)
      
a,b,c =(1,2,3)
print(a,b,c)

tuplelist =[
            (1,2,3),
            (4,5,6),
            (7,8,9) 
           ]
print(type(tuplelist))
new = (0,8,6)
tuplelist[0] = new
for i in tuplelist:
    #print(type(i))
    for item in i:
        print(item)
        
#add 1 more tuple
#search element in tuple
#remove last tuple from the list

#how to change value of tuple
numbers = (10,20,30)
temp = list(numbers)
temp[1] = 50
numbers = tuple(temp)
print(numbers)

#adding tuples
t1 = (1,2,3)
t2 = (4,5)
print(t1 + t2)

#length of tuple
t = (10,"Hello",20,30)
print(len(t))
#find max element
numbers = (5,8,2,15)
print(max(numbers))
#find min element
numbers = (5,3,8,2,15)
print(min(numbers))
#calculate sum
numbers = (5,8,2,15)
print(sum(numbers))
#sorted order
numbers = (5,8,2,15)
print(sorted(numbers))
